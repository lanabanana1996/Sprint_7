import allure

from api_client import scooter_api_client
from data import OrderData


@allure.feature("Orders")
@allure.story("Get orders")
class TestGetOrders:
    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_success(self):
        response = scooter_api_client.get_orders(OrderData.GET_ORDERS_PARAMS)
        body = response.json()

        assert response.status_code == 200
        assert "orders" in body
        assert isinstance(body["orders"], list)
