# YaCut

Сервис укорачивания ссылок. YaCut связывает длинный адрес с короткой ссылкой, перенаправляет по короткому идентификатору и умеет асинхронно загружать файлы на Яндекс Диск.

**Автор:** RechkalovAA  
**Репозиторий:** [https://github.com/RechkalovAA/async-yacut](https://github.com/RechkalovAA/async-yacut)

## Стек

- Python 3.9+
- Flask 3.0.2
- Flask-SQLAlchemy 3.1.1
- Flask-Migrate 4.0.5
- Flask-WTF 1.2.1
- aiohttp 3.10.5

## Установка и запуск

```bash
git clone https://github.com/RechkalovAA/async-yacut.git
cd async-yacut
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Создайте в корне проекта файл `.env`:

```env
FLASK_APP=yacut
FLASK_DEBUG=1
SECRET_KEY=your_secret_key
DATABASE_URI=sqlite:///db.sqlite3
DISK_TOKEN=your_yandex_disk_token
```

Примените миграции и запустите приложение:

```bash
flask db upgrade
flask run
```

Сайт доступен по адресу `http://127.0.0.1:5000/`. Страница загрузки файлов: `http://127.0.0.1:5000/files`.

## Интерфейс

- `/` — создать короткую ссылку, при желании указать свой вариант идентификатора.
- `/files` — загрузить несколько файлов на Яндекс Диск и получить короткие ссылки для скачивания.
- `/<short_id>` — переход по короткой ссылке: редирект на исходный адрес или скачивание файла.

## API

Аутентификация не требуется.

Создание короткой ссылки:

```http
POST /api/id/
Content-Type: application/json

{"url": "https://www.python.org", "custom_id": "python"}
```

Поле `custom_id` необязательное. Если его нет, сервис сгенерирует идентификатор сам.

Получение исходной ссылки:

```http
GET /api/id/<short_id>/
```

## Эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/id/` | Создать короткую ссылку |
| GET | `/api/id/<short_id>/` | Получить исходную ссылку по короткому идентификатору |

## Тесты

```bash
pytest
flake8 yacut
```

## Postman

В каталоге `postman_collection/` есть коллекция запросов и скрипт `set_up_data.sh` для подготовки тестовых данных (скрипт очищает БД).
