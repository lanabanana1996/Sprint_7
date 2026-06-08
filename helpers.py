import uuid

import allure
import requests

from data import COURIER_PAYLOAD
from urls import COURIER_LOGIN_URL, COURIER_URL, ORDERS_URL


REQUEST_TIMEOUT = 10


def generate_unique_courier():
    unique_part = uuid.uuid4().hex[:10]
    courier = COURIER_PAYLOAD.copy()
    courier["login"] = f"{courier['login']}_{unique_part}"
    courier["password"] = f"{courier['password']}_{unique_part}"
    return courier


def get_login_payload(courier):
    return {
        "login": courier["login"],
        "password": courier["password"],
    }


@allure.step("Создать курьера")
def create_courier(payload):
    return requests.post(COURIER_URL, data=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Залогиниться курьером")
def login_courier(payload):
    return requests.post(COURIER_LOGIN_URL, data=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Удалить курьера")
def delete_courier(courier_id):
    return requests.delete(f"{COURIER_URL}/{courier_id}", timeout=REQUEST_TIMEOUT)


@allure.step("Создать заказ")
def create_order(payload):
    return requests.post(ORDERS_URL, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Получить список заказов")
def get_orders(params):
    return requests.get(ORDERS_URL, params=params, timeout=REQUEST_TIMEOUT * 3)
