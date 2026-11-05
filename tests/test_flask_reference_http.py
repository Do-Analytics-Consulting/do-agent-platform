from __future__ import annotations

import importlib.util

import pytest
import requests
from test_flask_reference_support import WEB, make_app

TOKEN = "synthetic-token-123456"
BASE = "https://api.synthetic.example/v1"


def load_upstream():
    spec = importlib.util.spec_from_file_location("flask_reference_upstream", WEB / "upstream.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FakeResponse:
    def __init__(self, status=200, body=b'{"id": "job-1", "state": "done"}', content_type="application/json"):
        self.status_code = status
        self.content = body
        self.headers = {"Content-Type": content_type}

    def json(self):
        import json

        return json.loads(self.content)


class FakeSession:
    def __init__(self, *outcomes):
        self.outcomes = list(outcomes)
        self.calls = []

    def request(self, method, url, **kwargs):
        self.calls.append((method, url, kwargs))
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


def client(module, session, sleeps=None):
    return module.UpstreamClient(
        BASE, ["api.synthetic.example"], TOKEN, session=session, sleep=(sleeps.append if sleeps is not None else None)
    )


def test_flask_reference_http_read_uses_timeout_no_redirects_and_encoded_path():
    module = load_upstream()
    session = FakeSession(FakeResponse())
    assert client(module, session).get_status("job-1") == {"id": "job-1", "state": "done"}
    method, url, kwargs = session.calls[0]
    assert (method, url) == ("GET", BASE + "/status/job-1")
    assert kwargs["timeout"] == module.TIMEOUT and kwargs["allow_redirects"] is False
    assert "verify" not in kwargs and kwargs["headers"]["Authorization"] == f"Bearer {TOKEN}"
    for bad in ("../x", "a/b", "", "x" * 41, None):
        with pytest.raises(module.UpstreamError, match="upstream.input"):
            client(module, FakeSession()).get_status(bad)


@pytest.mark.parametrize(
    "url",
    [
        "http://api.synthetic.example/v1",
        "https://user:pw@api.synthetic.example/v1",
        "https://other.example/v1",
        "https://localhost/v1",
        "https://127.0.0.1/v1",
        "https://169.254.169.254/v1",
        "https://10.0.0.5/v1",
        "https://api.synthetic.example:bad/v1",
        "https://api.synthetic.example/v1?x=1",
    ],
)
def test_flask_reference_http_forbidden_destinations_make_no_call(url):
    module = load_upstream()
    session = FakeSession()
    with pytest.raises(module.UpstreamError, match="upstream.destination"):
        module.UpstreamClient(url, ["api.synthetic.example", "localhost", "127.0.0.1", "169.254.169.254", "10.0.0.5"],
                              TOKEN, session=session)
    assert session.calls == []


def test_flask_reference_http_read_retries_are_bounded_and_classified():
    module = load_upstream()
    sleeps = []
    session = FakeSession(requests.ReadTimeout("secret upstream detail"), FakeResponse())
    assert client(module, session, sleeps).get_status("job-1")["state"] == "done"
    assert len(session.calls) == 2 and len(sleeps) == 1
    cases = [
        ([requests.ReadTimeout(), requests.ReadTimeout()], "upstream.timeout", 2),
        ([requests.ConnectionError(), requests.ConnectionError()], "upstream.connection", 2),
        ([FakeResponse(500), FakeResponse(503)], "upstream.status", 2),
        ([FakeResponse(404)], "upstream.status", 1),
        ([FakeResponse(302)], "upstream.redirect", 1),
        ([FakeResponse(body=b"not json")], "upstream.invalid_json", 1),
        ([FakeResponse(content_type="text/html")], "upstream.invalid_json", 1),
        ([FakeResponse(body=b"[]")], "upstream.schema", 1),
        ([FakeResponse(body=b'{"id": "job-1", "state": "weird"}')], "upstream.schema", 1),
        ([FakeResponse(body=b'{"id": "other", "state": "done"}')], "upstream.schema", 1),
        ([FakeResponse(body=b" " * (module.MAX_BODY_BYTES + 1))], "upstream.too_large", 1),
    ]
    for outcomes, code, calls in cases:
        session = FakeSession(*outcomes)
        with pytest.raises(module.UpstreamError) as caught:
            client(module, session, []).get_status("job-1")
        assert caught.value.code == code and len(session.calls) == calls, (code, len(session.calls))


def test_flask_reference_http_uncertain_write_is_never_retried_blindly():
    module = load_upstream()
    session = FakeSession(requests.ReadTimeout())
    with pytest.raises(module.UpstreamError, match="upstream.outcome_unknown"):
        client(module, session, []).submit({"name": "x"}, idempotency_key="key-1")
    assert len(session.calls) == 1 and session.calls[0][2]["headers"]["Idempotency-Key"] == "key-1"
    for outcome, code in [
        (requests.ConnectTimeout(), "upstream.connect_timeout"),
        (FakeResponse(503), "upstream.status"),
        (requests.ConnectionError(), "upstream.connection"),
    ]:
        session = FakeSession(outcome)
        with pytest.raises(module.UpstreamError, match=code):
            client(module, session, []).submit({"name": "x"})
        assert len(session.calls) == 1
    session = FakeSession(FakeResponse(201, b'{"id": "sub-9"}'))
    assert client(module, session, []).submit({"name": "x"}) == {"id": "sub-9"}
    assert "Idempotency-Key" not in session.calls[0][2]["headers"]
    with pytest.raises(module.UpstreamError, match="upstream.schema"):
        client(module, FakeSession(FakeResponse(201, b'{"id": 5}')), []).submit({})


def test_flask_reference_http_errors_and_repr_do_not_leak_secrets():
    module = load_upstream()
    session = FakeSession(requests.ReadTimeout(f"{BASE} {TOKEN}"), requests.ReadTimeout(f"{BASE} {TOKEN}"))
    adapter = client(module, session, [])
    with pytest.raises(module.UpstreamError) as caught:
        adapter.get_status("job-1")
    shown = " ".join([str(caught.value), repr(caught.value), repr(adapter), str(caught.value.__cause__)])
    assert TOKEN not in shown and "synthetic.example" not in shown and caught.value.__suppress_context__


def test_flask_reference_http_no_call_on_import_or_factory(tmp_path, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("network call during import or factory")

    monkeypatch.setattr(requests.Session, "request", forbidden)
    load_upstream()
    make_app(tmp_path)
