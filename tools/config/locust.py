from pydantic import BaseModel


class LocustUserConfig(BaseModel):
    """
    Настройки виртуального пользователя Locust.

    wait_time_min: Минимальная пауза между задачами в секундах.
    wait_time_max: Максимальная пауза между задачами в секундах.
    """
    wait_time_min: float = 1
    wait_time_max: float = 3
