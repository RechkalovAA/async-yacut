import re
from http import HTTPStatus

from flask import jsonify, request, url_for

from . import app, db
from .error_handlers import InvalidAPIUsage
from .models import URLMap, get_unique_short_id
from .views import DUPLICATE_SHORT_ID, is_short_id_taken

MAX_SHORT_ID_LENGTH = 16
SHORT_ID_PATTERN = re.compile(r'^[A-Za-z0-9]+$')
INVALID_SHORT_ID = 'Указано недопустимое имя для короткой ссылки'


def is_valid_custom_id(custom_id):
    return (
        len(custom_id) <= MAX_SHORT_ID_LENGTH
        and SHORT_ID_PATTERN.fullmatch(custom_id) is not None
    )


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    data = request.get_json(silent=True)
    if not data:
        raise InvalidAPIUsage('Отсутствует тело запроса')
    if 'url' not in data:
        raise InvalidAPIUsage('"url" является обязательным полем!')
    custom_id = data.get('custom_id')
    if custom_id:
        if not is_valid_custom_id(custom_id):
            raise InvalidAPIUsage(INVALID_SHORT_ID)
        if is_short_id_taken(custom_id):
            raise InvalidAPIUsage(DUPLICATE_SHORT_ID)
        short_id = custom_id
    else:
        short_id = get_unique_short_id()
    db.session.add(URLMap(original=data['url'], short=short_id))
    db.session.commit()
    return jsonify({
        'url': data['url'],
        'short_link': url_for(
            'redirect_view',
            short_id=short_id,
            _external=True
        )
    }), HTTPStatus.CREATED


@app.route('/api/id/<short_id>/', methods=['GET'])
def get_original_link(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        raise InvalidAPIUsage('Указанный id не найден', HTTPStatus.NOT_FOUND)
    return jsonify({'url': url_map.original}), HTTPStatus.OK
