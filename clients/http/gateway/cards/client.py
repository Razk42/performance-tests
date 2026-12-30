from httpx import Response
from locust.env import Environment

from clients.http.client import HTTPClient
from clients.http.gateway.cards.schema import (
    IssuePhysicalCardRequestSchema,
    IssuePhysicalCardResponseSchema,
    IssueVirtualCardRequestSchema,
    IssueVirtualCardResponseSchema
)
from clients.http.gateway.client import (
    build_gateway_http_client,
    build_gateway_locust_http_client
)
from tools.routes import APIRoutes


class CardsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/cards сервиса http-gateway.
    """

    def issue_virtual_card_api(
            self,
            request: IssueVirtualCardRequestSchema
    ) -> Response:
        """
        Выпуск виртуальной карты.

        :param request: Pydantic-модель с идентификаторами
            пользователя (user_id) и счета (account_id),
            для которых выпускается карта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.CARDS}/issue-virtual-card",
            json=request.model_dump(by_alias=True)
        )

    def issue_physical_card_api(
            self,
            request: IssuePhysicalCardRequestSchema
    ) -> Response:
        """
        Выпуск физической карты.

        :param request: Pydantic-модель с идентификаторами
            пользователя (user_id) и счета (account_id),
            для которых выпускается карта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post(
            f"{APIRoutes.CARDS}/issue-physical-card",
            json=request.model_dump(by_alias=True)
        )

    def issue_virtual_card(
            self,
            user_id: str,
            account_id: str
    ) -> IssueVirtualCardResponseSchema:
        """
        Выпустить виртуальную карту и вернуть модель ответа.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = IssueVirtualCardRequestSchema(
            user_id=user_id,
            account_id=account_id
        )
        response = self.issue_virtual_card_api(request)
        return IssueVirtualCardResponseSchema.model_validate_json(
            response.text
        )

    def issue_physical_card(
            self,
            user_id: str,
            account_id: str
    ) -> IssuePhysicalCardResponseSchema:
        """
        Выпустить физическую карту и вернуть модель ответа.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счета.
        :return: Pydantic-модель с данными ответа.
        """
        request = IssuePhysicalCardRequestSchema(
            user_id=user_id,
            account_id=account_id
        )
        response = self.issue_physical_card_api(request)
        return IssuePhysicalCardResponseSchema.model_validate_json(
            response.text
        )


def build_cards_gateway_http_client() -> CardsGatewayHTTPClient:
    """
    Функция создаёт экземпляр CardsGatewayHTTPClient
    с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию CardsGatewayHTTPClient.
    """
    return CardsGatewayHTTPClient(client=build_gateway_http_client())


def build_cards_gateway_locust_http_client(
        environment: Environment
) -> CardsGatewayHTTPClient:
    """
    Функция создаёт экземпляр CardsGatewayHTTPClient для Locust.
    Клиент автоматически собирает метрики и передаёт их в Locust.

    :param environment: Объект окружения Locust.
    :return: CardsGatewayHTTPClient с хуками для сбора метрик.
    """
    return CardsGatewayHTTPClient(
        client=build_gateway_locust_http_client(environment)
    )
