from grpc import Channel
from locust.env import Environment

from clients.grpc.client import GRPCClient
from clients.grpc.gateway.client import (
    build_gateway_grpc_client,
    build_gateway_locust_grpc_client,
)
from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import (  # noqa: E501
    AccountsGatewayServiceStub,
)
from contracts.services.gateway.accounts.rpc_get_accounts_pb2 import (
    GetAccountsRequest,
    GetAccountsResponse,
)
from contracts.services.gateway.accounts.rpc_open_credit_card_account_pb2 import (  # noqa: E501
    OpenCreditCardAccountRequest,
    OpenCreditCardAccountResponse,
)
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (  # noqa: E501
    OpenDebitCardAccountRequest,
    OpenDebitCardAccountResponse,
)
from contracts.services.gateway.accounts.rpc_open_deposit_account_pb2 import (
    OpenDepositAccountRequest,
    OpenDepositAccountResponse,
)
from contracts.services.gateway.accounts.rpc_open_savings_account_pb2 import (
    OpenSavingsAccountRequest,
    OpenSavingsAccountResponse,
)


class AccountsGatewayGRPCClient(GRPCClient):
    """
    gRPC-клиент для взаимодействия с AccountsGatewayService.
    Предоставляет методы для получения и открытия счетов.
    """

    def __init__(self, channel: Channel) -> None:
        """
        Инициализирует клиент с указанным gRPC-каналом.

        :param channel: gRPC-канал для подключения к AccountsGatewayService.
        """
        super().__init__(channel)

        self.stub = AccountsGatewayServiceStub(channel)

    def get_accounts_api(
            self,
            request: GetAccountsRequest
    ) -> GetAccountsResponse:
        """
        Низкоуровневый вызов метода GetAccounts через gRPC.

        :param request: gRPC-запрос с ID пользователя.
        :return: Ответ от сервиса с данными счетов пользователя.
        """
        return self.stub.GetAccounts(request)

    def open_deposit_account_api(
            self,
            request: OpenDepositAccountRequest
    ) -> OpenDepositAccountResponse:
        """
        Низкоуровневый вызов метода OpenDepositAccount через gRPC.

        :param request: gRPC-запрос с ID пользователя.
        :return: Ответ от сервиса с данными открытого депозитного счёта.
        """
        return self.stub.OpenDepositAccount(request)

    def open_savings_account_api(
            self,
            request: OpenSavingsAccountRequest
    ) -> OpenSavingsAccountResponse:
        """
        Низкоуровневый вызов метода OpenSavingsAccount через gRPC.

        :param request: gRPC-запрос с ID пользователя.
        :return: Ответ от сервиса с данными открытого сберегательного счёта.
        """
        return self.stub.OpenSavingsAccount(request)

    def open_debit_card_account_api(
            self,
            request: OpenDebitCardAccountRequest
    ) -> OpenDebitCardAccountResponse:
        """
        Низкоуровневый вызов метода OpenDebitCardAccount через gRPC.

        :param request: gRPC-запрос с ID пользователя.
        :return: Ответ от сервиса с данными открытого дебетового счёта.
        """
        return self.stub.OpenDebitCardAccount(request)

    def open_credit_card_account_api(
            self,
            request: OpenCreditCardAccountRequest
    ) -> OpenCreditCardAccountResponse:
        """
        Низкоуровневый вызов метода OpenCreditCardAccount через gRPC.

        :param request: gRPC-запрос с ID пользователя.
        :return: Ответ от сервиса с данными открытого кредитного счёта.
        """
        return self.stub.OpenCreditCardAccount(request)

    def get_accounts(self, user_id: str) -> GetAccountsResponse:
        """
        Получает список счетов пользователя.

        :param user_id: Идентификатор пользователя.
        :return: Ответ с данными счетов пользователя.
        """
        request = GetAccountsRequest(user_id=user_id)
        return self.get_accounts_api(request)

    def open_deposit_account(self, user_id: str) -> OpenDepositAccountResponse:
        """
        Открывает депозитный счёт.

        :param user_id: Идентификатор пользователя.
        :return: Ответ с данными открытого депозитного счёта.
        """
        request = OpenDepositAccountRequest(user_id=user_id)
        return self.open_deposit_account_api(request)

    def open_savings_account(self, user_id: str) -> OpenSavingsAccountResponse:
        """
        Открывает сберегательный счёт.

        :param user_id: Идентификатор пользователя.
        :return: Ответ с данными открытого сберегательного счёта.
        """
        request = OpenSavingsAccountRequest(user_id=user_id)
        return self.open_savings_account_api(request)

    def open_debit_card_account(
            self,
            user_id: str
    ) -> OpenDebitCardAccountResponse:
        """
        Открывает дебетовый счёт.

        :param user_id: Идентификатор пользователя.
        :return: Ответ с данными открытого дебетового счёта.
        """
        request = OpenDebitCardAccountRequest(user_id=user_id)
        return self.open_debit_card_account_api(request)

    def open_credit_card_account(
            self,
            user_id: str
    ) -> OpenCreditCardAccountResponse:
        """
        Открывает кредитный счёт.

        :param user_id: Идентификатор пользователя.
        :return: Ответ с данными открытого кредитного счёта.
        """
        request = OpenCreditCardAccountRequest(user_id=user_id)
        return self.open_credit_card_account_api(request)


def build_accounts_gateway_grpc_client() -> AccountsGatewayGRPCClient:
    """
    Функция создаёт экземпляр AccountsGatewayGRPCClient
    с уже настроенным gRPC-каналом.

    :return: Готовый к использованию AccountsGatewayGRPCClient.
    """
    return AccountsGatewayGRPCClient(
        channel=build_gateway_grpc_client()
    )


def build_accounts_gateway_locust_grpc_client(
        environment: Environment
) -> AccountsGatewayGRPCClient:
    """
    Функция создаёт экземпляр AccountsGatewayGRPCClient для Locust.
    Клиент автоматически собирает метрики и передаёт их в Locust.

    :param environment: Объект окружения Locust.
    :return: AccountsGatewayGRPCClient с интерцептором для сбора метрик.
    """
    return AccountsGatewayGRPCClient(
        channel=build_gateway_locust_grpc_client(environment)
    )
