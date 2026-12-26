import time

import httpx

BASE_URL = "http://localhost:8003/api/v1"

# Шаг 1. Создание пользователя
create_user_payload = {
    "email": f"user.{time.time()}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}
create_user_response = httpx.post(
    f"{BASE_URL}/users",
    json=create_user_payload
)
create_user_response.raise_for_status()
create_user_response_data = create_user_response.json()

# Шаг 2. Открытие кредитного счета
open_credit_card_account_payload = {
    "userId": create_user_response_data["user"]["id"]
}
open_credit_card_account_response = httpx.post(
    f"{BASE_URL}/accounts/open-credit-card-account",
    json=open_credit_card_account_payload
)
open_credit_card_account_response.raise_for_status()
open_credit_card_account_response_data = (
    open_credit_card_account_response.json()
)
account = open_credit_card_account_response_data["account"]

# Шаг 3. Выполнение операции покупки
make_purchase_operation_payload = {
    "status": "IN_PROGRESS",
    "amount": 77.99,
    "category": "taxi",
    "cardId": account["cards"][0]["id"],
    "accountId": account["id"]
}
make_purchase_operation_response = httpx.post(
    f"{BASE_URL}/operations/make-purchase-operation",
    json=make_purchase_operation_payload
)
make_purchase_operation_response.raise_for_status()
make_purchase_operation_response_data = make_purchase_operation_response.json()
operation_id = make_purchase_operation_response_data["operation"]["id"]

# Шаг 4. Получение чека по операции
get_operation_receipt_response = httpx.get(
    f"{BASE_URL}/operations/operation-receipt/{operation_id}"
)
get_operation_receipt_response.raise_for_status()
get_operation_receipt_response_data = get_operation_receipt_response.json()

# Вывод данных чека и статус кода
print("Get operation receipt response:", get_operation_receipt_response_data)
print(
    "Get operation receipt status code:",
    get_operation_receipt_response.status_code
)
