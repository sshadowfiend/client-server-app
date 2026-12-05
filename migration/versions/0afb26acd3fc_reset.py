"""reset

Revision ID: 0afb26acd3fc
Revises: 41764ba754cb
Create Date: 2026-12-05 23:34:59.813120

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0afb26acd3fc'
down_revision: Union[str, Sequence[str], None] = 'd92b26b24161'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_constraint(
        "students_group_id_fkey", "students", type_="foreignkey"
    )
    op.create_foreign_key(
        "students_group_id_fkey", "students", "groups",
        ["group_id"], ["id"], ondelete="CASCADE",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "students_group_id_fkey", "students", type_="foreignkey"
    )
    op.create_foreign_key(
        "students_group_id_fkey", "students", "groups",
        ["group_id"], ["id"],  # без ondelete
    )
