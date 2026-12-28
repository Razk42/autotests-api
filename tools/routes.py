from enum import Enum


class APIRoutes(str, Enum):
    """
    Адреса эндпоинтов API.
    """
    USERS = "/api/v1/users"
    FILES = "/api/v1/files"
    COURSES = "/api/v1/courses"
    EXERCISES = "/api/v1/exercises"
    AUTHENTICATION = "/api/v1/authentication"

    def __str__(self) -> str:
        """
        :return: Адрес эндпоинта вместо названия элемента Enum.
        """
        return self.value
