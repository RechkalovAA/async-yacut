import random
from datetime import datetime

from . import db

SHORT_ID_LENGTH = 6
SYMBOLS = (
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    'abcdefghijklmnopqrstuvwxyz'
    '0123456789'
)


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.Text, nullable=False)
    short = db.Column(db.String(16), unique=True, nullable=False)
    timestamp = db.Column(
        db.DateTime,
        index=True,
        default=datetime.utcnow
    )


def get_unique_short_id():
    while True:
        short_id = ''.join(
            random.choice(SYMBOLS) for _ in range(SHORT_ID_LENGTH)
        )
        if URLMap.query.filter_by(short=short_id).first() is None:
            return short_id
