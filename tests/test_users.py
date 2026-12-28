from http import HTTPStatus

import pytest

from clients.users.private_users_client import PrivateUsersClient
from clients.users.public_users_client import PublicUsersClient
from clients.users.users_schema import (
    CreateUserRequestSchema,
    CreateUserResponseSchema,
    GetUserResponseSchema,
)
from tests.conftest import UserFixture
from tools.assertions.base import assert_status_code
from tools.assertions.schema import validate_json_schema
from tools.assertions.users import (
    assert_create_user_response,
    assert_get_user_response,
)


@pytest.mark.users
@pytest.mark.regression
def test_create_user(public_users_client: PublicUsersClient) -> None:
    """
    Проверяет успешное создание пользователя.

    :param public_users_client: API-клиент для создания пользователя.
    """
    # Формируем и отправляем запрос на создание пользователя
    request = CreateUserRequestSchema()
    response = public_users_client.create_user_api(request)
    response_data = CreateUserResponseSchema.model_validate_json(response.text)

    # Проверяем статус-код и тело ответа
    assert_status_code(response.status_code, HTTPStatus.OK)
    assert_create_user_response(request, response_data)

    # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
    validate_json_schema(response.json(), response_data.model_json_schema())


@pytest.mark.users
@pytest.mark.regression
def test_get_user_me(
        function_user: UserFixture,
        private_users_client: PrivateUsersClient
) -> None:
    """
    Проверяет получение данных текущего пользователя.

    :param function_user: Пользователь, созданный перед тестом.
    :param private_users_client: API-клиент с авторизацией
        этого пользователя.
    """
    # Запрашиваем данные текущего пользователя
    response = private_users_client.get_user_me_api()
    response_data = GetUserResponseSchema.model_validate_json(response.text)

    # Проверяем статус-код и тело ответа
    assert_status_code(response.status_code, HTTPStatus.OK)
    assert_get_user_response(response_data, function_user.response)

    # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
    validate_json_schema(response.json(), response_data.model_json_schema())
