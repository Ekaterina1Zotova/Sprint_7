import pytest
import requests
import helpers

BASE_URL = helpers.BASE_URL


class TestCreateCourier:

    def test_courier_can_be_created(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        response = requests.post(f'{BASE_URL}/api/v1/courier', data=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # Очистка
        login_resp = helpers.login_courier(payload["login"], payload["password"])
        courier_id = login_resp.json().get('id')
        if courier_id:
            helpers.delete_courier(courier_id)

    def test_cannot_create_two_same_couriers(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        # Первый запрос — создаём
        requests.post(f'{BASE_URL}/api/v1/courier', data=payload)
        # Второй запрос — дубликат
        response = requests.post(f'{BASE_URL}/api/v1/courier', data=payload)

        assert response.status_code == 409
        assert 'Этот логин уже используется. Попробуйте другой.' == response.json().get('message')

        # Очистка
        login_resp = helpers.login_courier(payload["login"], payload["password"])
        courier_id = login_resp.json().get('id')
        if courier_id:
            helpers.delete_courier(courier_id)

    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_missing_required_field_returns_error(self, missing_field):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        del payload[missing_field]
        response = requests.post(f'{BASE_URL}/api/v1/courier', data=payload)

        assert response.status_code == 400
        assert 'Недостаточно данных для создания учетной записи' in response.json().get('message', '')

