
"""add user id to clients"""

from alembic import op
import sqlalchemy as sa


revision = "9c4a71d2e8b0"
down_revision = "184191d2ab93"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "clients",
        sa.Column("user_id", sa.Integer(), nullable=True)
    )

    op.create_index(
        "ix_clients_user_id",
        "clients",
        ["user_id"],
        unique=False
    )

    op.create_foreign_key(
        "fk_clients_user_id_users",
        "clients",
        "users",
        ["user_id"],
        ["id"],
        ondelete="SET NULL"
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_clients_user_id_users",
        "clients",
        type_="foreignkey"
    )

    op.drop_index(
        "ix_clients_user_id",
        table_name="clients"
    )

    op.drop_column("clients", "user_id")
