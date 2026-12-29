from locust import events, task
from locust.env import Environment

from clients.grpc.gateway.locust import GatewayGRPCTaskSet
from seeds.scenarios.existing_user_issue_virtual_card import (
    ExistingUserIssueVirtualCardSeedsScenario
)
from seeds.schema.result import SeedUserResult
from tools.locust.user import LocustBaseUser


@events.init.add_listener
def init(environment: Environment, **kwargs) -> None:
    """
    Выполняет сидинг один раз, до запуска нагрузки.

    :param environment: Окружение Locust, в нем хранится результат сидинга.
    """
    seeds_scenario = ExistingUserIssueVirtualCardSeedsScenario()
    # Создаем пользователей с дебетовыми счетами
    seeds_scenario.build()

    # Загружаем результат сидинга из файла
    environment.seeds = seeds_scenario.load()


class IssueVirtualCardTaskSet(GatewayGRPCTaskSet):
    """
    gRPC-сценарий выпуска виртуальной карты существующим пользователем.
    Задачи выполняются в случайном порядке с учетом веса.
    """
    # Пользователь из сидинга, общий для всех задач
    seed_user: SeedUserResult

    def on_start(self) -> None:
        """
        Создает API-клиенты и выбирает случайного пользователя.
        """
        super().on_start()
        self.seed_user = self.user.environment.seeds.get_random_user()

    @task(4)
    def get_accounts(self) -> None:
        """
        Получает список счетов вместе с картами.
        Пользователь обновляет его, чтобы увидеть новую карту.
        """
        self.accounts_gateway_client.get_accounts(
            user_id=self.seed_user.user_id
        )

    @task(1)
    def issue_virtual_card(self) -> None:
        """
        Выпускает виртуальную карту, это редкое действие.
        """
        self.cards_gateway_client.issue_virtual_card(
            user_id=self.seed_user.user_id,
            account_id=self.seed_user.debit_card_accounts[0].account_id
        )


class IssueVirtualCardScenarioUser(LocustBaseUser):
    """
    Виртуальный пользователь, который выполняет сценарий
    IssueVirtualCardTaskSet.
    """
    tasks = [IssueVirtualCardTaskSet]
