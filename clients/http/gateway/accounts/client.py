from typing import TypedDict

from httpx import QueryParams, Response

from clients.http.client import HTTPClient


class GetAccountsQueryDict(TypedDict):
    """
    Структура данных для получения списка счетов пользователя.
    """
    userId: str


class OpenDepositAccountRequestDict(TypedDict):
    """
    Структура данных для открытия депозитного счета.
    """
    userId: str


class OpenSavingsAccountRequestDict(TypedDict):
    """
    Структура данных для открытия сберегательного счета.
    """
    userId: str


class OpenDebitCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия дебетового счета.
    """
    userId: str


class OpenCreditCardAccountRequestDict(TypedDict):
    """
    Структура данных для открытия кредитного счета.
    """
    userId: str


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
