import grpc.experimental.gevent as grpc_gevent
from grpc import Channel

# Включаем поддержку gevent в gRPC. Без этого вызовы gRPC будут блокировать
# остальных виртуальных пользователей в нагрузочных тестах (например, в Locust)
grpc_gevent.init_gevent()


class GRPCClient:
    """
    Базовый класс gRPC-клиента.

    Хранит общий канал (Channel) для связи с gRPC-сервером.
    От него наследуются клиенты для конкретных сервисов.
    """

    def __init__(self, channel: Channel) -> None:
        """
        Инициализирует базовый gRPC-клиент.

        :param channel: gRPC-канал для подключения к серверу.
        """
        self.channel = channel
