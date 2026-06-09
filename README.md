# Sprint_7 API tests

Учебный проект для API-тестирования сервиса Яндекс Самокат.

Базовый URL: `https://qa-scooter.praktikum-services.ru`

## Технологии

- `pytest`
- `requests`
- `allure-pytest`

## Структура

- `urls.py` - базовый URL и эндпоинты.
- `data.py` - тестовые payload-данные и ожидаемые сообщения ошибок.
- `api_client.py` - клиент для запросов к API.
- `helpers.py` - генерация данных, подготовка и очистка тестовых сущностей.
- `conftest.py` - фикстуры для предусловий и постусловий.
- `tests/test_create_courier.py` - тесты создания курьера.
- `tests/test_login_courier.py` - тесты логина курьера.
- `tests/test_create_order.py` - тесты создания заказа.
- `tests/test_get_orders.py` - тесты получения списка заказов.

## Установка

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest
```

После запуска тестов Allure-результаты сохраняются в папку `allure_results`.

## Allure-отчет

Открыть Allure-отчет:

```bash
allure serve allure_results
```
