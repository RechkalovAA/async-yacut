SHORT_ID_LENGTH = 6
MAX_SHORT_ID_LENGTH = 16
MAX_GENERATION_ATTEMPTS = 100
SHORT_ID_SYMBOLS = (
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    'abcdefghijklmnopqrstuvwxyz'
    '0123456789'
)
SHORT_ID_REGEX = r'^[A-Za-z0-9]+$'
RESERVED_SHORT_IDS = {'files'}

INVALID_SHORT_ID = 'Указано недопустимое имя для короткой ссылки'
DUPLICATE_SHORT_ID = 'Предложенный вариант короткой ссылки уже существует.'
REQUIRED_FIELD_MESSAGE = 'Обязательное поле'
EMPTY_REQUEST_BODY = 'Отсутствует тело запроса'
URL_REQUIRED = '"url" является обязательным полем!'
ID_NOT_FOUND = 'Указанный id не найден'

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'
DISK_APP_PREFIX = 'app:/'
DISK_OVERWRITE = 'True'
DISK_FOLDER_PREFIX = '/disk'
