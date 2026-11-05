from __future__ import annotations

import io

from test_flask_reference_support import initialize, login, make_app

PAYLOAD = b"synthetic attachment"


def upload(client, headers, filename="note.txt", content=PAYLOAD, item=1, field="file"):
    return client.post(f"/api/items/{item}/file", data={field: (io.BytesIO(content), filename)}, headers=headers)


def prepared(tmp_path, **overrides):
    module, app = make_app(tmp_path, **overrides)
    initialize(app)
    client = app.test_client()
    headers = login(client, app)
    assert client.post("/api/items", json={"name": "owned"}, headers=headers).status_code == 201
    return module, app, client, headers


def stored(app):
    return sorted(path.name for path in app.extensions["uploads"].iterdir())


def test_flask_reference_files_upload_download_and_replacement(tmp_path):
    _, app, client, headers = prepared(tmp_path)
    assert client.get("/api/items/1/file").status_code == 404
    assert upload(client, headers).status_code == 201
    first = stored(app)
    assert len(first) == 1 and first[0] != "note.txt" and len(first[0]) == 32
    response = client.get("/api/items/1/file")
    assert response.status_code == 200 and response.data == PAYLOAD
    assert response.headers["Content-Disposition"].startswith("attachment")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    # Close the streamed download: on Windows an open handle blocks removing the replaced file.
    response.close()
    assert upload(client, headers, content=b"replacement").status_code == 201
    second = stored(app)
    assert len(second) == 1 and second != first
    assert client.get("/api/items/1/file").data == b"replacement"


def test_flask_reference_files_size_limits(tmp_path):
    module, app, client, headers = prepared(tmp_path)
    assert upload(client, headers, content=b"x" * (module.MAX_FILE_BYTES + 1)).status_code == 413
    assert upload(client, headers, content=b"x" * 20000).status_code == 413
    assert upload(client, headers, content=b"").status_code == 400
    assert stored(app) == []


def test_flask_reference_files_malicious_names_and_missing_field(tmp_path):
    _, app, client, headers = prepared(tmp_path)
    before = sorted(path.name for path in tmp_path.rglob("*"))
    for name in ("../..", "", "/", "..\\"):
        assert upload(client, headers, filename=name).status_code == 400
    assert upload(client, headers, field="other").status_code == 400
    assert stored(app) == []
    assert upload(client, headers, filename="../../payload.txt").status_code == 201
    names = sorted(path.name for path in tmp_path.rglob("*"))
    assert "payload.txt" not in names
    assert [name for name in names if name not in before and name != "reference.db"] == stored(app)
    assert not list(tmp_path.parent.glob("payload*"))


def test_flask_reference_files_extension_and_declared_type_do_not_make_content_safe(tmp_path):
    _, _, client, headers = prepared(tmp_path)
    assert upload(client, headers, filename="evil.html", content=b"<script>alert(1)</script>").status_code == 201
    response = client.get("/api/items/1/file")
    assert response.mimetype == "application/octet-stream"
    assert response.headers["Content-Disposition"].startswith("attachment")
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_flask_reference_files_authorization(tmp_path):
    _, app, client, headers = prepared(tmp_path)
    assert upload(client, headers).status_code == 201
    anonymous, bob = app.test_client(), app.test_client()
    assert anonymous.get("/api/items/1/file").status_code == 401
    bob_headers = login(bob, app, "bob")
    denied = bob.get("/api/items/1/file")
    assert denied.status_code == 404 and PAYLOAD not in denied.data
    assert upload(bob, bob_headers, content=b"intruder").status_code == 404
    assert client.get("/api/items/1/file").data == PAYLOAD
    assert anonymous.post("/api/items/1/file", data={"file": (io.BytesIO(b"x"), "a.txt")}).status_code == 400


def test_flask_reference_files_metadata_failure_removes_written_file(tmp_path):
    module, app, client, headers = prepared(tmp_path)
    original = module.update

    def failing(*args, **kwargs):
        raise RuntimeError("synthetic metadata failure")

    module.update = failing
    try:
        response = upload(client, headers)
    finally:
        module.update = original
    assert response.status_code == 500 and response.json == {"error": "internal_error"}
    assert stored(app) == []
    assert client.get("/api/items/1/file").status_code == 404
