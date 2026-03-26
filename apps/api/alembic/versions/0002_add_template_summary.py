"""add template summary

Revision ID: 0002_add_template_summary
Revises: 0001_initial_schema
Create Date: 2026-03-26 00:30:00
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0002_add_template_summary"
down_revision: Union[str, None] = "0001_initial_schema"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("templates", sa.Column("summary", sa.Text(), nullable=True))
    op.execute("UPDATE templates SET summary = '' WHERE summary IS NULL")
    op.alter_column("templates", "summary", nullable=False)


def downgrade() -> None:
    op.drop_column("templates", "summary")
