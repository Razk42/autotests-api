import pytest

from clients.authentication.authentication_client import (
    AuthenticationClient,
    get_authentication_client,
)


@pytest.fixture
def authentication_client() -> AuthenticationClient:
    """
    Создает API-клиент для работы с аутентификацией.

    :return: Готовый к использованию AuthenticationClient.
    """
    return get_authentication_client()
