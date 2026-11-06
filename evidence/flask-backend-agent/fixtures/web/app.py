"""Synthetic Flask reference, not a universal project template or production service."""
from __future__ import annotations

import logging
import os
import re
import secrets
from pathlib import Path

import click
from alembic import command
from alembic.config import Config
from flask import (
    Blueprint,
    Flask,
    abort,
    current_app,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect, generate_csrf
from sqlalchemy import (
    URL,
    Column,
    Integer,
    MetaData,
    String,
    Table,
    UniqueConstraint,
    create_engine,
    insert,
    select,
    text,
    update,
)
from sqlalchemy.exc import IntegrityError
from werkzeug.exceptions import HTTPException
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename
from wtforms import StringField
from wtforms.validators import DataRequired, Length

HERE = Path(__file__).resolve().parent
web = Blueprint("web", __name__)
MAX_FILE_BYTES = 8192
CORRELATION_ID = re.compile(r"[A-Za-z0-9._-]{8,64}")
access_log = logging.getLogger("reference.access")


def get_connection():
    if "connection" not in g:
        g.connection = current_app.extensions["engine"].connect()
    return g.connection


@web.get("/api/info")
def info():
    return {"label": current_app.config["LABEL"]}


@web.get("/health")
def health():
    try:
        get_connection().execute(text("select 1"))
    except Exception:
        current_app.logger.error("health_check_failed correlation_id=%s", g.get("correlation_id", "-"))
        return {"status": "unavailable"}, 503
    return {"status": "ok"}


@web.get("/")
def index():
    return render_template("index.html", text=request.args.get("text", "Synthetic reference"))


@web.get("/api/echo")
def echo():
    value = request.args.get("count", "")
    if not value.isascii() or not value.isdigit() or not 1 <= int(value) <= 100:
        return {"error": "count.range"}, 400
    return {"count": int(value)}




metadata = MetaData()
items = Table(
    "items", metadata, Column("id", Integer, primary_key=True), Column("owner", String(40), nullable=False),
    Column("name", String(80), nullable=False), Column("file_id", String(40)),
    UniqueConstraint("owner", "name", name="uq_items_owner_name"),
)


class NameForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=80)])


def identity():
    user = session.get("user")
    if user not in current_app.extensions["users"]:
        abort(401)
    return user


def owned_item(item_id):
    user = identity()
    row = get_connection().execute(select(items).where(items.c.id == item_id, items.c.owner == user)).mappings().first()
    if row is None:
        abort(404)
    return row


def validated_name(payload):
    if not isinstance(payload, dict) or set(payload) != {"name"}:
        abort(400)
    name = payload["name"]
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80:
        abort(400)
    return name.strip()


def alembic_config(engine):
    config = Config()
    config.set_main_option("script_location", str(HERE / "migrations"))
    config.attributes["engine"] = engine
    return config


def migrate(engine, revision="head"):
    """Apply versioned migrations; never called implicitly at application startup."""
    command.upgrade(alembic_config(engine), revision)


def create_item(owner, name):
    try:
        with current_app.extensions["engine"].begin() as connection:
            result = connection.execute(insert(items).values(owner=owner, name=name))
            return result.inserted_primary_key[0]
    except IntegrityError:
        abort(409)


def create_items(owner, names):
    """Insert all names or none: one transaction, rolled back on the first failure."""
    with current_app.extensions["engine"].begin() as connection:
        for name in names:
            connection.execute(insert(items).values(owner=owner, name=name))


@web.get("/api/csrf")
def csrf_token():
    return {"csrf_token": generate_csrf()}


@web.post("/login")
def login():
    payload = request.get_json()
    if not isinstance(payload, dict) or not all(isinstance(payload.get(k), str) for k in ("username", "password")):
        abort(400)
    username = payload["username"]
    stored = current_app.extensions["users"].get(username, current_app.extensions["users"]["alice"])
    valid = check_password_hash(stored, payload["password"])
    if username not in current_app.extensions["users"] or not valid:
        abort(401)
    session.clear()
    session["user"] = username
    return {"ok": True}


@web.post("/logout")
def logout():
    session.clear()
    return {"ok": True}


@web.post("/api/items")
def add_item():
    user = identity()
    name = validated_name(request.get_json())
    item_id = create_item(user, name)
    return {"id": item_id}, 201, {"Location": url_for("web.detail", item_id=item_id)}


@web.get("/api/items/<int:item_id>")
def detail(item_id):
    row = owned_item(item_id)
    return {"id": row["id"], "owner": row["owner"], "name": row["name"]}


@web.patch("/api/items/<int:item_id>")
def edit_item(item_id):
    row = owned_item(item_id)
    name = validated_name(request.get_json())
    with current_app.extensions["engine"].begin() as connection:
        connection.execute(update(items).where(items.c.id == item_id, items.c.owner == row["owner"]).values(name=name))
    return {"ok": True}


@web.post("/api/items/<int:item_id>/file")
def attach_file(item_id):
    row = owned_item(item_id)
    upload = request.files.get("file")
    if upload is None or not secure_filename(upload.filename or ""):
        abort(400)
    data = upload.stream.read(MAX_FILE_BYTES + 1)
    if not data:
        abort(400)
    if len(data) > MAX_FILE_BYTES:
        abort(413)
    # The stored name is an internal random id: the client name never reaches the filesystem.
    file_id = secrets.token_hex(16)
    directory = current_app.extensions["uploads"]
    target = directory / file_id
    target.write_bytes(data)
    try:
        with current_app.extensions["engine"].begin() as connection:
            connection.execute(
                update(items).where(items.c.id == item_id, items.c.owner == row["owner"]).values(file_id=file_id)
            )
    except Exception:
        target.unlink(missing_ok=True)
        raise
    if row["file_id"]:
        (directory / row["file_id"]).unlink(missing_ok=True)
    return {"id": item_id, "size": len(data)}, 201


@web.get("/api/items/<int:item_id>/file")
def download_file(item_id):
    row = owned_item(item_id)
    if not row["file_id"]:
        abort(404)
    response = send_from_directory(
        current_app.extensions["uploads"], row["file_id"], as_attachment=True,
        download_name=f"item-{item_id}.bin", mimetype="application/octet-stream",
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@web.route("/items/new", methods=["GET", "POST"])
def item_form():
    user = identity()
    form = NameForm()
    if form.validate_on_submit():
        create_item(user, form.name.data.strip())
        return redirect(url_for("web.index"), code=303)
    status = 400 if request.method == "POST" else 200
    return render_template("form.html", form=form), status


def create_app(test_config=None):
    app = Flask(__name__, root_path=str(HERE))
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY"), DEMO_PASSWORD=os.environ.get("DEMO_PASSWORD"),
        DATABASE_PATH=os.environ.get("DATABASE_PATH"), UPLOAD_FOLDER=os.environ.get("UPLOAD_FOLDER"),
        APP_ENV=os.environ.get("APP_ENV", "local"), LABEL="synthetic", DEBUG=False, MAX_CONTENT_LENGTH=16384,
        SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config is not None:
        app.config.update(test_config)
    for name in ("SECRET_KEY", "DATABASE_PATH", "UPLOAD_FOLDER", "DEMO_PASSWORD"):
        if not isinstance(app.config.get(name), str) or not app.config[name]:
            raise ValueError(f"{name} required")
    if len(app.config["SECRET_KEY"]) < 32 or len(app.config["DEMO_PASSWORD"]) < 12:
        raise ValueError("SECRET_KEY/DEMO_PASSWORD too short")
    if app.config["APP_ENV"] not in {"local", "operational"} or app.config["DEBUG"]:
        raise ValueError("APP_ENV/DEBUG invalid")
    database = Path(app.config["DATABASE_PATH"]).resolve()
    uploads = Path(app.config["UPLOAD_FOLDER"]).resolve()
    if uploads.is_relative_to(HERE / "static"):
        raise ValueError("UPLOAD_FOLDER must be outside static")
    database.parent.mkdir(parents=True, exist_ok=True)
    uploads.mkdir(parents=True, exist_ok=True)
    app.extensions["engine"] = create_engine(URL.create("sqlite", database=str(database)))
    app.extensions["uploads"] = uploads
    app.config["SESSION_COOKIE_SECURE"] = app.config["APP_ENV"] == "operational"

    app.extensions["users"] = {name: generate_password_hash(app.config["DEMO_PASSWORD"]) for name in ("alice", "bob")}
    CSRFProtect(app)

    @app.before_request
    def assign_correlation_id():
        incoming = request.headers.get("X-Request-ID", "")
        g.correlation_id = incoming if CORRELATION_ID.fullmatch(incoming) else secrets.token_hex(8)

    @app.after_request
    def log_and_correlate(response):
        correlation_id = g.get("correlation_id", "-")
        response.headers["X-Request-ID"] = correlation_id
        # Method, path and status only: no query string, headers, cookies or bodies reach the log.
        access_log.info(
            "%s %s %s correlation_id=%s", request.method, request.path, response.status_code, correlation_id
        )
        return response

    @app.teardown_appcontext
    def close_connection(error):
        connection = g.pop("connection", None)
        if connection is not None:
            connection.close()

    @app.errorhandler(Exception)
    def handle_error(error):
        if isinstance(error, HTTPException):
            response = error.get_response()
            response.data = app.json.dumps({"error": error.name})
            response.content_type = "application/json"
            return response
        app.logger.error("internal_error correlation_id=%s", g.get("correlation_id", "-"))
        return jsonify(error="internal_error"), 500

    @app.cli.command("show-label")
    def show_label():
        click.echo(current_app.config["LABEL"])

    @app.cli.command("init-db")
    def init_db():
        migrate(app.extensions["engine"])
        click.echo("Initialized synthetic database")

    app.register_blueprint(web)
    return app
