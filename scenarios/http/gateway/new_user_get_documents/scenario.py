from locust import task

from clients.http.gateway.accounts.schema import (
    OpenSavingsAccountResponseSchema
)
from clients.http.gateway.locust import GatewayHTTPSequentialTaskSet
from clients.http.gateway.users.schema import CreateUserResponseSchema
from tools.locust.user import LocustBaseUser


class GetDocumentsSequentialTaskSet(GatewayHTTPSequentialTaskSet):
    """
    Сценарий получения документов новым пользователем.
    Задачи выполняются строго по очереди.
    """
    # Ответы предыдущих шагов, нужны для следующих задач
    create_user_response: CreateUserResponseSchema | None = None
    open_savings_account_response: (
        OpenSavingsAccountResponseSchema | None
    ) = None

    @task
    def create_user(self) -> None:
        """
        Создает нового пользователя.
        """
        self.create_user_response = self.users_gateway_client.create_user()

    @task
    def open_savings_account(self) -> None:
        """
        Открывает сберегательный счет, если пользователь создан.
        """
        if not self.create_user_response:
            return

        self.open_savings_account_response = (
            self.accounts_gateway_client.open_savings_account(
                user_id=self.create_user_response.user.id
            )
        )

    @task
    def get_documents(self) -> None:
        """
        Получает тариф и контракт, если счет открыт.
        """
        if not self.open_savings_account_response:
            return

        self.documents_gateway_client.get_tariff_document(
            account_id=self.open_savings_account_response.account.id
        )
        self.documents_gateway_client.get_contract_document(
            account_id=self.open_savings_account_response.account.id
        )


class GetDocumentsScenarioUser(LocustBaseUser):
    """
    Виртуальный пользователь, который выполняет сценарий
    GetDocumentsSequentialTaskSet.
    """
    tasks = [GetDocumentsSequentialTaskSet]
