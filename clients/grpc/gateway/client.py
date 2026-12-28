from grpc import Channel, insecure_channel


def build_gateway_grpc_client() -> Channel:
    """
    Функция создаёт gRPC-канал к сервису grpc-gateway.

    :return: gRPC-канал (Channel), настроенный на адрес localhost:9003.
    """
    return insecure_channel("localhost:9003")
