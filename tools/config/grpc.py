from pydantic import BaseModel


class GRPCClientConfig(BaseModel):
    """
    Настройки gRPC-клиента, подходят для любого gRPC-сервиса.

    host: Хост сервиса.
    port: Порт сервиса.
    """
    host: str
    port: int

    @property
    def client_url(self) -> str:
        """
        :return: Адрес в формате host:port для insecure_channel.
        """
        return f"{self.host}:{self.port}"
