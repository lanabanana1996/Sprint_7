import allure
import pytest

from api_client import scooter_api_client
from data import CourierData, ResponseMessages
from helpers import generate_unique_courier, get_login_payload


@allure.feature("Courier")
@allure.story("Login courier")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться")
    def test_login_courier_success(self, created_courier):
        response = scooter_api_client.login_courier(get_login_payload(created_courier["payload"]))
        body = response.json()

        assert response.status_code == 200
        assert "id" in body
        assert isinstance(body["id"], int)

    @allure.title("Нельзя авторизоваться с неверным логином")
    def test_login_courier_with_wrong_login_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["login"] = f"{login_payload['login']}{CourierData.WRONG_LOGIN_SUFFIX}"
        response = scooter_api_client.login_courier(login_payload)

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.LOGIN_NOT_FOUND

    @allure.title("Нельзя авторизоваться с неверным паролем")
    def test_login_courier_with_wrong_password_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["password"] = f"{login_payload['password']}{CourierData.WRONG_PASSWORD_SUFFIX}"
        response = scooter_api_client.login_courier(login_payload)

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.LOGIN_NOT_FOUND

    @allure.title("Для авторизации нужны обязательные поля")
    @pytest.mark.parametrize("field", CourierData.LOGIN_REQUIRED_FIELDS)
    def test_login_courier_without_required_field_returns_error(
        self,
        created_courier,
        field,
    ):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload.pop(field)
        response = scooter_api_client.login_courier(login_payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.LOGIN_NOT_ENOUGH_DATA

    @allure.title("Нельзя авторизоваться с пустым обязательным полем password")
    def test_login_courier_with_empty_password_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["password"] = CourierData.EMPTY_PASSWORD
        response = scooter_api_client.login_courier(login_payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.LOGIN_NOT_ENOUGH_DATA

    @allure.title("Нельзя авторизоваться под несуществующим курьером")
    def test_login_nonexistent_courier_returns_error(self):
        response = scooter_api_client.login_courier(get_login_payload(generate_unique_courier()))

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.LOGIN_NOT_FOUND
