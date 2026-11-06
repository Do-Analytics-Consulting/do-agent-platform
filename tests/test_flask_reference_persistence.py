from __future__ import annotations

import shutil

import pytest
from sqlalchemy import inspect, text
from sqlalchemy.exc import IntegrityError
from test_flask_reference_support import initialize, login, make_app


def columns(engine):
    return [column["name"] for column in inspect(engine).get_columns("items")]


def test_flask_reference_persistence_batch_rolls_back_on_partial_failure(tmp_path):
    module, app = make_app(tmp_path)
    initialize(app)
    with app.app_context():
        with pytest.raises(IntegrityError):
            module.create_items("alice", ["first", "second", "first"])
        with app.extensions["engine"].connect() as connection:
            assert connection.execute(text("select count(*) from items")).scalar() == 0
        module.create_items("alice", ["first", "second"])
    client = app.test_client()
    headers = login(client, app)
    duplicate = client.post("/api/items", json={"name": "first"}, headers=headers)
    assert duplicate.status_code == 409 and duplicate.json == {"error": "Conflict"}
    assert client.get("/api/items/1").json["name"] == "first"


def test_flask_reference_persistence_request_connection_is_closed_after_teardown(tmp_path):
    module, app = make_app(tmp_path)
    initialize(app)
    with app.test_request_context():
        connection = module.get_connection()
        assert module.get_connection() is connection and not connection.closed
    assert connection.closed
    with pytest.raises(RuntimeError):
        module.get_connection()


def test_flask_reference_persistence_migration_preserves_rows_and_recovers(tmp_path):
    reference, app = make_app(tmp_path)
    engine = app.extensions["engine"]
    reference.migrate(engine, "0001")
    assert columns(engine) == ["id", "owner", "name"]
    with engine.begin() as connection:
        connection.execute(text("insert into items (owner, name) values ('alice', 'before')"))
    engine.dispose()
    snapshot = tmp_path / "before-0002.db"
    shutil.copy(app.config["DATABASE_PATH"], snapshot)

    reference.migrate(engine)
    assert columns(engine) == ["id", "owner", "name", "file_id"]
    with engine.connect() as connection:
        assert connection.execute(text("select owner, name, file_id from items")).all() == [("alice", "before", None)]
    reference.migrate(engine)
    with engine.connect() as connection:
        assert connection.execute(text("select version_num from alembic_version")).scalar() == "0003"

    engine.dispose()
    shutil.copy(snapshot, app.config["DATABASE_PATH"])
    assert columns(engine) == ["id", "owner", "name"]
    with engine.connect() as connection:
        assert connection.execute(text("select owner, name from items")).all() == [("alice", "before")]
        assert connection.execute(text("select version_num from alembic_version")).scalar() == "0001"
    reference.migrate(engine)
    assert columns(engine) == ["id", "owner", "name", "file_id"]


def test_flask_reference_persistence_init_db_applies_migrations_not_create_all(tmp_path):
    _, app = make_app(tmp_path)
    initialize(app)
    initialize(app)
    engine = app.extensions["engine"]
    assert columns(engine) == ["id", "owner", "name", "file_id"]
    with engine.connect() as connection:
        assert connection.execute(text("select version_num from alembic_version")).scalar() == "0003"
