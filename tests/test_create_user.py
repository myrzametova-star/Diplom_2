import allure
import pytest
import requests
from urls import Urls
from data import generate_user_data, ResponseMessages


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self):
        payload = generate_user_data()
        response = requests.post(Urls.REGISTER, json=payload)
        token = response.json().get("accessToken")

        try:
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
        finally:
            if token:
                requests.delete(Urls.USER, headers={"Authorization": token})

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_403(self, user_credentials):
        payload, _ = user_credentials
        response = requests.post(Urls.REGISTER, json=payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.USER_EXISTS

    @allure.title("Создание пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_returns_403(self, missing_field):
        payload = generate_user_data()
        del payload[missing_field]

        response = requests.post(Urls.REGISTER, json=payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.REQUIRED_FIELDS
