import logging

from httpx import Client, Limits
from locust.env import Environment

from clients.http.event_hooks.locust_event_hook import (
    locust_request_event_hook,
    locust_response_event_hook
)


def build_gateway_http_client() -> Client:
    """
    Функция создаёт экземпляр httpx.Client с базовыми настройками
    для сервиса http-gateway.

    :return: Готовый к использованию объект httpx.Client.
    """
    return Client(timeout=100, base_url="http://localhost:8003")


def build_gateway_locust_http_client(environment: Environment) -> Client:
    """
    Функция создаёт экземпляр httpx.Client для нагрузочного тестирования.
    Хуки клиента измеряют каждый запрос и отправляют метрики в Locust.

    :param environment: Объект окружения Locust.
    :return: Объект httpx.Client с хуками для сбора метрик.
    """
    # Отключаем INFO-логи httpx, чтобы они не засоряли консоль под нагрузкой
    logging.getLogger("httpx").setLevel(logging.WARNING)

    return Client(
        timeout=100,
        base_url="http://localhost:8003",
        # Сервер закрывает неактивные соединения через 5 секунд. Закрываем их
        # раньше, иначе запрос может попасть в уже закрытое соединение
        limits=Limits(keepalive_expiry=4),
        event_hooks={
            "request": [locust_request_event_hook],
            "response": [locust_response_event_hook(environment)]
        }
    )
