"""add is_deleted to products

Revision ID: 1de4f6fef777
Revises: 3f4574e0fb5a
Create Date: 2026-12-03 12:41:01.509359

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



# revision identifiers, used by Alembic.
revision: str = '1de4f6fef777'
down_revision: Union[str, Sequence[str], None] = '3f4574e0fb5a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add products.is_deleted for soft deletes.

    Deleting a product through the API now sets this to true instead of
    removing the row, so past orders keep pointing at a real product.
    The server default fills every existing product with false.
    """
    op.add_column(
        "products",
        sa.Column(
            "is_deleted",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
            comment="True when the product was deleted; hidden from the API.",
        ),
    )


def downgrade() -> None:
    """Remove products.is_deleted.

    Careful: products that were soft-deleted become visible again.
    """
    op.drop_column("products", "is_deleted")
