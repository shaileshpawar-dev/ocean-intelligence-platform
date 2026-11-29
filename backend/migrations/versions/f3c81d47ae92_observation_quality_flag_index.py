"""Index ``water_quality_observations.quality_flag``.

Revision ID: f3c81d47ae92
Revises: e5f6a7b8c9d0
Create Date: 2026-11-29 14:05:00.000000+00:00

An index over two distinct values across 4.6 M rows, which is not what an
index is normally for. It exists for one query: the data-quality page counts
observations per quality flag, and without an index that count reads all
2 GB of the table -- 19.1 s on the deployed server, against 0.9 s once the
aggregate can be answered from the index alone. Nothing filters on the
column, so the index earns its keep purely as a narrow substitute for the
table during that one scan.

The counterpart change is in the query: ``count()`` rather than
``count(id)``. Counting the primary key forces the planner back to the rows
to fetch it, which defeats the index.
"""

from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "f3c81d47ae92"
down_revision: Union[str, None] = "e5f6a7b8c9d0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "ix_obs_quality_flag",
        "water_quality_observations",
        ["quality_flag"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index("ix_obs_quality_flag", table_name="water_quality_observations")
