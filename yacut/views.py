from flask import abort, flash, redirect, render_template, url_for

from . import app, db
from .forms import FileForm, URLForm
from .models import URLMap, get_unique_short_id
from .yandex_disk import upload_files

DUPLICATE_SHORT_ID = 'Предложенный вариант короткой ссылки уже существует.'
RESERVED_SHORT_IDS = {'files'}


def is_short_id_taken(short_id):
    return (
        short_id in RESERVED_SHORT_IDS
        or URLMap.query.filter_by(short=short_id).first() is not None
    )


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLForm()
    short_link = None
    if form.validate_on_submit():
        custom_id = form.custom_id.data
        if custom_id and is_short_id_taken(custom_id):
            flash(DUPLICATE_SHORT_ID)
            return render_template('index.html', form=form)
        short_id = custom_id or get_unique_short_id()
        url_map = URLMap(
            original=form.original_link.data,
            short=short_id
        )
        db.session.add(url_map)
        db.session.commit()
        short_link = url_for(
            'redirect_view',
            short_id=short_id,
            _external=True
        )
    return render_template(
        'index.html',
        form=form,
        short_link=short_link
    )


@app.route('/files', methods=['GET', 'POST'])
async def files_view():
    form = FileForm()
    uploaded_files = None
    if form.validate_on_submit():
        uploaded_files = []
        for filename, download_url in await upload_files(form.files.data):
            short_id = get_unique_short_id()
            db.session.add(URLMap(original=download_url, short=short_id))
            uploaded_files.append({
                'filename': filename,
                'short_link': url_for(
                    'redirect_view',
                    short_id=short_id,
                    _external=True
                )
            })
        db.session.commit()
    return render_template(
        'files.html',
        form=form,
        uploaded_files=uploaded_files
    )


@app.route('/<short_id>')
def redirect_view(short_id):
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        abort(404)
    return redirect(url_map.original)
