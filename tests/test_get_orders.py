import allure

from data import GET_ORDERS_PARAMS
from helpers import get_orders


@allure.feature("Orders")
@allure.story("Get orders")
class TestGetOrders:
    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_success(self):
        response = get_orders(GET_ORDERS_PARAMS)
        body = response.json()

        assert response.status_code == 200
        assert "orders" in body
        assert isinstance(body["orders"], list)
