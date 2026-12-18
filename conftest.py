import pytest
import requests
import urllib3
from urls import Urls
from data import generate_user_data

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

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
    response = requests.post(Urls.REGISTER, json=payload)
    token = response.json().get("accessToken")

    yield payload, token

    if token:
        requests.delete(Urls.USER, headers={"Authorization": token})

@pytest.fixture
def valid_ingredients():
    response = requests.get(Urls.INGREDIENTS)
    ingredients_data = response.json().get("data", [])
    return [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]

