import pytest
import helpers


@pytest.fixture
def create_and_delete_courier():
    login_pass = helpers.register_new_courier_and_return_login_password()
    yield login_pass
    response = helpers.login_courier(login_pass[0], login_pass[1])
    if response.status_code == 200:
        courier_id = response.json().get('id')
        helpers.delete_courier(courier_id)
