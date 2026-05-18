"""added table mail_responses

Revision ID: 51ff6568d794
Revises: 6b210ff3f20a
Create Date: 2024-12-25 14:39:10.080740

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, ARRAY
import uuid


# revision identifiers, used by Alembic.
revision: str = '51ff6568d794'
down_revision: Union[str, None] = '6b210ff3f20a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'mail_responses',
        sa.Column('id', UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
        sa.Column('user_id', UUID(as_uuid=True)),
        sa.Column('mail_message', sa.Text(), nullable=True),
        sa.Column('mail_questions', ARRAY(sa.Text()), nullable=False),  # Изменено на ARRAY
        sa.Column('user_responses', ARRAY(sa.Text()), nullable=False),   # Изменено на ARRAY
        sa.Column('tg_user_id', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(), default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table(
        "mail_responses"
    )
