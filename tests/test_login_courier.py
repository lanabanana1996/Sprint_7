import allure
import pytest

from data import (
    EMPTY_PASSWORD,
    LOGIN_COURIER_REQUIRED_FIELDS,
    LOGIN_NOT_ENOUGH_DATA_MESSAGE,
    LOGIN_NOT_FOUND_MESSAGE,
    WRONG_LOGIN_SUFFIX,
    WRONG_PASSWORD_SUFFIX,
)
from helpers import generate_unique_courier, get_login_payload, login_courier


@allure.feature("Courier")
@allure.story("Login courier")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться")
    def test_login_courier_success(self, created_courier):
        response = login_courier(get_login_payload(created_courier["payload"]))
        body = response.json()

        assert response.status_code == 200
        assert "id" in body
        assert isinstance(body["id"], int)

    @allure.title("Нельзя авторизоваться с неверным логином")
    def test_login_courier_with_wrong_login_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["login"] = f"{login_payload['login']}{WRONG_LOGIN_SUFFIX}"
        response = login_courier(login_payload)

        assert response.status_code == 404
        assert response.json()["message"] == LOGIN_NOT_FOUND_MESSAGE

    @allure.title("Нельзя авторизоваться с неверным паролем")
    def test_login_courier_with_wrong_password_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["password"] = f"{login_payload['password']}{WRONG_PASSWORD_SUFFIX}"
        response = login_courier(login_payload)

        assert response.status_code == 404
        assert response.json()["message"] == LOGIN_NOT_FOUND_MESSAGE

    @allure.title("Для авторизации нужны обязательные поля")
    @pytest.mark.parametrize("field", LOGIN_COURIER_REQUIRED_FIELDS)
    def test_login_courier_without_required_field_returns_error(
        self,
        created_courier,
        field,
    ):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload.pop(field)
        response = login_courier(login_payload)

        assert response.status_code == 400
        assert response.json()["message"] == LOGIN_NOT_ENOUGH_DATA_MESSAGE

    @allure.title("Нельзя авторизоваться с пустым обязательным полем password")
    def test_login_courier_with_empty_password_returns_error(self, created_courier):
        login_payload = get_login_payload(created_courier["payload"])
        login_payload["password"] = EMPTY_PASSWORD
        response = login_courier(login_payload)

        assert response.status_code == 400
        assert response.json()["message"] == LOGIN_NOT_ENOUGH_DATA_MESSAGE

    @allure.title("Нельзя авторизоваться под несуществующим курьером")
    def test_login_nonexistent_courier_returns_error(self):
        response = login_courier(get_login_payload(generate_unique_courier()))

        assert response.status_code == 404
        assert response.json()["message"] == LOGIN_NOT_FOUND_MESSAGE
