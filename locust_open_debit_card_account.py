from locust import User, between, task

from clients.http.gateway.accounts.client import (
    AccountsGatewayHTTPClient,
    build_accounts_gateway_locust_http_client
)
from clients.http.gateway.users.client import (
    UsersGatewayHTTPClient,
    build_users_gateway_locust_http_client
)
from clients.http.gateway.users.schema import CreateUserResponseSchema


class OpenDebitCardAccountScenarioUser(User):
    """
    Виртуальный пользователь, который открывает дебетовые счета.
    """
    # Обязательный для Locust атрибут, сами клиенты его не используют
    host = "localhost"
    # Пауза между запросами каждого виртуального пользователя (в секундах)
    wait_time = between(1, 3)

    # API-клиенты, которые отправляют метрики в Locust
    users_gateway_client: UsersGatewayHTTPClient
    accounts_gateway_client: AccountsGatewayHTTPClient

    # Ответ на создание пользователя
    create_user_response: CreateUserResponseSchema

    def on_start(self) -> None:
        """
        Создает API-клиенты и нового пользователя.
        Вызывается один раз при запуске каждого виртуального пользователя.
        """
        self.users_gateway_client = build_users_gateway_locust_http_client(
            self.environment
        )
        self.accounts_gateway_client = (
            build_accounts_gateway_locust_http_client(self.environment)
        )

        self.create_user_response = self.users_gateway_client.create_user()

    @task
    def open_debit_card_account(self) -> None:
        """
        Открывает дебетовый счет для созданного пользователя.
        """
        self.accounts_gateway_client.open_debit_card_account(
            user_id=self.create_user_response.user.id
        )
