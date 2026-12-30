from httpx import QueryParams, Response
from locust.env import Environment

from clients.http.client import HTTPClient, HTTPClientExtensions
from clients.http.gateway.client import (
    build_gateway_http_client,
    build_gateway_locust_http_client
)
from clients.http.gateway.operations.schema import (
    GetOperationReceiptResponseSchema,
    GetOperationResponseSchema,
    GetOperationsQuerySchema,
    GetOperationsResponseSchema,
    GetOperationsSummaryQuerySchema,
    GetOperationsSummaryResponseSchema,
    MakeBillPaymentOperationRequestSchema,
    MakeBillPaymentOperationResponseSchema,
    MakeCashWithdrawalOperationRequestSchema,
    MakeCashWithdrawalOperationResponseSchema,
    MakeCashbackOperationRequestSchema,
    MakeCashbackOperationResponseSchema,
    MakeFeeOperationRequestSchema,
    MakeFeeOperationResponseSchema,
    MakePurchaseOperationRequestSchema,
    MakePurchaseOperationResponseSchema,
    MakeTopUpOperationRequestSchema,
    MakeTopUpOperationResponseSchema,
    MakeTransferOperationRequestSchema,
    MakeTransferOperationResponseSchema
)
from tools.routes import APIRoutes


class OperationsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/operations сервиса http-gateway.
    """

    def get_operation_api(self, operation_id: str) -> Response:
        """
        Получение информации об операции.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            f"{APIRoutes.OPERATIONS}/{operation_id}",
            extensions=HTTPClientExtensions(
                route=f"{APIRoutes.OPERATIONS}/{{operation_id}}"
            )
        )

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Получение чека по операции.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            f"{APIRoutes.OPERATIONS}/operation-receipt/{operation_id}",
            extensions=HTTPClientExtensions(
                route=(
                    f"{APIRoutes.OPERATIONS}"
                    "/operation-receipt/{operation_id}"
                )
            )
        )

    def get_operations_api(self, query: GetOperationsQuerySchema) -> Response:
        """
        Получение списка операций для определенного счета.

        :param query: Pydantic-модель с идентификатором счета (account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            APIRoutes.OPERATIONS,
            params=QueryParams(**query.model_dump(by_alias=True)),
            extensions=HTTPClientExtensions(route=APIRoutes.OPERATIONS)
        )

    def get_operations_summary_api(
            self,
            query: GetOperationsSummaryQuerySchema
    ) -> Response:
        """
        Получение статистики по операциям для определенного счета.

        :param query: Pydantic-модель с идентификатором счета (account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            f"{APIRoutes.OPERATIONS}/operations-summary",
            params=QueryParams(**query.model_dump(by_alias=True)),
            extensions=HTTPClientExtensions(
                route=f"{APIRoutes.OPERATIONS}/operations-summary"
            )
        )

    def make_fee_operation_api(
            self,
            request: MakeFeeOperationRequestSchema
    ) -> Response:
        """
        Создание операции комиссии.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-fee-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_top_up_operation_api(
            self,
            request: MakeTopUpOperationRequestSchema
    ) -> Response:
        """
        Создание операции пополнения.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-top-up-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_cashback_operation_api(
            self,
            request: MakeCashbackOperationRequestSchema
    ) -> Response:
        """
        Создание операции кэшбэка.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-cashback-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_transfer_operation_api(
            self,
            request: MakeTransferOperationRequestSchema
    ) -> Response:
        """
        Создание операции перевода.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-transfer-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_purchase_operation_api(
            self,
            request: MakePurchaseOperationRequestSchema
    ) -> Response:
        """
        Создание операции покупки.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id, category).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-purchase-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_bill_payment_operation_api(
            self,
            request: MakeBillPaymentOperationRequestSchema
    ) -> Response:
        """
        Создание операции оплаты по счету.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-bill-payment-operation",
            json=request.model_dump(by_alias=True)
        )

    def make_cash_withdrawal_operation_api(
            self,
            request: MakeCashWithdrawalOperationRequestSchema
    ) -> Response:
        """
        Создание операции снятия наличных денег.

        :param request: Pydantic-модель с данными операции (status, amount,
            card_id, account_id).
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.OPERATIONS}/make-cash-withdrawal-operation",
            json=request.model_dump(by_alias=True)
        )

    def get_operation(self, operation_id: str) -> GetOperationResponseSchema:
        """
        Получить информацию об операции и вернуть модель ответа.

        :param operation_id: Идентификатор операции.
        :return: Pydantic-модель с данными ответа.
        """
        response = self.get_operation_api(operation_id)
        return GetOperationResponseSchema.model_validate_json(response.text)

    def get_operation_receipt(
            self,
            operation_id: str
    ) -> GetOperationReceiptResponseSchema:
        """
        Получить чек по операции и вернуть модель ответа.

        :param operation_id: Идентификатор операции.
        :return: Pydantic-модель с данными ответа.
        """
        response = self.get_operation_receipt_api(operation_id)
        return GetOperationReceiptResponseSchema.model_validate_json(
            response.text
        )

    def get_operations(self, account_id: str) -> GetOperationsResponseSchema:
        """
        Получить список операций по счету и вернуть модель ответа.

        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        query = GetOperationsQuerySchema(account_id=account_id)
        response = self.get_operations_api(query)
        return GetOperationsResponseSchema.model_validate_json(response.text)

    def get_operations_summary(
            self,
            account_id: str
    ) -> GetOperationsSummaryResponseSchema:
        """
        Получить статистику по операциям и вернуть модель ответа.

        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        query = GetOperationsSummaryQuerySchema(account_id=account_id)
        response = self.get_operations_summary_api(query)
        return GetOperationsSummaryResponseSchema.model_validate_json(
            response.text
        )

    def make_fee_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeFeeOperationResponseSchema:
        """
        Создать операцию комиссии и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeFeeOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_fee_operation_api(request)
        return MakeFeeOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_top_up_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeTopUpOperationResponseSchema:
        """
        Создать операцию пополнения и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeTopUpOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_top_up_operation_api(request)
        return MakeTopUpOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_cashback_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeCashbackOperationResponseSchema:
        """
        Создать операцию кэшбэка и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeCashbackOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_cashback_operation_api(request)
        return MakeCashbackOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_transfer_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeTransferOperationResponseSchema:
        """
        Создать операцию перевода и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeTransferOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_transfer_operation_api(request)
        return MakeTransferOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_purchase_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakePurchaseOperationResponseSchema:
        """
        Создать операцию покупки и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakePurchaseOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_purchase_operation_api(request)
        return MakePurchaseOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_bill_payment_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeBillPaymentOperationResponseSchema:
        """
        Создать операцию оплаты по счету и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeBillPaymentOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_bill_payment_operation_api(request)
        return MakeBillPaymentOperationResponseSchema.model_validate_json(
            response.text
        )

    def make_cash_withdrawal_operation(
            self,
            card_id: str,
            account_id: str
    ) -> MakeCashWithdrawalOperationResponseSchema:
        """
        Создать операцию снятия наличных денег и вернуть модель ответа.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = MakeCashWithdrawalOperationRequestSchema(
            card_id=card_id,
            account_id=account_id
        )
        response = self.make_cash_withdrawal_operation_api(request)
        return MakeCashWithdrawalOperationResponseSchema.model_validate_json(
            response.text
        )


def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создаёт экземпляр OperationsGatewayHTTPClient
    с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию OperationsGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())


def build_operations_gateway_locust_http_client(
        environment: Environment
) -> OperationsGatewayHTTPClient:
    """
    Функция создаёт экземпляр OperationsGatewayHTTPClient для Locust.
    Клиент автоматически собирает метрики и передаёт их в Locust.

    :param environment: Объект окружения Locust.
    :return: OperationsGatewayHTTPClient с хуками для сбора метрик.
    """
    return OperationsGatewayHTTPClient(
        client=build_gateway_locust_http_client(environment)
    )
