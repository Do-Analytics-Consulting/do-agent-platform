from __future__ import annotations

import importlib.util
import json
import logging
import os
import sys
import threading
import urllib.request

import pytest
from sqlalchemy import create_engine
from test_flask_reference_support import WEB, initialize, login, make_app


class Capture(logging.Handler):
    def __init__(self):
        super().__init__(logging.DEBUG)
        self.lines = []

    def emit(self, record):
        self.lines.append(record.getMessage())


def capture(*names):
    handler = Capture()
    loggers = [logging.getLogger(name) for name in names]
    for logger in loggers:
        logger.addHandler(handler)
        logger.setLevel(logging.DEBUG)
    return handler, loggers


def release(handler, loggers):
    for logger in loggers:
        logger.removeHandler(handler)


def test_flask_reference_operation_health_reports_database_state(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    client = app.test_client()
    assert client.get("/health").json == {"status": "ok"}
    app.extensions["engine"] = create_engine("sqlite:////nonexistent-directory/synthetic.db")
    handler, loggers = capture("flask_reference_app", app.logger.name)
    try:
        response = client.get("/health", headers={"X-Request-ID": "corr-health-1"})
    finally:
        release(handler, loggers)
    assert response.status_code == 503 and response.json == {"status": "unavailable"}
    assert any("health_check_failed correlation_id=corr-health-1" in line for line in handler.lines)
    assert not any("nonexistent-directory" in line for line in handler.lines)


def test_flask_reference_operation_correlation_id_is_propagated_or_replaced(tmp_path):
    _, app = make_app(tmp_path)
    client = app.test_client()
    assert client.get("/api/info", headers={"X-Request-ID": "caller-id-123"}).headers["X-Request-ID"] == "caller-id-123"
    for hostile in ("short", "has space in id", "x" * 65, "inj\u0000ect-12345"):
        issued = client.get("/api/info", headers={"X-Request-ID": hostile}).headers["X-Request-ID"]
        assert issued != hostile and len(issued) == 16
    assert client.get("/api/missing").headers["X-Request-ID"]


def test_flask_reference_operation_logs_exclude_secrets_and_user_data(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    client = app.test_client()
    handler, loggers = capture("reference.access", app.logger.name)
    try:
        headers = login(client, app)
        client.get("/api/echo?count=1&token=query-secret-value", headers={"Cookie": "other=cookie-secret-value"})
        client.post("/api/items", json={"name": "private-name-value"}, headers=headers)
        client.get("/api/items/1", headers={"Authorization": "Bearer header-secret-value"})
        client.get("/api/echo?count=bad", headers={"X-Request-ID": "corr-log-0001"})
    finally:
        release(handler, loggers)
    joined = "\n".join(handler.lines)
    for secret in (app.config["DEMO_PASSWORD"], app.config["SECRET_KEY"], "query-secret-value", "cookie-secret-value",
                   "private-name-value", "header-secret-value", "?count"):
        assert secret not in joined
    assert "GET /api/echo 400 correlation_id=corr-log-0001" in joined
    assert "POST /login 200" in joined


def test_flask_reference_operation_internal_error_is_logged_with_correlation_only(tmp_path):
    module, app = make_app(tmp_path)
    app.config["PROPAGATE_EXCEPTIONS"] = False

    @app.get("/boom")
    def boom():
        raise RuntimeError("secret-internal-detail")

    handler, loggers = capture(app.logger.name)
    try:
        response = app.test_client().get("/boom", headers={"X-Request-ID": "corr-boom-001"})
    finally:
        release(handler, loggers)
    assert response.status_code == 500 and response.json == {"error": "internal_error"}
    assert handler.lines == ["internal_error correlation_id=corr-boom-001"]


def test_flask_reference_operation_data_survives_application_recreation(tmp_path):
    _, first = make_app(tmp_path, SECRET_KEY="a" * 40)
    initialize(first)
    client = first.test_client()
    headers = login(client, first)
    assert client.post("/api/items", json={"name": "durable"}, headers=headers).status_code == 201
    first.extensions["engine"].dispose()
    _, second = make_app(tmp_path, SECRET_KEY="b" * 40, DEMO_PASSWORD=first.config["DEMO_PASSWORD"])
    reopened = second.test_client()
    login(reopened, second)
    assert reopened.get("/api/items/1").json["name"] == "durable"


def test_flask_reference_operation_wsgi_requires_external_configuration(tmp_path):
    environment = {"SECRET_KEY": "s" * 40, "DEMO_PASSWORD": "d" * 16, "DATABASE_PATH": str(tmp_path / "w.db"),
                   "UPLOAD_FOLDER": str(tmp_path / "up"), "APP_ENV": "local"}
    saved = {name: os.environ.get(name) for name in environment}
    sys.path.insert(0, str(WEB))
    try:
        for name in environment:
            os.environ.pop(name, None)
        sys.modules.pop("app", None)
        spec = importlib.util.spec_from_file_location("flask_reference_wsgi", WEB / "wsgi.py")
        with pytest.raises(ValueError, match="SECRET_KEY required"):
            spec.loader.exec_module(importlib.util.module_from_spec(spec))
        os.environ.update(environment)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assert module.application.test_client().get("/health").json == {"status": "ok"}
    finally:
        sys.path.remove(str(WEB))
        sys.modules.pop("app", None)
        for name, value in saved.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value


def test_flask_reference_operation_loopback_http_with_waitress(tmp_path):
    from waitress import create_server

    _, app = make_app(tmp_path)
    initialize(app)
    server = create_server(app, host="127.0.0.1", port=0)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    try:
        port = server.effective_port
        request = urllib.request.Request(f"http://127.0.0.1:{port}/health", headers={"X-Request-ID": "corr-http-001"})
        with urllib.request.urlopen(request, timeout=5) as response:
            assert response.status == 200 and response.headers["X-Request-ID"] == "corr-http-001"
            assert json.loads(response.read()) == {"status": "ok"}
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/info", timeout=5) as response:
            assert json.loads(response.read()) == {"label": "synthetic"}
    finally:
        server.close()
        thread.join(timeout=5)
