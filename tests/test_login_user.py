import allure
import pytest
import requests
from urls import Urls
from data import ResponseMessages


@allure.step("Войти под пользователем")
def login_user(login_data):
    return requests.post(Urls.LOGIN, json=login_data)


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, user_credentials):
        payload, _ = user_credentials
        login_data = {
            "email": payload["email"],
            "password": payload["password"]
        }
        response = login_user(login_data)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Вход с неверным логином или паролем")
    @pytest.mark.parametrize("wrong_field", ["email", "password"])
    def test_login_with_wrong_credentials_returns_401(self, user_credentials, wrong_field):
        payload, _ = user_credentials
        login_data = {
            "email": payload["email"],
            "password": payload["password"]
        }
        login_data[wrong_field] = f"wrong_{login_data[wrong_field]}"

        response = login_user(login_data)

        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.INCORRECT_LOGIN

