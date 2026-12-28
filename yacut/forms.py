from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import DataRequired, Length, Optional, Regexp

from .constants import (
    INVALID_SHORT_ID,
    MAX_SHORT_ID_LENGTH,
    REQUIRED_FIELD_MESSAGE,
    SHORT_ID_REGEX,
)


class URLForm(FlaskForm):
    original_link = URLField(
        'Длинная ссылка',
        validators=[DataRequired(message=REQUIRED_FIELD_MESSAGE)]
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(max=MAX_SHORT_ID_LENGTH, message=INVALID_SHORT_ID),
            Regexp(SHORT_ID_REGEX, message=INVALID_SHORT_ID),
        ]
    )
    submit = SubmitField('Создать')


class FileForm(FlaskForm):
    files = MultipleFileField(
        'Файлы',
        validators=[FileRequired(message=REQUIRED_FIELD_MESSAGE)]
    )
    submit = SubmitField('Загрузить')
