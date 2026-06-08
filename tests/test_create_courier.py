import allure
import pytest

from data import (
    CREATE_COURIER_DUPLICATE_MESSAGE,
    CREATE_COURIER_NOT_ENOUGH_DATA_MESSAGE,
    CREATE_COURIER_REQUIRED_FIELDS,
)
from helpers import create_courier


@allure.feature("Courier")
@allure.story("Create courier")
class TestCreateCourier:
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_payload, courier_cleanup):
        response = create_courier(courier_payload)
        courier_cleanup.append(courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_returns_error(self, courier_payload, courier_cleanup):
        create_response = create_courier(courier_payload)
        courier_cleanup.append(courier_payload)
        duplicate_response = create_courier(courier_payload)

        assert create_response.status_code == 201
        assert create_response.json() == {"ok": True}
        assert duplicate_response.status_code == 409
        assert duplicate_response.json()["message"] == CREATE_COURIER_DUPLICATE_MESSAGE

    @allure.title("Для создания курьера нужны обязательные поля")
    @pytest.mark.parametrize("field", CREATE_COURIER_REQUIRED_FIELDS)
    def test_create_courier_without_required_field_returns_error(
        self,
        courier_payload,
        field,
    ):
        courier_payload.pop(field)
        response = create_courier(courier_payload)

        assert response.status_code == 400
        assert response.json()["message"] == CREATE_COURIER_NOT_ENOUGH_DATA_MESSAGE
