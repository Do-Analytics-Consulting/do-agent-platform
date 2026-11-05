from __future__ import annotations

import importlib.util
import json
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import flask
from sqlalchemy import text
from test_flask_reference_support import WEB, initialize, make_app


def load_background():
    spec = importlib.util.spec_from_file_location("flask_reference_background", WEB / "background.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prepared(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    client = app.test_client()
    headers = {"X-CSRFToken": client.get("/api/csrf").json["csrf_token"]}
    client.post("/login", json={"username": "alice", "password": app.config["DEMO_PASSWORD"]}, headers=headers)
    headers = {"X-CSRFToken": client.get("/api/csrf").json["csrf_token"]}
    assert client.post("/api/items", json={"name": "owned"}, headers=headers).status_code == 201
    return load_background(), app, app.extensions["engine"]


def status(engine, job_id):
    with engine.connect() as connection:
        return connection.execute(text("select status, attempts from jobs where job_id = :j"), {"j": job_id}).one()


def test_flask_reference_background_payload_is_minimal_and_serializable(tmp_path):
    background, _, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    assert set(payload) == {"job_id", "item_id", "requested_by", "correlation_id"}
    assert json.loads(json.dumps(payload)) == payload
    assert status(engine, payload["job_id"]) == ("accepted", 0)


def test_flask_reference_background_failed_handoff_is_not_a_false_acceptance(tmp_path):
    background, _, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    sent = []

    def broken(message):
        raise ConnectionError("synthetic transport failure")

    assert background.publish_pending(engine, broken) == 0
    assert status(engine, payload["job_id"]) == ("accepted", 0)
    assert background.publish_pending(engine, sent.append) == 1
    assert status(engine, payload["job_id"]) == ("queued", 0) and len(sent) == 1
    assert background.publish_pending(engine, sent.append) == 0


def test_flask_reference_background_duplicate_delivery_has_a_single_effect(tmp_path):
    background, app, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    effects = []
    message = json.dumps(payload)
    assert background.run_job(app, message, effects.append) == "done"
    assert background.run_job(app, message, effects.append) == "done"
    assert effects == [{"item_id": 1, "correlation_id": "corr-1"}]


def test_flask_reference_background_worker_has_own_context_and_revalidates_access(tmp_path):
    background, app, engine = prepared(tmp_path)
    seen = []

    def handler(data):
        seen.append((flask.has_app_context(), flask.has_request_context(), "connection" in flask.g))

    allowed = background.accept(engine, "alice", 1, "corr-1")
    assert background.run_job(app, json.dumps(allowed), handler) == "done"
    assert seen == [(True, False, False)]
    revoked = background.accept(engine, "alice", 1, "corr-2")
    del app.extensions["users"]["alice"]
    assert background.run_job(app, json.dumps(revoked), handler) == "denied" and len(seen) == 1
    missing = background.accept(engine, "bob", 99, "corr-3")
    assert background.run_job(app, json.dumps(missing), handler) == "denied" and len(seen) == 1


def test_flask_reference_background_retries_are_bounded(tmp_path):
    background, app, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    message = json.dumps(payload)
    calls = []

    def failing(data):
        calls.append(data)
        raise RuntimeError("synthetic failure")

    outcomes = [background.run_job(app, message, failing) for _ in range(background.MAX_ATTEMPTS + 2)]
    assert outcomes == ["queued", "queued", "failed", "failed", "failed"]
    assert len(calls) == background.MAX_ATTEMPTS
    assert status(engine, payload["job_id"]) == ("failed", background.MAX_ATTEMPTS)


def test_flask_reference_background_uncertain_outcome_is_reconciled_not_repeated(tmp_path):
    background, app, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    message = json.dumps(payload)
    calls = []

    def uncertain(data):
        calls.append(data)
        raise background.UnknownOutcome()

    assert background.run_job(app, message, uncertain) == "needs_reconciliation"
    assert background.run_job(app, message, uncertain) == "needs_reconciliation"
    assert len(calls) == 1
    assert background.run_job(app, json.dumps({**payload, "job_id": "missing"}), uncertain) == "unknown"


def test_flask_reference_background_message_cannot_change_ledger_identity(tmp_path):
    background, app, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    effects = []
    for change in ({"requested_by": "bob"}, {"item_id": 99}, {"correlation_id": "forged"}):
        assert background.run_job(app, json.dumps({**payload, **change}), effects.append) == "invalid"
        assert status(engine, payload["job_id"]) == ("accepted", 0)
    assert effects == []
    assert background.run_job(app, json.dumps(payload), effects.append) == "done"
    assert effects == [{"item_id": 1, "correlation_id": "corr-1"}]


def test_flask_reference_background_parallel_delivery_claims_only_once(tmp_path):
    background, app, engine = prepared(tmp_path)
    payload = background.accept(engine, "alice", 1, "corr-1")
    message = json.dumps(payload)
    entered, release = Event(), Event()
    effects = []

    def handler(data):
        effects.append(data)
        entered.set()
        assert release.wait(5)

    with ThreadPoolExecutor(max_workers=2) as executor:
        first = executor.submit(background.run_job, app, message, handler)
        assert entered.wait(5)
        try:
            second = executor.submit(background.run_job, app, message, handler)
            assert second.result(timeout=2) == "running"
        finally:
            release.set()
        assert first.result(timeout=5) == "done"
    assert effects == [{"item_id": 1, "correlation_id": "corr-1"}]
    assert status(engine, payload["job_id"]) == ("done", 1)
