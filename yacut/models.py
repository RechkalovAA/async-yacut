import random
from datetime import datetime

from . import db
from .constants import (
    MAX_GENERATION_ATTEMPTS,
    MAX_SHORT_ID_LENGTH,
    RESERVED_SHORT_IDS,
    SHORT_ID_LENGTH,
    SHORT_ID_SYMBOLS,
)


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.Text, nullable=False)
    short = db.Column(
        db.String(MAX_SHORT_ID_LENGTH),
        unique=True,
        nullable=False
    )
    timestamp = db.Column(
        db.DateTime,
        index=True,
        default=datetime.utcnow
    )

    @classmethod
    def get_by_short_id(cls, short_id):
        return cls.query.filter_by(short=short_id).first()

    @classmethod
    def get_unique_short_id(cls):
        for _ in range(MAX_GENERATION_ATTEMPTS):
            short_id = ''.join(
                random.choice(SHORT_ID_SYMBOLS)
                for _ in range(SHORT_ID_LENGTH)
            )
            if cls.get_by_short_id(short_id) is None:
                return short_id
        raise RuntimeError


def is_short_id_taken(short_id):
    return (
        short_id in RESERVED_SHORT_IDS
        or URLMap.get_by_short_id(short_id) is not None
    )
