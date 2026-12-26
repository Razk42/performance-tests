import time

import httpx

BASE_URL = "http://localhost:8003/api/v1"

# Данные для создания пользователя
create_user_payload = {
    "email": f"user.{time.time()}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}

# Выполняем запрос на создание пользователя
create_user_response = httpx.post(
    f"{BASE_URL}/users",
    json=create_user_payload
)
create_user_response.raise_for_status()
create_user_response_data = create_user_response.json()

# Данные для открытия депозитного счета
open_deposit_account_payload = {
    "userId": create_user_response_data["user"]["id"]
}

# Выполняем запрос на открытие депозитного счета
open_deposit_account_response = httpx.post(
    f"{BASE_URL}/accounts/open-deposit-account",
    json=open_deposit_account_payload
)
open_deposit_account_response.raise_for_status()
open_deposit_account_response_data = open_deposit_account_response.json()

# Выводим данные о созданном счете и статус код
print("Open deposit account response:", open_deposit_account_response_data)
print("Status Code:", open_deposit_account_response.status_code)
