import pytest

from helpers import (
    create_courier,
    delete_courier,
    generate_unique_courier,
    get_login_payload,
    login_courier,
)


@pytest.fixture
def courier_payload():
    return generate_unique_courier()


@pytest.fixture
def created_courier(courier_payload):
    create_response = create_courier(courier_payload)
    assert create_response.status_code == 201

    login_response = login_courier(get_login_payload(courier_payload))
    assert login_response.status_code == 200

    courier_id = login_response.json()["id"]
    yield {"payload": courier_payload, "id": courier_id}

    delete_courier(courier_id)


@pytest.fixture
def courier_cleanup():
    couriers = []
    yield couriers

    for courier in couriers:
        login_response = login_courier(get_login_payload(courier))
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                delete_courier(courier_id)
