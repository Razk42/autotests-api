from typing import Self

from pydantic import BaseModel, DirectoryPath, FilePath, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class HTTPClientConfig(BaseModel):
    """
    Настройки HTTP-клиента.
    """
    url: HttpUrl
    timeout: float

    @property
    def client_url(self) -> str:
        """
        :return: Адрес сервера в виде строки, её принимает httpx.Client.
        """
        return str(self.url)


class TestDataConfig(BaseModel):
    """
    Пути к файлам с тестовыми данными.
    """
    image_png_file: FilePath


class Settings(BaseSettings):
    """
    Настройки автотестов, значения берутся из файла .env.
    """
    model_config = SettingsConfigDict(
        extra="allow",  # Разрешаем переменные тестового сервера и CI
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="."
    )

    test_data: TestDataConfig
    http_client: HTTPClientConfig
    allure_results_dir: DirectoryPath

    @classmethod
    def initialize(cls) -> Self:
        """
        Создает папку для результатов Allure и загружает настройки.

        :return: Готовые к использованию настройки.
        """
        allure_results_dir = DirectoryPath("./allure-results")
        allure_results_dir.mkdir(exist_ok=True)

        return Settings(allure_results_dir=allure_results_dir)


settings = Settings.initialize()
