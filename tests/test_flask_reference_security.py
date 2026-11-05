from __future__ import annotations

from test_flask_reference_support import csrf, initialize, login, make_app


def test_flask_reference_security_identity_ownership_and_logout(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    alice, bob, anonymous = app.test_client(), app.test_client(), app.test_client()
    assert anonymous.get("/api/items/1").status_code == 401
    invalid = alice.post("/login", json={"username": "alice", "password": "wrong"}, headers=csrf(alice))
    assert invalid.status_code == 401
    assert alice.get("/api/items/1").status_code == 401
    with alice.session_transaction() as state:
        state["pre_login_state"] = "discard"
    headers = login(alice, app)
    with alice.session_transaction() as state:
        assert state["user"] == "alice" and "pre_login_state" not in state
    assert alice.post("/api/items", json={"name": "owned", "owner": "bob"}, headers=headers).status_code == 400
    created = alice.post("/api/items", json={"name": "owned"}, headers=headers)
    assert created.status_code == 201 and created.headers["Location"].endswith("/api/items/1")
    assert alice.get("/api/items/1").json["name"] == "owned"
    bob_headers = login(bob, app, "bob")
    assert bob.get("/api/items/1").status_code == 404
    assert bob.patch("/api/items/1", json={"name": "stolen"}, headers=bob_headers).status_code == 404
    assert alice.get("/api/items/1").json["name"] == "owned"
    assert alice.post("/logout", headers=csrf(alice)).status_code == 200
    assert alice.get("/api/items/1").status_code == 401


def test_flask_reference_security_csrf_and_form_feedback(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    client = app.test_client()
    assert client.post("/login", json={"username": "alice", "password": app.config["DEMO_PASSWORD"]}).status_code == 400
    headers = login(client, app)
    assert client.post("/api/items", json={"name": "no-token"}).status_code == 400
    assert client.post("/api/items", json={"name": "bad"}, headers={"X-CSRFToken": "invalid"}).status_code == 400
    assert client.get("/items/new").status_code == 200
    preserved = "x" * 81
    response = client.post("/items/new", data={"name": preserved}, headers=headers)
    assert response.status_code == 400 and preserved.encode() in response.data
    assert b"error" in response.data.lower()
    response = client.post("/items/new", data={"name": "valid"}, headers=headers)
    assert response.status_code == 303
    assert client.get("/api/items/1").json["name"] == "valid"


def test_flask_reference_security_cookie_profiles(tmp_path):
    _, local = make_app(tmp_path / "local")
    _, operational = make_app(tmp_path / "operational", APP_ENV="operational")
    cookie = operational.test_client().get("/api/csrf", base_url="https://localhost").headers["Set-Cookie"]
    assert "Secure" in cookie and "HttpOnly" in cookie and "SameSite=Lax" in cookie
    cookie = local.test_client().get("/api/csrf").headers["Set-Cookie"]
    assert "Secure" not in cookie and "HttpOnly" in cookie
