import allure
import pytest
import requests
import urllib3
from urls import Urls
from data import generate_user_data

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


@allure.step("Зарегистрировать пользователя")
def register_user(payload):
    return requests.post(Urls.REGISTER, json=payload)


@allure.step("Удалить пользователя")
def delete_user(token):
    return requests.delete(Urls.USER, headers={"Authorization": token})


@allure.step("Получить список ингредиентов")
def get_ingredients():
    return requests.get(Urls.INGREDIENTS)


@pytest.fixture(autouse=True)
def disable_ssl_verification(monkeypatch):
    old_send = requests.Session.send

    def new_send(self, request, **kwargs):
        kwargs["verify"] = False
        return old_send(self, request, **kwargs)

    monkeypatch.setattr(requests.Session, "send", new_send)


@pytest.fixture
def user_credentials():
    payload = generate_user_data()
    response = register_user(payload)
    token = response.json().get("accessToken")

    yield payload, token

    if token:
        delete_user(token)


@pytest.fixture
def user_tokens_for_cleanup():
    tokens = []
    yield tokens
    for token in tokens:
        delete_user(token)


@pytest.fixture
def valid_ingredients():
    response = get_ingredients()
    ingredients_data = response.json().get("data", [])
    return [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]


