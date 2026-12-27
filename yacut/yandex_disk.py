import asyncio
import urllib.parse

import aiohttp

from . import app

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'


def get_auth_headers():
    return {
        'Authorization': f'OAuth {app.config["DISK_TOKEN"]}'
    }


async def upload_file_and_get_url(session, file):
    path = f'app:/{file.filename}'
    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=get_auth_headers(),
        params={'path': path, 'overwrite': 'True'}
    ) as response:
        upload_url = (await response.json())['href']
    file.seek(0)
    async with session.put(upload_url, data=file.read()) as response:
        location = response.headers.get('Location')
    if location:
        download_path = urllib.parse.unquote(location).replace('/disk', '')
    else:
        download_path = path
    async with session.get(
        DOWNLOAD_LINK_URL,
        headers=get_auth_headers(),
        params={'path': download_path}
    ) as response:
        download_url = (await response.json())['href']
    return file.filename, download_url


async def upload_files(files):
    tasks = []
    async with aiohttp.ClientSession() as session:
        for file in files:
            tasks.append(
                asyncio.ensure_future(
                    upload_file_and_get_url(session, file)
                )
            )
        return await asyncio.gather(*tasks)
