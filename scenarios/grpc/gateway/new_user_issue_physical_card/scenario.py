from locust import task

from clients.grpc.gateway.locust import GatewayGRPCSequentialTaskSet
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (  # noqa: E501
    OpenDebitCardAccountResponse
)
from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserResponse
)
from tools.locust.user import LocustBaseUser


class IssuePhysicalCardSequentialTaskSet(GatewayGRPCSequentialTaskSet):
    """
    gRPC-сценарий выпуска физической карты новым пользователем.
    Задачи выполняются строго по очереди.
    """
    # Ответы предыдущих шагов, нужны для следующих задач
    create_user_response: CreateUserResponse | None = None
    open_debit_card_account_response: (
        OpenDebitCardAccountResponse | None
    ) = None

    @task
    def create_user(self) -> None:
        """
        Создает нового пользователя.
        """
        self.create_user_response = self.users_gateway_client.create_user()

    @task
    def open_debit_card_account(self) -> None:
        """
        Открывает дебетовый счет, если пользователь создан.
        """
        if not self.create_user_response:
            return

        self.open_debit_card_account_response = (
            self.accounts_gateway_client.open_debit_card_account(
                user_id=self.create_user_response.user.id
            )
        )

    @task
    def issue_physical_card(self) -> None:
        """
        Выпускает физическую карту, если счет открыт.
        """
        if not self.open_debit_card_account_response:
            return

        self.cards_gateway_client.issue_physical_card(
            user_id=self.create_user_response.user.id,
            account_id=self.open_debit_card_account_response.account.id
        )


class IssuePhysicalCardScenarioUser(LocustBaseUser):
    """
    Виртуальный пользователь, который выполняет сценарий
    IssuePhysicalCardSequentialTaskSet.
    """
    tasks = [IssuePhysicalCardSequentialTaskSet]
