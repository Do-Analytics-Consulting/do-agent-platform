"""Synthetic outbound HTTP adapter: fixed allowlisted destination, explicit timeouts, validated responses.

It is deliberately outside the views and exposes no endpoint. It performs no call at import or in the factory.
"""
from __future__ import annotations

import ipaddress
import re
import time
from urllib.parse import quote, urlsplit

import requests

MAX_BODY_BYTES = 65536
TIMEOUT = (2.0, 5.0)  # connect, read; not a total deadline
STATES = {"pending", "done", "failed"}
RESOURCE_ID = re.compile(r"[A-Za-z0-9_-]{1,40}")
RETRYABLE = {"upstream.connect_timeout", "upstream.timeout", "upstream.connection"}


class UpstreamError(Exception):
    """Stable local error: carries only a code, never upstream text, URL or credentials."""

    def __init__(self, code):
        super().__init__(code)
        self.code = code


def check_destination(base_url, allowed_hosts):
    try:
        parts = urlsplit(base_url)
        host = (parts.hostname or "").lower()
        parts.port  # noqa: B018 - raises ValueError on a malformed port
    except ValueError:
        raise UpstreamError("upstream.destination") from None
    if parts.scheme != "https" or not host or parts.username or parts.password or parts.query or parts.fragment:
        raise UpstreamError("upstream.destination")
    if host not in {allowed.lower() for allowed in allowed_hosts}:
        raise UpstreamError("upstream.destination")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        if host == "localhost" or host.endswith(".localhost"):
            raise UpstreamError("upstream.destination") from None
    else:
        if not address.is_global:
            raise UpstreamError("upstream.destination")
    return base_url.rstrip("/")


class UpstreamClient:
    def __init__(self, base_url, allowed_hosts, token, session=None, sleep=time.sleep, attempts=2):
        self._base = check_destination(base_url, allowed_hosts)
        self._token = token
        self._session = session if session is not None else requests.Session()
        self._sleep = sleep
        self._attempts = attempts

    def __repr__(self):
        return "UpstreamClient(<redacted>)"

    def _send(self, method, path, headers=None, **kwargs):
        merged = {"Authorization": f"Bearer {self._token}", "Accept": "application/json", **(headers or {})}
        try:
            return self._session.request(
                method, self._base + path, headers=merged, timeout=TIMEOUT, allow_redirects=False, **kwargs
            )
        except requests.ConnectTimeout:
            raise UpstreamError("upstream.connect_timeout") from None
        except requests.ReadTimeout:
            raise UpstreamError("upstream.timeout") from None
        except requests.RequestException:
            raise UpstreamError("upstream.connection") from None

    @staticmethod
    def _body(response, accepted):
        if 300 <= response.status_code < 400:
            raise UpstreamError("upstream.redirect")
        if response.status_code not in accepted:
            raise UpstreamError("upstream.status")
        if len(response.content) > MAX_BODY_BYTES:
            raise UpstreamError("upstream.too_large")
        if response.headers.get("Content-Type", "").split(";")[0].strip().lower() != "application/json":
            raise UpstreamError("upstream.invalid_json")
        try:
            return response.json()
        except ValueError:
            raise UpstreamError("upstream.invalid_json") from None

    def get_status(self, resource_id):
        """Idempotent read: retried a bounded number of times on transient failures."""
        if not isinstance(resource_id, str) or not RESOURCE_ID.fullmatch(resource_id):
            raise UpstreamError("upstream.input")
        path = f"/status/{quote(resource_id, safe='')}"
        for attempt in range(1, self._attempts + 1):
            last = attempt == self._attempts
            try:
                response = self._send("GET", path)
            except UpstreamError as error:
                if error.code in RETRYABLE and not last:
                    self._sleep(0.1 * attempt)
                    continue
                raise
            if response.status_code >= 500 and not last:
                self._sleep(0.1 * attempt)
                continue
            payload = self._body(response, {200})
            if not isinstance(payload, dict) or payload.get("id") != resource_id or payload.get("state") not in STATES:
                raise UpstreamError("upstream.schema")
            return {"id": payload["id"], "state": payload["state"]}
        raise UpstreamError("upstream.status")  # unreachable with attempts >= 1

    def submit(self, payload, idempotency_key=None):
        """Write: never retried here. A read timeout may follow a processed request, so reconcile instead."""
        headers = {"Idempotency-Key": idempotency_key} if idempotency_key else None
        try:
            response = self._send("POST", "/submissions", headers=headers, json=payload)
        except UpstreamError as error:
            if error.code == "upstream.timeout":
                raise UpstreamError("upstream.outcome_unknown") from None
            raise
        body = self._body(response, {200, 201})
        if not isinstance(body, dict) or not isinstance(body.get("id"), str) or not RESOURCE_ID.fullmatch(body["id"]):
            raise UpstreamError("upstream.schema")
        return {"id": body["id"]}
