import requests
import pytest

from helpers import generate_courier_data, delete_courier
from urls import PAGE_URL
from data import INVALID_COURIER_CREDENTIALS_LOGIN


class TestLoginCourier:
    def test_login_courier_is_possible(self):
        payload = generate_courier_data()

        response_create_courier = requests.post(
            f"{PAGE_URL}api/v1/courier", data=payload
        )

        assert response_create_courier.status_code == 201

        login_body = {"login": payload["login"], "password": payload["password"]}

        response_login_courier = requests.post(
            f"{PAGE_URL}api/v1/courier/login", data=login_body
        )

        assert response_login_courier.status_code == 200
        assert "id" in response_login_courier.json()

        delete_courier(payload["login"], payload["password"])

    @pytest.mark.parametrize(
        "payload",
        INVALID_COURIER_CREDENTIALS_LOGIN,
        ids=["withoutPassword", "withoutLogin"],
    )
    def test_login_without_required_fields(self, payload):
        response = requests.post(f"{PAGE_URL}api/v1/courier/login", data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    def test_login_with_invalid_credentials(self):
        payload = generate_courier_data()

        login_body = {"login": payload["login"], "password": payload["login"]}

        response_login_courier = requests.post(
            f"{PAGE_URL}api/v1/courier/login", data=login_body
        )

        assert response_login_courier.status_code == 404
        assert response_login_courier.json()["message"] == "Учетная запись не найдена"
