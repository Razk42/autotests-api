import allure
from httpx import Response

from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_client
from clients.users.users_schema import (
    CreateUserRequestSchema,
    CreateUserResponseSchema,
)
from tools.routes import APIRoutes


class PublicUsersClient(APIClient):
    """
    Клиент для работы с публичными методами /api/v1/users,
    которые не требуют авторизации.
    """

    @allure.step("Create user")
    def create_user_api(self, request: CreateUserRequestSchema) -> Response:
        """
        Метод создает пользователя.

        :param request: Pydantic-модель с email, password, last_name,
            first_name, middle_name.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(
            APIRoutes.USERS,
            json=request.model_dump(by_alias=True)
        )

    def create_user(
            self,
            request: CreateUserRequestSchema
    ) -> CreateUserResponseSchema:
        """
        Метод создает пользователя и возвращает данные ответа.

        :param request: Pydantic-модель с email, password, last_name,
            first_name, middle_name.
        :return: Pydantic-модель с данными созданного пользователя.
        """
        response = self.create_user_api(request)
        return CreateUserResponseSchema.model_validate_json(response.text)


def get_public_users_client() -> PublicUsersClient:
    """
    Функция создаёт экземпляр PublicUsersClient
    с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию PublicUsersClient.
    """
    return PublicUsersClient(client=get_public_http_client())
