import pytest

from helpers import (
    create_registered_courier,
    delete_courier_by_id,
    delete_created_couriers,
)


@pytest.fixture
def created_courier():
    courier = create_registered_courier()
    yield courier

    delete_courier_by_id(courier["id"])


@pytest.fixture
def courier_cleanup():
    couriers = []
    yield couriers

    delete_created_couriers(couriers)
