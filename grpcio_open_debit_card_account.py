import grpc

from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import (  # noqa: E501
    AccountsGatewayServiceStub,
)
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (  # noqa: E501
    OpenDebitCardAccountRequest,
    OpenDebitCardAccountResponse,
)
from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserRequest,
    CreateUserResponse,
)
from contracts.services.gateway.users.users_gateway_service_pb2_grpc import (
    UsersGatewayServiceStub,
)
from tools.fakers import fake

# Устанавливаем соединение с сервисом grpc-gateway
channel = grpc.insecure_channel("localhost:9003")

# Создаем gRPC-клиенты для работы с пользователями и счетами
users_gateway_service = UsersGatewayServiceStub(channel)
accounts_gateway_service = AccountsGatewayServiceStub(channel)

# Формируем запрос на создание пользователя со случайными данными
create_user_request = CreateUserRequest(
    email=fake.email(),
    last_name=fake.last_name(),
    first_name=fake.first_name(),
    middle_name=fake.middle_name(),
    phone_number=fake.phone_number()
)

# Создаем пользователя и выводим ответ
create_user_response: CreateUserResponse = (
    users_gateway_service.CreateUser(create_user_request)
)
print("Create user response:", create_user_response)

# Формируем запрос на открытие дебетового счета для созданного пользователя
open_debit_card_account_request = OpenDebitCardAccountRequest(
    user_id=create_user_response.user.id
)

# Открываем дебетовый счет и выводим ответ
open_debit_card_account_response: OpenDebitCardAccountResponse = (
    accounts_gateway_service.OpenDebitCardAccount(
        open_debit_card_account_request
    )
)
print("Open debit card account response:", open_debit_card_account_response)
