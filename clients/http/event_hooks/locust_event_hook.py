import time
from collections.abc import Callable

from httpx import HTTPError, HTTPStatusError, Request, Response
from locust.env import Environment


def locust_request_event_hook(request: Request) -> None:
    """
    Хук HTTPX, который вызывается перед отправкой запроса.
    Сохраняет текущее время в request.extensions["start_time"],
    чтобы потом рассчитать время ответа.

    :param request: Объект httpx.Request, который будет отправлен.
    """
    request.extensions["start_time"] = time.time()


def locust_response_event_hook(
        environment: Environment
) -> Callable[[Response], None]:
    """
    Создает хук HTTPX, который вызывается после получения ответа.
    Хук считает время ответа и отправляет метрики в Locust.

    :param environment: Объект окружения Locust, через который
        отправляются метрики.
    :return: Функция-хук для события response.
    """

    def inner(response: Response) -> None:
        exception: HTTPError | HTTPStatusError | None = None

        try:
            # Проверяем статус ответа (4xx, 5xx считаются ошибкой)
            response = response.raise_for_status()
        except (HTTPError, HTTPStatusError) as error:
            exception = error

        request = response.request
        # Берем логическое имя маршрута, а если его нет - путь из URL
        route = request.extensions.get("route", request.url.path)
        # Время начала запроса, сохраненное в locust_request_event_hook
        start_time = request.extensions.get("start_time", time.time())
        # Длительность запроса в миллисекундах
        response_time = (time.time() - start_time) * 1000
        # Размер тела ответа
        response_length = len(response.read())

        # Отправляем событие в Locust
        environment.events.request.fire(
            name=f"{request.method} {route}",
            context=None,
            response=response,
            exception=exception,
            request_type="HTTP",
            response_time=response_time,
            response_length=response_length
        )

    return inner
