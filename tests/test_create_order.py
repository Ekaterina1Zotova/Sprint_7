import pytest
import requests
import helpers

BASE_URL = helpers.BASE_URL


class TestCreateOrder:

    @pytest.mark.parametrize('colors', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        []
    ])
    def test_create_order_with_colors(self, colors):
        payload = {
            "firstName": helpers.generate_random_string(10),
            "lastName": helpers.generate_random_string(10),
            "address": "ул. Тестовая, 1",
            "metroStation": 4,
            "phone": "+79990000000",
            "rentTime": 5,
            "deliveryDate": "2026-12-20",
            "comment": "Тест",
            "color": colors
        }
        response = requests.post(f'{BASE_URL}/api/v1/orders', json=payload)
        assert response.status_code == 201
        assert 'track' in response.json()
