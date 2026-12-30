from grpc import Channel, insecure_channel, intercept_channel
from locust.env import Environment

from clients.grpc.interceptors.locust_interceptor import LocustInterceptor
from config import settings


def build_gateway_grpc_client() -> Channel:
    """
    Функция создаёт gRPC-канал к сервису grpc-gateway.

    :return: gRPC-канал (Channel), настроенный на адрес из настроек.
    """
    return insecure_channel(settings.gateway_grpc_client.client_url)


def build_gateway_locust_grpc_client(environment: Environment) -> Channel:
    """
    Функция создаёт gRPC-канал для нагрузочного тестирования.
    Интерцептор измеряет каждый запрос и отправляет метрики в Locust.

    :param environment: Объект окружения Locust.
    :return: gRPC-канал с интерцептором для сбора метрик.
    """
    locust_interceptor = LocustInterceptor(environment=environment)
    channel = insecure_channel(settings.gateway_grpc_client.client_url)

    return intercept_channel(channel, locust_interceptor)
