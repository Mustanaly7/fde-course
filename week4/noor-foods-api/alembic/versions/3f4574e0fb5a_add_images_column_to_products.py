"""add images column to products

Revision ID: 3f4574e0fb5a
Revises: 
Create Date: 2026-12-03 12:20:08.804650

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql



# revision identifiers, used by Alembic.
revision: str = '3f4574e0fb5a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add products.images: a list of image URLs (TEXT[]).

    The server default '{}' (an empty array) fills the column for every
    existing product, so it can be NOT NULL straight away.
    """
    op.add_column(
        "products",
        sa.Column(
            "images",
            postgresql.ARRAY(sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::text[]"),
            comment="Image URLs for the product; the first one is the main image.",
        ),
    )


def downgrade() -> None:
    """Remove products.images (this deletes any saved image links)."""
    op.drop_column("products", "images")
