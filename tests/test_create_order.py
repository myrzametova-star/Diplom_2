import allure
import requests
from urls import Urls
from data import ResponseMessages


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients_success(self, user_credentials, valid_ingredients):
        _, token = user_credentials
        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": token},
            json={"ingredients": valid_ingredients}
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_unauthorized_with_ingredients_success(self, valid_ingredients):
        response = requests.post(
            Urls.ORDERS,
            json={"ingredients": valid_ingredients}
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_400(self, user_credentials):
        _, token = user_credentials
        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": token},
            json={"ingredients": []}
        )

        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert body["message"] == ResponseMessages.NO_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredient_hash_returns_500(self, user_credentials):
        _, token = user_credentials
        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": token},
            json={"ingredients": ["invalid_hash_12345"]}
        )

        assert response.status_code == 500
