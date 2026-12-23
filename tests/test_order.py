import requests
import pytest

from data import ORDER_BODY_WITH_TWO_COLOURS, ORDER_BODY_WITH_ONE_COLOUR, ORDER_BODY_WITHOUT_COLOURS
from urls import PAGE_URL


class TestOrder:
    def test_create_order_with_two_colours(self):
        payload = ORDER_BODY_WITH_TWO_COLOURS

        response = requests.post(f'{PAGE_URL}api/v1/orders', data=payload)

        assert response.status_code == 201
        assert 'track' in response.json()

    @pytest.mark.parametrize('payload', ORDER_BODY_WITH_ONE_COLOUR, ids=["BLACK", "GRAY"])
    def test_create_order_with_one_colour(self, payload):
        response = requests.post(f'{PAGE_URL}api/v1/orders', json=payload)

        assert response.status_code == 201
        assert 'track' in response.json()

    def test_create_order_without_colours(self):
        payload = ORDER_BODY_WITHOUT_COLOURS

        response = requests.post(f'{PAGE_URL}api/v1/orders', json=payload)

        assert response.status_code == 201
        assert 'track' in response.json()

    def test_get_order_list_is_possible(self):
        response = requests.get(f'{PAGE_URL}api/v1/orders')

        assert response.status_code == 200
        assert 'orders' in response.json()