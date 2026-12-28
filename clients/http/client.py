from typing import Any, TypedDict

from httpx import URL, Client, QueryParams, Response


class HTTPClientExtensions(TypedDict, total=False):
    """
    Дополнительные данные, которые передаются вместе с запросом.

    route: Логическое имя маршрута для группировки метрик.
    """
    route: str


class HTTPClient:
    """
    Базовый HTTP API клиент, принимающий объект httpx.Client.

    :param client: Экземпляр httpx.Client для выполнения HTTP-запросов.
    """

    def __init__(self, client: Client) -> None:
        """
        Инициализирует базовый HTTP API клиент.

        :param client: Экземпляр httpx.Client для выполнения HTTP-запросов.
        """
        self.client = client

    def get(
            self,
            url: URL | str,
            params: QueryParams | None = None,
            extensions: HTTPClientExtensions | None = None
    ) -> Response:
        """
        Выполняет GET-запрос.

        :param url: URL-адрес эндпоинта.
        :param params: GET-параметры запроса (например, ?key=value).
        :param extensions: Дополнительные данные запроса (например, route).
        :return: Объект Response с данными ответа.
        """
        return self.client.get(url, params=params, extensions=extensions)

    def post(
            self,
            url: URL | str,
            json: Any | None = None,
            extensions: HTTPClientExtensions | None = None
    ) -> Response:
        """
        Выполняет POST-запрос.

        :param url: URL-адрес эндпоинта.
        :param json: Данные в формате JSON.
        :param extensions: Дополнительные данные запроса (например, route).
        :return: Объект Response с данными ответа.
        """
        return self.client.post(url, json=json, extensions=extensions)
