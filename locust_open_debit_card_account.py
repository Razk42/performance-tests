from locust import HttpUser, between, task

from tools.fakers import fake


class OpenDebitCardAccountScenarioUser(HttpUser):
    """
    Виртуальный пользователь, который открывает дебетовые счета.
    """
    # Пауза между запросами каждого виртуального пользователя (в секундах)
    wait_time = between(1, 3)

    # Идентификатор пользователя, созданного в on_start
    user_id: str

    def on_start(self) -> None:
        """
        Создает нового пользователя и сохраняет его идентификатор.
        Вызывается один раз при запуске каждого виртуального пользователя.
        """
        request = {
            "email": fake.email(),
            "lastName": fake.last_name(),
            "firstName": fake.first_name(),
            "middleName": fake.middle_name(),
            "phoneNumber": fake.phone_number()
        }
        response = self.client.post("/api/v1/users", json=request)

        # Сохраняем user_id, чтобы использовать его в задаче
        self.user_id = response.json()["user"]["id"]

    @task
    def open_debit_card_account(self) -> None:
        """
        Открывает дебетовый счет для созданного пользователя.
        """
        self.client.post(
            "/api/v1/accounts/open-debit-card-account",
            json={"userId": self.user_id}
        )
