from pydantic import BaseModel, FilePath, HttpUrl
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
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="."
    )

    test_data: TestDataConfig
    http_client: HTTPClientConfig


settings = Settings()
