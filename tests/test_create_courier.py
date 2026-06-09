import allure
import pytest

from api_client import scooter_api_client
from data import CourierData, ResponseMessages
from helpers import generate_unique_courier


@allure.feature("Courier")
@allure.story("Create courier")
class TestCreateCourier:
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_cleanup):
        courier_payload = generate_unique_courier()
        courier_cleanup.append(courier_payload)

        response = scooter_api_client.create_courier(courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_returns_error(self, created_courier):
        duplicate_response = scooter_api_client.create_courier(created_courier["payload"])

        assert duplicate_response.status_code == 409
        assert duplicate_response.json()["message"] == ResponseMessages.CREATE_COURIER_DUPLICATE

    @allure.title("Для создания курьера нужны обязательные поля")
    @pytest.mark.parametrize("field", CourierData.CREATE_REQUIRED_FIELDS)
    def test_create_courier_without_required_field_returns_error(
        self,
        field,
    ):
        courier_payload = generate_unique_courier()
        courier_payload.pop(field)
        response = scooter_api_client.create_courier(courier_payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.CREATE_COURIER_NOT_ENOUGH_DATA
