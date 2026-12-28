from enum import Enum


class AllureFeature(str, Enum):
    """
    Функциональные блоки системы.
    """
    USERS = "Users"
    FILES = "Files"
    COURSES = "Courses"
    EXERCISES = "Exercises"
    AUTHENTICATION = "Authentication"
