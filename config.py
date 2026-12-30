from pydantic_settings import BaseSettings, SettingsConfigDict

from tools.config.grpc import GRPCClientConfig
from tools.config.http import HTTPClientConfig
from tools.config.locust import LocustUserConfig


class Settings(BaseSettings):
    """
    Глобальная модель настроек проекта.
    Значения загружаются из переменных окружения и файла .env.

    locust_user: Настройки виртуального пользователя Locust.
    gateway_http_client: Настройки клиента для http-gateway.
    gateway_grpc_client: Настройки клиента для grpc-gateway.
    """
    model_config = SettingsConfigDict(
        # Лишние переменные в .env не считаются ошибкой
        extra="allow",
        env_file=".env",
        env_file_encoding="utf-8",
        # Разделитель вложенных настроек, например LOCUST_USER.WAIT_TIME_MIN
        env_nested_delimiter="."
    )

    locust_user: LocustUserConfig
    gateway_http_client: HTTPClientConfig
    gateway_grpc_client: GRPCClientConfig


# Единый объект настроек, его импортируют остальные модули проекта
settings = Settings()
