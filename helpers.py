import uuid

import allure

from api_client import scooter_api_client
from data import CourierData


def generate_unique_courier():
    unique_part = uuid.uuid4().hex[:10]
    courier = CourierData.PAYLOAD.copy()
    courier["login"] = f"{courier['login']}_{unique_part}"
    courier["password"] = f"{courier['password']}_{unique_part}"
    return courier


def get_login_payload(courier):
    return {
        "login": courier["login"],
        "password": courier["password"],
    }


@allure.step("Подготовить зарегистрированного курьера")
def create_registered_courier():
    courier_payload = generate_unique_courier()
    scooter_api_client.create_courier(courier_payload)
    login_response = scooter_api_client.login_courier(get_login_payload(courier_payload))
    courier_id = login_response.json().get("id")

    return {
        "payload": courier_payload,
        "id": courier_id,
    }


@allure.step("Удалить курьера по id")
def delete_courier_by_id(courier_id):
    if courier_id:
        scooter_api_client.delete_courier(courier_id)


@allure.step("Удалить курьера по данным авторизации")
def delete_courier_by_payload(courier_payload):
    login_response = scooter_api_client.login_courier(get_login_payload(courier_payload))
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        delete_courier_by_id(courier_id)


@allure.step("Удалить созданных в тесте курьеров")
def delete_created_couriers(couriers):
    for courier in couriers:
        delete_courier_by_payload(courier)
