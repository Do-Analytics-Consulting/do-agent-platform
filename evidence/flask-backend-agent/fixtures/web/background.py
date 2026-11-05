"""Synthetic background-task contract: explicit payload, ledger-based acceptance, bounded and idempotent execution.

It simulates the contract only. No broker, worker process or queue is installed or started, and no view uses it.
"""
from __future__ import annotations

import json
import secrets

from sqlalchemy import text

MAX_ATTEMPTS = 3


class UnknownOutcome(Exception):
    """The external effect may have happened: never retry blindly, reconcile instead."""


def accept(engine, owner, item_id, correlation_id):
    """Record acceptance in the ledger. The returned payload carries ids only, never request state."""
    job_id = secrets.token_hex(16)
    with engine.begin() as connection:
        connection.execute(
            text("insert into jobs (job_id, owner, item_id, status, attempts, correlation_id)"
                 " values (:job_id, :owner, :item_id, 'accepted', 0, :correlation_id)"),
            {"job_id": job_id, "owner": owner, "item_id": item_id, "correlation_id": correlation_id},
        )
    return {"job_id": job_id, "item_id": item_id, "requested_by": owner, "correlation_id": correlation_id}


def publish_pending(engine, transport):
    """Hand accepted jobs to the transport. A failed hand-off leaves the job accepted for the next pass.

    A crash between hand-off and the status update can deliver a message twice; run_job is idempotent.
    """
    with engine.connect() as connection:
        rows = connection.execute(
            text("select job_id, owner, item_id, correlation_id from jobs where status = 'accepted' order by job_id")
        ).mappings().all()
    published = 0
    for row in rows:
        message = json.dumps({"job_id": row["job_id"], "item_id": row["item_id"],
                              "requested_by": row["owner"], "correlation_id": row["correlation_id"]})
        try:
            transport(message)
        except Exception:
            continue
        with engine.begin() as connection:
            connection.execute(text("update jobs set status = 'queued' where job_id = :job_id and status = 'accepted'"),
                               {"job_id": row["job_id"]})
        published += 1
    return published


def run_job(app, message, handler):
    """Worker side: build an own app context, revalidate access, then run at most MAX_ATTEMPTS times."""
    payload = json.loads(message)
    if (not isinstance(payload, dict) or set(payload) != {"job_id", "item_id", "requested_by", "correlation_id"}
            or type(payload["item_id"]) is not int
            or any(not isinstance(payload[key], str) for key in ("job_id", "requested_by", "correlation_id"))):
        return "invalid"
    with app.app_context():
        engine = app.extensions["engine"]
        with engine.begin() as connection:
            # shortcut: a crashed worker leaves 'running' for manual reconciliation; add leases with a real broker.
            claimed = connection.execute(text(
                "update jobs set status = 'running', attempts = attempts + 1 "
                "where job_id = :job_id and owner = :requested_by and item_id = :item_id "
                "and correlation_id = :correlation_id and status in ('accepted', 'queued') and attempts < :limit"
            ), {**payload, "limit": MAX_ATTEMPTS})
            job = connection.execute(text(
                "select owner, item_id, correlation_id, status, attempts from jobs where job_id = :job_id"
            ),
                                     {"job_id": payload["job_id"]}).mappings().first()
            if job is None:
                return "unknown"
            if claimed.rowcount != 1:
                if (job["owner"], job["item_id"], job["correlation_id"]) != (
                    payload["requested_by"], payload["item_id"], payload["correlation_id"]
                ):
                    return "invalid"
                return job["status"]  # duplicate or late delivery: no second effect
            still_allowed = job["owner"] in app.extensions["users"] and connection.execute(
                text("select count(*) from items where id = :item_id and owner = :owner"),
                {"item_id": job["item_id"], "owner": job["owner"]},
            ).scalar() == 1
            attempts = job["attempts"]
        if not still_allowed:
            return _finish(engine, payload["job_id"], "denied")
        try:
            handler({"item_id": job["item_id"], "correlation_id": job["correlation_id"]})
        except UnknownOutcome:
            return _finish(engine, payload["job_id"], "needs_reconciliation")
        except Exception:
            return _finish(engine, payload["job_id"], "failed" if attempts >= MAX_ATTEMPTS else "queued")
        return _finish(engine, payload["job_id"], "done")


def _finish(engine, job_id, status):
    with engine.begin() as connection:
        connection.execute(text("update jobs set status = :status where job_id = :job_id and status = 'running'"),
                           {"status": status, "job_id": job_id})
    return status
