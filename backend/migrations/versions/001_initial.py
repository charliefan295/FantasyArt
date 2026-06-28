"""initial migration

Revision ID: 001
Revises:
Create Date: 2024-01-01
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "templates",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("slug", sa.String(100), unique=True, nullable=False, index=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("category", sa.String(50), nullable=False, index=True),
        sa.Column("system_prompt", sa.Text(), nullable=False),
        sa.Column("negative_prompt", sa.Text(), nullable=False, server_default=""),
        sa.Column("prompt_style_guide", sa.Text(), nullable=False, server_default=""),
        sa.Column("model_provider", sa.String(50), nullable=False, server_default="dalle"),
        sa.Column("model_name", sa.String(100), nullable=False, server_default="dall-e-3"),
        sa.Column("default_params", sa.JSON(), nullable=False, server_default="{}"),
        sa.Column("aspect_ratio", sa.String(10), nullable=False, server_default="1:1"),
        sa.Column("locked_params", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("preview_image_url", sa.String(500), nullable=False, server_default=""),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(), server_default=sa.text("now()")),
    )

    op.create_table(
        "sessions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("template_id", sa.String(36), sa.ForeignKey("templates.id"), nullable=False),
        sa.Column(
            "status",
            sa.String(20),
            nullable=False,
            server_default="selecting",
            comment="selecting | drafting | generating | iterating | completed",
        ),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(), server_default=sa.text("now()")),
    )

    op.create_table(
        "iterations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("session_id", sa.String(36), sa.ForeignKey("sessions.id"), nullable=False, index=True),
        sa.Column("iteration_number", sa.Integer(), nullable=False),
        sa.Column("user_input", sa.Text(), nullable=False),
        sa.Column("polished_prompt", sa.Text(), nullable=True),
        sa.Column("integrated_prompt", sa.Text(), nullable=True),
        sa.Column("changes", sa.JSON(), nullable=True),
        sa.Column("image_url", sa.String(1000), nullable=True),
        sa.Column("image_metadata", sa.JSON(), nullable=True),
        sa.Column("user_feedback", sa.String(20), nullable=True),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("now()")),
    )


def downgrade() -> None:
    op.drop_table("iterations")
    op.drop_table("sessions")
    op.drop_table("templates")
