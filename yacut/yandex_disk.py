import asyncio
import urllib.parse

import aiohttp

from . import app
from .constants import (
    DISK_APP_PREFIX,
    DISK_FOLDER_PREFIX,
    DISK_OVERWRITE,
    DOWNLOAD_LINK_URL,
    REQUEST_UPLOAD_URL,
)


def get_auth_headers():
    return {
        'Authorization': f'OAuth {app.config["DISK_TOKEN"]}'
    }


async def upload_file_and_get_url(session, file):
    path = f'{DISK_APP_PREFIX}{file.filename}'
    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=get_auth_headers(),
        params={'path': path, 'overwrite': DISK_OVERWRITE}
    ) as response:
        upload_url = (await response.json())['href']
    file.seek(0)
    async with session.put(upload_url, data=file.read()) as response:
        location = response.headers.get('Location')
    if location:
        download_path = urllib.parse.unquote(location).replace(
            DISK_FOLDER_PREFIX,
            ''
        )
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
