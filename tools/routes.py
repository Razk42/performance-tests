from enum import StrEnum


class APIRoutes(StrEnum):
    """
    Маршруты HTTP API сервиса http-gateway.
    """
    USERS = "/api/v1/users"
    CARDS = "/api/v1/cards"
    ACCOUNTS = "/api/v1/accounts"
    DOCUMENTS = "/api/v1/documents"
    OPERATIONS = "/api/v1/operations"
