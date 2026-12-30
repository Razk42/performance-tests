from locust import task

from clients.http.gateway.accounts.schema import (
    OpenDebitCardAccountResponseSchema
)
from clients.http.gateway.locust import GatewayHTTPSequentialTaskSet
from clients.http.gateway.operations.schema import (
    MakeTopUpOperationResponseSchema
)
from clients.http.gateway.users.schema import CreateUserResponseSchema
from tools.locust.user import LocustBaseUser


class MakeTopUpOperationSequentialTaskSet(GatewayHTTPSequentialTaskSet):
    """
    Сценарий пополнения счета новым пользователем.
    Задачи выполняются строго по очереди.
    """
    # Ответы предыдущих шагов, нужны для следующих задач
    create_user_response: CreateUserResponseSchema | None = None
    open_debit_card_account_response: (
        OpenDebitCardAccountResponseSchema | None
    ) = None
    make_top_up_operation_response: (
        MakeTopUpOperationResponseSchema | None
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
    def make_top_up_operation(self) -> None:
        """
        Пополняет счет, если он открыт.
        """
        if not self.open_debit_card_account_response:
            return

        account = self.open_debit_card_account_response.account
        self.make_top_up_operation_response = (
            self.operations_gateway_client.make_top_up_operation(
                card_id=account.cards[0].id,
                account_id=account.id
            )
        )

    @task
    def get_operations(self) -> None:
        """
        Получает список операций по счету.
        """
        if not self.open_debit_card_account_response:
            return

        self.operations_gateway_client.get_operations(
            account_id=self.open_debit_card_account_response.account.id
        )

    @task
    def get_operations_summary(self) -> None:
        """
        Получает статистику по операциям.
        """
        if not self.open_debit_card_account_response:
            return

        self.operations_gateway_client.get_operations_summary(
            account_id=self.open_debit_card_account_response.account.id
        )

    @task
    def get_operation(self) -> None:
        """
        Получает информацию об операции пополнения.
        """
        if not self.make_top_up_operation_response:
            return

        self.operations_gateway_client.get_operation(
            operation_id=self.make_top_up_operation_response.operation.id
        )


class MakeTopUpOperationScenarioUser(LocustBaseUser):
    """
    Виртуальный пользователь, который выполняет сценарий
    MakeTopUpOperationSequentialTaskSet.
    """
    tasks = [MakeTopUpOperationSequentialTaskSet]
