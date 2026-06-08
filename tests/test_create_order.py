import allure
import pytest

from data import ORDER_COLORS, ORDER_PAYLOAD
from helpers import create_order


@allure.feature("Orders")
@allure.story("Create order")
class TestCreateOrder:
    @allure.title("Заказ можно создать с цветом BLACK, GREY, двумя цветами или без цвета")
    @pytest.mark.parametrize("colors, color_name", ORDER_COLORS)
    def test_create_order_with_different_colors_success(self, colors, color_name):
        payload = ORDER_PAYLOAD.copy()
        payload["color"] = colors

        response = create_order(payload)
        body = response.json()

        assert response.status_code == 201
        assert "track" in body
        assert isinstance(body["track"], int)
