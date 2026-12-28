import time
from collections.abc import Callable
from typing import Any

from grpc import ClientCallDetails, RpcError, UnaryUnaryClientInterceptor
from locust.env import Environment


class LocustInterceptor(UnaryUnaryClientInterceptor):
    """
    gRPC-интерцептор, который отправляет метрики запросов в Locust.
    """

    def __init__(self, environment: Environment) -> None:
        """
        :param environment: Объект окружения Locust, через который
            отправляются метрики.
        """
        self.environment = environment

    def intercept_unary_unary(
            self,
            continuation: Callable,
            client_call_details: ClientCallDetails,
            request: Any
    ) -> Any:
        """
        Выполняет gRPC-запрос, измеряет его и отправляет метрики в Locust.

        :param continuation: Функция, которая выполняет сам запрос.
        :param client_call_details: Детали запроса (метод, таймаут и т.д.).
        :param request: Объект запроса, который отправляется на сервер.
        :return: Результат вызова gRPC-метода.
        """
        response = None
        exception: RpcError | None = None
        start_time = time.perf_counter()
        response_length = 0

        try:
            # Выполняем запрос и дожидаемся ответа, чтобы узнать его размер
            response = continuation(client_call_details, request)
            response_length = response.result().ByteSize()
        except RpcError as error:
            exception = error

        # Отправляем событие в Locust
        self.environment.events.request.fire(
            name=client_call_details.method,
            context=None,
            response=response,
            exception=exception,
            request_type="gRPC",
            response_time=(time.perf_counter() - start_time) * 1000,
            response_length=response_length
        )

        return response
