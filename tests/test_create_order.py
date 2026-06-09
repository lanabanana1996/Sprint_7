import allure
import pytest

from api_client import scooter_api_client
from data import OrderData


@allure.feature("Orders")
@allure.story("Create order")
class TestCreateOrder:
    @allure.title("Заказ можно создать с цветом BLACK, GREY, двумя цветами или без цвета")
    @pytest.mark.parametrize("colors, color_name", OrderData.COLORS)
    def test_create_order_with_different_colors_success(self, colors, color_name):
        payload = OrderData.PAYLOAD.copy()
        payload["color"] = colors

        response = scooter_api_client.create_order(payload)
        body = response.json()

        assert response.status_code == 201
        assert "track" in body
        assert isinstance(body["track"], int)
