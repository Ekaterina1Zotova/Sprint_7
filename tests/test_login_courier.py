import pytest
import requests
import helpers

BASE_URL = helpers.BASE_URL


class TestLoginCourier:

    def test_courier_can_login(self, create_and_delete_courier):
        login_pass = create_and_delete_courier
        response = helpers.login_courier(login_pass[0], login_pass[1])
        assert response.status_code == 200
        assert 'id' in response.json()

    def test_missing_login_returns_error(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10)
        }
        del payload['login']
        response = requests.post(f'{BASE_URL}/api/v1/courier/login', data=payload)

        assert response.status_code == 400
        assert 'Недостаточно данных для входа' in response.json().get('message', '')

    @pytest.mark.xfail(reason='Баг: при отсутствии password сервис не отвечает, '
                             'шлюз возвращает 504 вместо 400 из документации')
    def test_missing_password_returns_error(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10)
        }
        del payload['password']
        response = requests.post(f'{BASE_URL}/api/v1/courier/login', data=payload)

        assert response.status_code == 400
        assert 'Недостаточно данных для входа' in response.json().get('message', '')

    def test_wrong_login_returns_error(self, create_and_delete_courier):
        login_pass = create_and_delete_courier
        response = helpers.login_courier('wrong_' + login_pass[0], login_pass[1])

        assert response.status_code == 404
        assert 'Учетная запись не найдена' in response.json().get('message', '')

    def test_nonexistent_user_returns_error(self):
        response = helpers.login_courier(
            helpers.generate_random_string(10),
            helpers.generate_random_string(10)
        )
        assert response.status_code == 404
        assert 'Учетная запись не найдена' in response.json().get('message', '')
