from __future__ import annotations

import importlib.util
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "evidence/flask-backend-agent/fixtures/web"


def load_reference():
    spec = importlib.util.spec_from_file_location("flask_reference_app", WEB / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_app(tmp_path, **overrides):
    module = load_reference()
    config = {
        "TESTING": True, "SECRET_KEY": secrets.token_hex(32), "DEMO_PASSWORD": secrets.token_hex(16),
        "DATABASE_PATH": str(tmp_path / "reference.db"), "UPLOAD_FOLDER": str(tmp_path / "uploads"),
        "APP_ENV": "local", "LABEL": "synthetic",
    }
    config.update(overrides)
    return module, module.create_app(config)


def initialize(app):
    result = app.test_cli_runner().invoke(args=["init-db"])
    assert result.exit_code == 0, result.output


def csrf(client):
    response = client.get("/api/csrf")
    assert response.status_code == 200
    return {"X-CSRFToken": response.json["csrf_token"]}


def login(client, app, username="alice", password=None):
    response = client.post("/login", json={"username": username, "password": password or app.config["DEMO_PASSWORD"]},
                           headers=csrf(client))
    assert response.status_code == 200
    return csrf(client)
