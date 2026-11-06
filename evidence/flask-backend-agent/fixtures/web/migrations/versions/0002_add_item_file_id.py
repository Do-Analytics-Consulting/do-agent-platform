"""Add nullable file_id, a non-destructive change that keeps existing rows.

Revision ID: 0002
Revises: 0001
"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade():
    op.add_column("items", sa.Column("file_id", sa.String(40), nullable=True))


def downgrade():
    # Destructive: discards file_id values. Recovery is restoring the pre-upgrade snapshot.
    with op.batch_alter_table("items") as batch:
        batch.drop_column("file_id")
