
"""add countries tours clients

Revision ID: 15125377c411
Revises: bf64f4f695ff
Create Date: 2026-12-03 00:21:27.737089
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "15125377c411"
down_revision: Union[str, Sequence[str], None] = "bf64f4f695ff"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "countries",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name")
    )

    op.create_table(
        "tours",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("tour_number", sa.String(length=50), nullable=False),
        sa.Column("country_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["country_id"],
            ["countries.id"],
            ondelete="RESTRICT"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("tour_number")
    )

    op.create_table(
        "clients",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("client_number", sa.String(length=50), nullable=False),
        sa.Column("full_name", sa.String(length=150), nullable=False),
        sa.Column("phone", sa.String(length=30), nullable=False),
        sa.Column("tour_id", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(
            ["tour_id"],
            ["tours.id"],
            ondelete="SET NULL"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("client_number")
    )


def downgrade() -> None:
    op.drop_table("clients")
    op.drop_table("tours")
    op.drop_table("countries")
