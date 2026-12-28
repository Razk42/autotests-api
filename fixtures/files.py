import pytest
from pydantic import BaseModel

from clients.files.files_client import FilesClient, get_files_client
from clients.files.files_schema import (
    CreateFileRequestSchema,
    CreateFileResponseSchema,
)
from config import settings
from fixtures.users import UserFixture


class FileFixture(BaseModel):
    """
    Модель для агрегации данных, возвращаемых фикстурой function_file.
    """
    request: CreateFileRequestSchema
    response: CreateFileResponseSchema


@pytest.fixture
def files_client(function_user: UserFixture) -> FilesClient:
    """
    Создает API-клиент для работы с файлами.

    :param function_user: Пользователь, от имени которого
        выполняются запросы.
    :return: Готовый к использованию FilesClient.
    """
    return get_files_client(function_user.authentication_user)


@pytest.fixture
def function_file(files_client: FilesClient) -> FileFixture:
    """
    Загружает новый файл перед каждым тестом.

    :param files_client: API-клиент для загрузки файла.
    :return: Запрос и ответ создания файла.
    """
    request = CreateFileRequestSchema(
        upload_file=settings.test_data.image_png_file
    )
    response = files_client.create_file(request)
    return FileFixture(request=request, response=response)
