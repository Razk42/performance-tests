import grpc

from contracts.services.gateway.accounts.accounts_gateway_service_pb2_grpc import (  # noqa: E501
    AccountsGatewayServiceStub,
)
from contracts.services.gateway.accounts.rpc_open_debit_card_account_pb2 import (  # noqa: E501
    OpenDebitCardAccountRequest,
    OpenDebitCardAccountResponse,
)
from contracts.services.gateway.operations.operations_gateway_service_pb2_grpc import (  # noqa: E501
    OperationsGatewayServiceStub,
)
from contracts.services.gateway.operations.rpc_get_operation_receipt_pb2 import (  # noqa: E501
    GetOperationReceiptRequest,
    GetOperationReceiptResponse,
)
from contracts.services.gateway.operations.rpc_make_top_up_operation_pb2 import (  # noqa: E501
    MakeTopUpOperationRequest,
    MakeTopUpOperationResponse,
)
from contracts.services.gateway.users.rpc_create_user_pb2 import (
    CreateUserRequest,
    CreateUserResponse,
)
from contracts.services.gateway.users.users_gateway_service_pb2_grpc import (
    UsersGatewayServiceStub,
)
from contracts.services.operations.operation_pb2 import OperationStatus
from tools.fakers import fake

# Устанавливаем соединение с сервисом grpc-gateway
channel = grpc.insecure_channel("localhost:9003")

# Создаем gRPC-клиенты для работы с пользователями, счетами и операциями
users_gateway_service = UsersGatewayServiceStub(channel)
accounts_gateway_service = AccountsGatewayServiceStub(channel)
operations_gateway_service = OperationsGatewayServiceStub(channel)

# Шаг 1. Создание пользователя
create_user_request = CreateUserRequest(
    email=fake.email(),
    last_name=fake.last_name(),
    first_name=fake.first_name(),
    middle_name=fake.middle_name(),
    phone_number=fake.phone_number()
)
create_user_response: CreateUserResponse = (
    users_gateway_service.CreateUser(create_user_request)
)
print("Create user response:", create_user_response)

# Шаг 2. Открытие дебетового счета
open_debit_card_account_request = OpenDebitCardAccountRequest(
    user_id=create_user_response.user.id
)
open_debit_card_account_response: OpenDebitCardAccountResponse = (
    accounts_gateway_service.OpenDebitCardAccount(
        open_debit_card_account_request
    )
)
print("Open debit card account response:", open_debit_card_account_response)

# Шаг 3. Пополнение счета с использованием первой карты
make_top_up_operation_request = MakeTopUpOperationRequest(
    status=OperationStatus.OPERATION_STATUS_COMPLETED,
    amount=fake.amount(),
    card_id=open_debit_card_account_response.account.cards[0].id,
    account_id=open_debit_card_account_response.account.id
)
make_top_up_operation_response: MakeTopUpOperationResponse = (
    operations_gateway_service.MakeTopUpOperation(
        make_top_up_operation_request
    )
)
print("Make top up operation response:", make_top_up_operation_response)

# Шаг 4. Получение чека по операции
get_operation_receipt_request = GetOperationReceiptRequest(
    operation_id=make_top_up_operation_response.operation.id
)
get_operation_receipt_response: GetOperationReceiptResponse = (
    operations_gateway_service.GetOperationReceipt(
        get_operation_receipt_request
    )
)
print("Get operation receipt response:", get_operation_receipt_response)
