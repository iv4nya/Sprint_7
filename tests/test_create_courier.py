import requests
import pytest
from helpers import (
    generate_courier_data,
    delete_courier
)
from urls import PAGE_URL
from data import TEST_USER_CREDENTIALS, INVALID_COURIER_CREDENTIALS_CREATE_COURIER


class TestCreateCourier:

    def test_create_courier_is_possible(self):
        payload = generate_courier_data()

        response = requests.post(f"{PAGE_URL}api/v1/courier", data=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        delete_courier(payload["login"], payload["password"])

    def test_create_same_courier_not_possible(self):
        payload = TEST_USER_CREDENTIALS

        response = requests.post(f"{PAGE_URL}api/v1/courier", data=payload)

        assert response.status_code == 409
        assert response.json()['message'] == "Этот логин уже используется"

    @pytest.mark.parametrize('payload', INVALID_COURIER_CREDENTIALS_CREATE_COURIER, ids=['without_login', 'without_password'])
    def test_create_courier_without_required_field(self, payload):

        response = requests.post(f'{PAGE_URL}api/v1/courier', data=payload)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для создания учетной записи'

    