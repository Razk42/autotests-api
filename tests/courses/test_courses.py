from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from clients.courses.courses_client import CoursesClient
from clients.courses.courses_schema import (
    CreateCourseRequestSchema,
    CreateCourseResponseSchema,
    GetCoursesQuerySchema,
    GetCoursesResponseSchema,
    UpdateCourseRequestSchema,
    UpdateCourseResponseSchema,
)
from fixtures.courses import CourseFixture
from fixtures.files import FileFixture
from fixtures.users import UserFixture
from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStory
from tools.allure.tags import AllureTag
from tools.assertions.base import assert_status_code
from tools.assertions.courses import (
    assert_create_course_response,
    assert_get_courses_response,
    assert_update_course_response,
)
from tools.assertions.schema import validate_json_schema


@pytest.mark.courses
@pytest.mark.regression
@allure.tag(AllureTag.COURSES, AllureTag.REGRESSION)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.COURSES)
@allure.parent_suite(AllureEpic.LMS)
@allure.suite(AllureFeature.COURSES)
class TestCourses:
    """
    Тесты для работы с курсами.
    """

    @allure.tag(AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.title("Create course")
    @allure.severity(Severity.BLOCKER)
    @allure.sub_suite(AllureStory.CREATE_ENTITY)
    def test_create_course(
            self,
            courses_client: CoursesClient,
            function_user: UserFixture,
            function_file: FileFixture
    ) -> None:
        """
        Проверяет успешное создание курса.

        :param courses_client: API-клиент для работы с курсами.
        :param function_user: Пользователь, который создает курс.
        :param function_file: Файл для превью курса.
        """
        # Формируем и отправляем запрос на создание курса
        request = CreateCourseRequestSchema(
            preview_file_id=function_file.response.file.id,
            created_by_user_id=function_user.response.user.id
        )
        response = courses_client.create_course_api(request)
        response_data = CreateCourseResponseSchema.model_validate_json(
            response.text
        )

        # Проверяем статус-код и тело ответа
        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_create_course_response(request, response_data)

        # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
        validate_json_schema(
            response.json(),
            response_data.model_json_schema()
        )

    @allure.tag(AllureTag.GET_ENTITIES)
    @allure.story(AllureStory.GET_ENTITIES)
    @allure.title("Get courses")
    @allure.severity(Severity.BLOCKER)
    @allure.sub_suite(AllureStory.GET_ENTITIES)
    def test_get_courses(
            self,
            courses_client: CoursesClient,
            function_user: UserFixture,
            function_course: CourseFixture
    ) -> None:
        """
        Проверяет получение списка курсов пользователя.

        :param courses_client: API-клиент для работы с курсами.
        :param function_user: Пользователь, курсы которого запрашиваем.
        :param function_course: Курс, созданный перед тестом.
        """
        # Запрашиваем список курсов созданного пользователя
        query = GetCoursesQuerySchema(user_id=function_user.response.user.id)
        response = courses_client.get_courses_api(query)
        response_data = GetCoursesResponseSchema.model_validate_json(
            response.text
        )

        # Проверяем статус-код и тело ответа
        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_courses_response(response_data, [function_course.response])

        # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
        validate_json_schema(
            response.json(),
            response_data.model_json_schema()
        )

    @allure.tag(AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.title("Update course")
    @allure.severity(Severity.CRITICAL)
    @allure.sub_suite(AllureStory.UPDATE_ENTITY)
    def test_update_course(
            self,
            courses_client: CoursesClient,
            function_course: CourseFixture
    ) -> None:
        """
        Проверяет успешное обновление курса.

        :param courses_client: API-клиент для работы с курсами.
        :param function_course: Курс, созданный перед тестом.
        """
        # Формируем и отправляем запрос на обновление курса
        request = UpdateCourseRequestSchema()
        response = courses_client.update_course_api(
            function_course.response.course.id,
            request
        )
        response_data = UpdateCourseResponseSchema.model_validate_json(
            response.text
        )

        # Проверяем статус-код и тело ответа
        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_update_course_response(request, response_data)

        # Проверяем, что тело ответа соответствует ожидаемой JSON-схеме
        validate_json_schema(
            response.json(),
            response_data.model_json_schema()
        )
