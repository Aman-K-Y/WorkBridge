"""Add profile verification fields and avatar_url to users

Revision ID: c3f9a1b2d4e5
Revises: ba978b5182d1
Create Date: 2026-12-04 14:15:00.000000

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = 'c3f9a1b2d4e5'
down_revision = 'ba978b5182d1'
branch_labels = None
depends_on = None


def upgrade():
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    existing_cols = {col['name'] for col in inspector.get_columns('users')}

    columns_to_add = [
        ('status', sa.String(length=50)),
        ('phone_number', sa.String(length=30)),
        ('higher_qualification', sa.String(length=150)),
        ('skills', sa.String(length=255)),
        ('resume_url', sa.String(length=255)),
        ('avatar_url', sa.String(length=255)),
    ]

    with op.batch_alter_table('users', schema=None) as batch_op:
        for col_name, col_type in columns_to_add:
            if col_name not in existing_cols:
                batch_op.add_column(sa.Column(col_name, col_type, nullable=True))


def downgrade():
    with op.batch_alter_table('users', schema=None) as batch_op:
        for col_name in (
            'avatar_url',
            'resume_url',
            'skills',
            'higher_qualification',
            'phone_number',
            'status',
        ):
            batch_op.drop_column(col_name)
