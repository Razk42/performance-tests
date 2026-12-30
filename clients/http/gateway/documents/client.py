from httpx import Response
from locust.env import Environment

from clients.http.client import HTTPClient, HTTPClientExtensions
from clients.http.gateway.client import (
    build_gateway_http_client,
    build_gateway_locust_http_client
)
from clients.http.gateway.documents.schema import (
    GetContractDocumentResponseSchema,
    GetTariffDocumentResponseSchema
)
from tools.routes import APIRoutes


class DocumentsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/documents сервиса http-gateway.
    """

    def get_tariff_document_api(self, account_id: str) -> Response:
        """
        Получение тарифа по счету.

        :param account_id: Идентификатор счета.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            f"{APIRoutes.DOCUMENTS}/tariff-document/{account_id}",
            extensions=HTTPClientExtensions(
                route=f"{APIRoutes.DOCUMENTS}/tariff-document/{{account_id}}"
            )
        )

    def get_contract_document_api(self, account_id: str) -> Response:
        """
        Получение контракта по счету.

        :param account_id: Идентификатор счета.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(
            f"{APIRoutes.DOCUMENTS}/contract-document/{account_id}",
            extensions=HTTPClientExtensions(
                route=f"{APIRoutes.DOCUMENTS}/contract-document/{{account_id}}"
            )
        )

    def get_tariff_document(
            self,
            account_id: str
    ) -> GetTariffDocumentResponseSchema:
        """
        Получить документ тарифа по счету и вернуть модель ответа.

        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        response = self.get_tariff_document_api(account_id)
        return GetTariffDocumentResponseSchema.model_validate_json(
            response.text
        )

    def get_contract_document(
            self,
            account_id: str
    ) -> GetContractDocumentResponseSchema:
        """
        Получить документ контракта по счету и вернуть модель ответа.

        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        response = self.get_contract_document_api(account_id)
        return GetContractDocumentResponseSchema.model_validate_json(
            response.text
        )


def build_documents_gateway_http_client() -> DocumentsGatewayHTTPClient:
    """
    Функция создаёт экземпляр DocumentsGatewayHTTPClient
    с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию DocumentsGatewayHTTPClient.
    """
    return DocumentsGatewayHTTPClient(client=build_gateway_http_client())


def build_documents_gateway_locust_http_client(
        environment: Environment
) -> DocumentsGatewayHTTPClient:
    """
    Функция создаёт экземпляр DocumentsGatewayHTTPClient для Locust.
    Клиент автоматически собирает метрики и передаёт их в Locust.

    :param environment: Объект окружения Locust.
    :return: DocumentsGatewayHTTPClient с хуками для сбора метрик.
    """
    return DocumentsGatewayHTTPClient(
        client=build_gateway_locust_http_client(environment)
    )
