from locust import SequentialTaskSet, TaskSet

from clients.grpc.gateway.accounts.client import (
    AccountsGatewayGRPCClient,
    build_accounts_gateway_locust_grpc_client
)
from clients.grpc.gateway.cards.client import (
    CardsGatewayGRPCClient,
    build_cards_gateway_locust_grpc_client
)
from clients.grpc.gateway.documents.client import (
    DocumentsGatewayGRPCClient,
    build_documents_gateway_locust_grpc_client
)
from clients.grpc.gateway.operations.client import (
    OperationsGatewayGRPCClient,
    build_operations_gateway_locust_grpc_client
)
from clients.grpc.gateway.users.client import (
    UsersGatewayGRPCClient,
    build_users_gateway_locust_grpc_client
)


class GatewayGRPCTaskSet(TaskSet):
    """
    Базовый набор задач для gRPC-сценариев сервиса grpc-gateway.
    Используется, если порядок выполнения задач не важен.
    """
    users_gateway_client: UsersGatewayGRPCClient
    cards_gateway_client: CardsGatewayGRPCClient
    accounts_gateway_client: AccountsGatewayGRPCClient
    documents_gateway_client: DocumentsGatewayGRPCClient
    operations_gateway_client: OperationsGatewayGRPCClient

    def on_start(self) -> None:
        """
        Создает API-клиенты. Вызывается один раз перед запуском задач.
        """
        self.users_gateway_client = (
            build_users_gateway_locust_grpc_client(self.user.environment)
        )
        self.cards_gateway_client = (
            build_cards_gateway_locust_grpc_client(self.user.environment)
        )
        self.accounts_gateway_client = (
            build_accounts_gateway_locust_grpc_client(self.user.environment)
        )
        self.documents_gateway_client = (
            build_documents_gateway_locust_grpc_client(self.user.environment)
        )
        self.operations_gateway_client = (
            build_operations_gateway_locust_grpc_client(self.user.environment)
        )


class GatewayGRPCSequentialTaskSet(SequentialTaskSet):
    """
    Базовый набор задач для gRPC-сценариев сервиса grpc-gateway.
    Используется, если задачи должны выполняться строго по очереди.
    """
    users_gateway_client: UsersGatewayGRPCClient
    cards_gateway_client: CardsGatewayGRPCClient
    accounts_gateway_client: AccountsGatewayGRPCClient
    documents_gateway_client: DocumentsGatewayGRPCClient
    operations_gateway_client: OperationsGatewayGRPCClient

    def on_start(self) -> None:
        """
        Создает API-клиенты. Вызывается один раз перед запуском задач.
        """
        self.users_gateway_client = (
            build_users_gateway_locust_grpc_client(self.user.environment)
        )
        self.cards_gateway_client = (
            build_cards_gateway_locust_grpc_client(self.user.environment)
        )
        self.accounts_gateway_client = (
            build_accounts_gateway_locust_grpc_client(self.user.environment)
        )
        self.documents_gateway_client = (
            build_documents_gateway_locust_grpc_client(self.user.environment)
        )
        self.operations_gateway_client = (
            build_operations_gateway_locust_grpc_client(self.user.environment)
        )
