import allure
import requests

from urls import COURIER_LOGIN_URL, COURIER_URL, ORDERS_URL


REQUEST_TIMEOUT = 10


class ScooterApiClient:
    @allure.step("Создать курьера")
    def create_courier(self, payload):
        return requests.post(COURIER_URL, data=payload, timeout=REQUEST_TIMEOUT)

    @allure.step("Залогиниться курьером")
    def login_courier(self, payload):
        return requests.post(COURIER_LOGIN_URL, data=payload, timeout=REQUEST_TIMEOUT)

    @allure.step("Удалить курьера")
    def delete_courier(self, courier_id):
        return requests.delete(f"{COURIER_URL}/{courier_id}", timeout=REQUEST_TIMEOUT)

    @allure.step("Создать заказ")
    def create_order(self, payload):
        return requests.post(ORDERS_URL, json=payload, timeout=REQUEST_TIMEOUT)

    @allure.step("Получить список заказов")
    def get_orders(self, params):
        return requests.get(ORDERS_URL, params=params, timeout=REQUEST_TIMEOUT * 3)


scooter_api_client = ScooterApiClient()
