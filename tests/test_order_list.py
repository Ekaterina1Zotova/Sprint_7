import requests
import helpers

BASE_URL = helpers.BASE_URL


class TestOrderList:

    def test_order_list_returns_list(self):
        response = requests.get(f'{BASE_URL}/api/v1/orders')
        assert response.status_code == 200
        assert isinstance(response.json().get('orders'), list)
