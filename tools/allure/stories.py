from enum import Enum


class AllureStory(str, Enum):
    """
    Пользовательские сценарии внутри функциональных блоков.
    """
    LOGIN = "Login"
    GET_ENTITY = "Get entity"
    GET_ENTITIES = "Get entities"
    CREATE_ENTITY = "Create entity"
    UPDATE_ENTITY = "Update entity"
    DELETE_ENTITY = "Delete entity"
    VALIDATE_ENTITY = "Validate entity"
