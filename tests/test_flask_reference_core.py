from __future__ import annotations

import pytest
from test_flask_reference_support import make_app


def test_flask_reference_core_factory_blueprint_json_and_escape(tmp_path):
    _, a = make_app(tmp_path / "a", LABEL="a")
    _, b = make_app(tmp_path / "b", LABEL="b")
    assert a.extensions["engine"] is not b.extensions["engine"]
    assert a.test_client().get("/api/info").json == {"label": "a"}
    assert b.test_client().get("/api/info").json == {"label": "b"}
    assert "web.info" in a.view_functions
    response = a.test_client().get("/?text=<script>alert(1)</script>")
    assert response.status_code == 200
    assert b"<script>alert(1)</script>" not in response.data
    assert b"&lt;script&gt;" in response.data


@pytest.mark.parametrize("missing", ["SECRET_KEY", "DATABASE_PATH", "UPLOAD_FOLDER", "DEMO_PASSWORD"])
def test_flask_reference_core_missing_configuration_fails_before_effects(tmp_path, missing):
    with pytest.raises(ValueError, match=missing):
        make_app(tmp_path, **{missing: None})
    assert not list(tmp_path.iterdir())


def test_flask_reference_core_cli_teardown_validation_and_errors(tmp_path):
    module, app = make_app(tmp_path)
    seen = []

    @app.get("/test-failure")
    def failure():
        seen.append(module.get_connection())
        raise RuntimeError("synthetic-sensitive-marker")

    result = app.test_cli_runner().invoke(args=["show-label"])
    assert result.exit_code == 0 and result.output.strip() == "synthetic"
    client = app.test_client()
    assert client.get("/api/echo?count=1").json == {"count": 1}
    assert client.get("/api/echo?count=100").status_code == 200
    for query in ("", "?count=0", "?count=101", "?count=bad"):
        assert client.get("/api/echo" + query).status_code == 400
    assert client.get("/absent").status_code == 404
    response = client.put("/api/info")
    assert response.status_code == 405 and "GET" in response.headers["Allow"]
    response = client.get("/test-failure")
    assert response.status_code == 500 and response.json["error"] == "internal_error"
    assert b"Traceback" not in response.data and b"synthetic-sensitive-marker" not in response.data
    assert seen[0].closed
