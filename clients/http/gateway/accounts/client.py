from typing import TypedDict

from httpx import QueryParams, Response

from clients.http.client import HTTPClient
from clients.http.gateway.cards.client import CardDict
from clients.http.gateway.client import build_gateway_http_client


class AccountDict(TypedDict):
    """
    Описание структуры счета.
    """
    id: str
    type: str
    cards: list[CardDict]
    status: str
    balance: float


class GetAccountsQueryDict(TypedDict):
    """
    Структура данных для получения списка счетов пользователя.
    """
    userId: str


class GetAccountsResponseDict(TypedDict):
    """
    Описание структуры ответа получения списка счетов.
    """
    accounts: list[AccountDict]


class OpenDepositAccountRequestDict(TypedDict):
    """
    Структура данных для открытия депозитного счета.
    """
    userId: str


class OpenDepositAccountResponseDict(TypedDict):
    """
    Описание структуры ответа открытия депозитного счета.
    """
    account: AccountDict


class OpenSavingsAccountRequestDict(TypedDict):
    """
    Структура данных для открытия сберегательного счета.
    """
    userId: str


class OpenSavingsAccountResponseDict(TypedDict):
    """
    Описание структуры ответа открытия сберегательного счета.
    """
    account: AccountDict


class OpenDebitCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия дебетового счета.
    """
    userId: str


class OpenDebitCardAccountResponseDict(TypedDict):
    """
    Описание структуры ответа открытия дебетового счета.
    """
    account: AccountDict


class OpenCreditCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия кредитного счета.
    """
    userId: str


class OpenCreditCardAccountResponseDict(TypedDict):
    """
    Описание структуры ответа открытия кредитного счета.
    """
    account: AccountDict


class AccountsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/accounts сервиса http-gateway.
    """

    def get_accounts_api(self, query: GetAccountsQueryDict) -> Response:
        """
        Получение списка счетов пользователя.

        :param query: Словарь с идентификатором пользователя (userId).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get("/api/v1/accounts", params=QueryParams(**query))

    def open_deposit_account_api(
            self,
            request: OpenDepositAccountRequestDict
    ) -> Response:
        """
        Открытие депозитного счета.

        :param request: Словарь с идентификатором пользователя (userId).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/accounts/open-deposit-account", json=request)

    def open_savings_account_api(
            self,
            request: OpenSavingsAccountRequestDict
    ) -> Response:
        """
        Открытие сберегательного счета.

        :param request: Словарь с идентификатором пользователя (userId).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/accounts/open-savings-account", json=request)

    def open_debit_card_account_api(
            self,
            request: OpenDebitCardAccountRequestDict
    ) -> Response:
        """
        Открытие дебетового счета.

        :param request: Словарь с идентификатором пользователя (userId).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            "/api/v1/accounts/open-debit-card-account",
            json=request
        )

    def open_credit_card_account_api(
            self,
            request: OpenCreditCardAccountRequestDict
    ) -> Response:
        """
        Открытие кредитного счета.

        :param request: Словарь с идентификатором пользователя (userId).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            "/api/v1/accounts/open-credit-card-account",
            json=request
        )

    def get_accounts(self, user_id: str) -> GetAccountsResponseDict:
        """
        Получить список счетов пользователя и вернуть JSON-ответ.

        :param user_id: Идентификатор пользователя.
        :return: Словарь с JSON-ответом сервера.
        """
        query = GetAccountsQueryDict(userId=user_id)
        response = self.get_accounts_api(query)
        return response.json()

    def open_deposit_account(
            self,
            user_id: str
    ) -> OpenDepositAccountResponseDict:
        """
        Открыть депозитный счет и вернуть JSON-ответ.

        :param user_id: Идентификатор пользователя.
        :return: Словарь с JSON-ответом сервера.
        """
        request = OpenDepositAccountRequestDict(userId=user_id)
        response = self.open_deposit_account_api(request)
        return response.json()

    def open_savings_account(
            self,
            user_id: str
    ) -> OpenSavingsAccountResponseDict:
        """
        Открыть сберегательный счет и вернуть JSON-ответ.

        :param user_id: Идентификатор пользователя.
        :return: Словарь с JSON-ответом сервера.
        """
        request = OpenSavingsAccountRequestDict(userId=user_id)
        response = self.open_savings_account_api(request)
        return response.json()

    def open_debit_card_account(
            self,
            user_id: str
    ) -> OpenDebitCardAccountResponseDict:
        """
        Открыть дебетовый счет и вернуть JSON-ответ.

        :param user_id: Идентификатор пользователя.
        :return: Словарь с JSON-ответом сервера.
        """
        request = OpenDebitCardAccountRequestDict(userId=user_id)
        response = self.open_debit_card_account_api(request)
        return response.json()

    def open_credit_card_account(
            self,
            user_id: str
    ) -> OpenCreditCardAccountResponseDict:
        """
        Открыть кредитный счет и вернуть JSON-ответ.

        :param user_id: Идентификатор пользователя.
        :return: Словарь с JSON-ответом сервера.
        """
        request = OpenCreditCardAccountRequestDict(userId=user_id)
        response = self.open_credit_card_account_api(request)
        return response.json()


def build_accounts_gateway_http_client() -> AccountsGatewayHTTPClient:
    """
    Функция создаёт экземпляр AccountsGatewayHTTPClient
    с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию AccountsGatewayHTTPClient.
    """
    return AccountsGatewayHTTPClient(client=build_gateway_http_client())
