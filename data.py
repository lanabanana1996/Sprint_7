from datetime import date, timedelta


class CourierData:
    PAYLOAD = {
        "login": "test_courier",
        "password": "123456",
        "firstName": "Ivan",
    }
    CREATE_REQUIRED_FIELDS = ["login", "password"]
    LOGIN_REQUIRED_FIELDS = ["login"]
    EMPTY_PASSWORD = ""
    WRONG_LOGIN_SUFFIX = "_wrong"
    WRONG_PASSWORD_SUFFIX = "_wrong"


class OrderData:
    PAYLOAD = {
        "firstName": "Ivan",
        "lastName": "Petrov",
        "address": "Moscow, Test street, 1",
        "metroStation": 4,
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": "Test order",
    }
    COLORS = [
        (["BLACK"], "black"),
        (["GREY"], "grey"),
        (["BLACK", "GREY"], "black_and_grey"),
        ([], "without_color"),
    ]
    GET_ORDERS_PARAMS = {"limit": 1, "page": 0}


class ResponseMessages:
    CREATE_COURIER_DUPLICATE = "Этот логин уже используется. Попробуйте другой."
    CREATE_COURIER_NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
    LOGIN_NOT_ENOUGH_DATA = "Недостаточно данных для входа"
    LOGIN_NOT_FOUND = "Учетная запись не найдена"
