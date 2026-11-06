"""Alembic environment: runs on the engine supplied by the application, online only."""
from alembic import context

engine = context.config.attributes.get("engine")
if engine is None or context.is_offline_mode():
    raise RuntimeError("migrations run only online with an explicit engine")

with engine.begin() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
        context.run_migrations()
