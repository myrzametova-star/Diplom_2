import allure
import pytest
from conftest import register_user
from data import generate_user_data, ResponseMessages


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, user_tokens_for_cleanup):
        payload = generate_user_data()
        response = register_user(payload)
        token = response.json().get("accessToken")
        if token:
            user_tokens_for_cleanup.append(token)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_403(self, user_credentials):
        payload, _ = user_credentials
        response = register_user(payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.USER_EXISTS

    @allure.title("Создание пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_returns_403(self, missing_field):
        payload = generate_user_data()
        del payload[missing_field]

        response = register_user(payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.REQUIRED_FIELDS

