import pytest
from pydantic import BaseModel

from clients.exercises.exercises_client import (
    ExercisesClient,
    get_exercises_client,
)
from clients.exercises.exercises_schema import (
    CreateExerciseRequestSchema,
    CreateExerciseResponseSchema,
)
from fixtures.courses import CourseFixture
from fixtures.users import UserFixture


class ExerciseFixture(BaseModel):
    """
    Модель для агрегации данных, возвращаемых фикстурой function_exercise.
    """
    request: CreateExerciseRequestSchema
    response: CreateExerciseResponseSchema


@pytest.fixture
def exercises_client(function_user: UserFixture) -> ExercisesClient:
    """
    Создает API-клиент для работы с заданиями.

    :param function_user: Пользователь, от имени которого
        выполняются запросы.
    :return: Готовый к использованию ExercisesClient.
    """
    return get_exercises_client(function_user.authentication_user)


@pytest.fixture
def function_exercise(
        exercises_client: ExercisesClient,
        function_course: CourseFixture
) -> ExerciseFixture:
    """
    Создает новое задание перед каждым тестом.

    :param exercises_client: API-клиент для создания задания.
    :param function_course: Курс, в котором создается задание.
    :return: Запрос и ответ создания задания.
    """
    request = CreateExerciseRequestSchema(
        course_id=function_course.response.course.id
    )
    response = exercises_client.create_exercise(request)
    return ExerciseFixture(request=request, response=response)
