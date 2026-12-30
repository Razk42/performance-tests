from pydantic import BaseModel, HttpUrl


class HTTPClientConfig(BaseModel):
    """
    Настройки HTTP-клиента, подходят для любого HTTP-сервиса.

    url: Адрес сервиса.
    timeout: Таймаут запроса в секундах.
    keepalive_expiry: Сколько секунд хранить неактивное соединение.
    """
    url: HttpUrl
    timeout: float = 100.0
    keepalive_expiry: float = 4.0

    @property
    def client_url(self) -> str:
        """
        HttpUrl - это объект, а httpx.Client ожидает адрес строкой.

        :return: Адрес сервиса в виде строки.
        """
        return str(self.url)
