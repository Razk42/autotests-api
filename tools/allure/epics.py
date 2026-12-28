from enum import Enum


class AllureEpic(str, Enum):
    """
    Крупные части продукта.
    """
    LMS = "LMS service"
    STUDENT = "Student service"
    ADMINISTRATION = "Administration service"
