from http import HTTPStatus

import pytest

from clients.authentication.authentication_client import AuthenticationClient
from clients.authentication.authentication_schema import (
    LoginRequestSchema,
    LoginResponseSchema,
)
from fixtures.users import UserFixture
from tools.assertions.authentication import assert_login_response
from tools.assertions.base import assert_status_code
from tools.assertions.schema import validate_json_schema


@pytest.mark.authentication
@pytest.mark.regression
class TestAuthentication:
    """
    Тесты для работы с аутентификацией.
    """

    def test_login(
            self,
            function_user: UserFixture,
            authentication_client: AuthenticationClient
    ) -> None:
        """
        Проверяет успешную аутентификацию созданного пользователя.

        :param function_user: Пользователь, созданный перед тестом.
        :param authentication_client: API-клиент для аутентификации.
        """
        # Выполняем аутентификацию с данными созданного пользователя
        request = LoginRequestSchema(
            email=function_user.email,
            password=function_user.password
        )
        response = authentication_client.login_api(request)
        response_data = LoginResponseSchema.model_validate_json(response.text)

        # Проверяем статус-код и тело ответа
        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_login_response(response_data)

        # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
        validate_json_schema(
            response.json(),
            response_data.model_json_schema()
        )
