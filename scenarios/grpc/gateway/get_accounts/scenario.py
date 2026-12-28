from locust import User, between, task

from clients.grpc.gateway.locust import GatewayGRPCTaskSet
from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserResponse
)


class GetAccountsTaskSet(GatewayGRPCTaskSet):
    """
    Набор задач для сценария получения списка счетов через gRPC.
    Задачи выполняются в случайном порядке с учетом веса.
    """
    # Ответ на создание пользователя, общий для всех задач
    create_user_response: CreateUserResponse | None = None

    @task(2)
    def create_user(self) -> None:
        """
        Создает нового пользователя и сохраняет ответ для других задач.
        """
        self.create_user_response = self.users_gateway_client.create_user()

    @task(2)
    def open_deposit_account(self) -> None:
        """
        Открывает депозитный счет, если пользователь уже создан.
        """
        if not self.create_user_response:
            return

        self.accounts_gateway_client.open_deposit_account(
            user_id=self.create_user_response.user.id
        )

    @task(6)
    def get_accounts(self) -> None:
        """
        Получает список счетов, если пользователь уже создан.
        """
        if not self.create_user_response:
            return

        self.accounts_gateway_client.get_accounts(
            user_id=self.create_user_response.user.id
        )


class GetAccountsScenarioUser(User):
    """
    Виртуальный пользователь, который выполняет задачи GetAccountsTaskSet.
    """
    host = "localhost"
    tasks = [GetAccountsTaskSet]
    wait_time = between(1, 3)
