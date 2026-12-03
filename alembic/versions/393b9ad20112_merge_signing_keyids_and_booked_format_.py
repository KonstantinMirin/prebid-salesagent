"""merge signing keyids and booked format heads

Revision ID: 393b9ad20112
Revises: a3a9e980762e, b8d3e5f1a207
Create Date: 2026-12-03 09:10:47.189581

Both heads are already on main. The booked-format revision changes media packages;
the signing revision changes principals and adds principal_signing_keyids. Their
operations are independent, so this revision only joins the graph. Neither shipped
revision is rewritten, and there is no schema change to reverse here.
"""

from collections.abc import Sequence


# revision identifiers, used by Alembic.
revision: str = "393b9ad20112"
down_revision: str | Sequence[str] | None = ("a3a9e980762e", "b8d3e5f1a207")
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """No operations: the two parent revisions change independent tables."""


def downgrade() -> None:
    """No operations: this merge revision introduced no schema changes."""
