from locust import User, between

from config import settings


class LocustBaseUser(User):
    """
    Базовый виртуальный пользователь, от которого наследуются все сценарии.
    Содержит общие настройки, которые можно переопределить в сценарии.
    """
    # Обязательный для Locust атрибут, сами клиенты его не используют
    host: str = "localhost"
    # Этот класс не запускается сам, от него только наследуются
    abstract = True
    # Пауза между задачами каждого виртуального пользователя (в секундах)
    wait_time = between(
        min_wait=settings.locust_user.wait_time_min,
        max_wait=settings.locust_user.wait_time_max
    )
