from locust import events, task
from locust.env import Environment

from clients.grpc.gateway.locust import GatewayGRPCTaskSet
from seeds.scenarios.existing_user_get_documents import (
    ExistingUserGetDocumentsSeedsScenario
)
from seeds.schema.result import SeedUserResult
from tools.locust.user import LocustBaseUser


@events.init.add_listener
def init(environment: Environment, **kwargs) -> None:
    """
    Выполняет сидинг один раз, до запуска нагрузки.

    :param environment: Окружение Locust, в нем хранится результат сидинга.
    """
    seeds_scenario = ExistingUserGetDocumentsSeedsScenario()
    # Создаем пользователей и счета
    seeds_scenario.build()

    # Загружаем результат сидинга из файла
    environment.seeds = seeds_scenario.load()


class GetDocumentsTaskSet(GatewayGRPCTaskSet):
    """
    gRPC-сценарий получения документов существующим пользователем.
    Задачи выполняются в случайном порядке с учетом веса.
    """
    # Пользователь из сидинга, общий для всех задач
    seed_user: SeedUserResult

    def on_start(self) -> None:
        """
        Создает API-клиенты и берет следующего пользователя из сидинга.
        """
        super().on_start()
        # У каждого свои документы, иначе все ответы придут из кеша Redis
        self.seed_user = self.user.environment.seeds.get_next_user()

    @task(1)
    def get_accounts(self) -> None:
        """
        Получает список счетов.
        """
        self.accounts_gateway_client.get_accounts(
            user_id=self.seed_user.user_id
        )

    @task(2)
    def get_tariff_document(self) -> None:
        """
        Получает тариф по сберегательному счету.
        """
        self.documents_gateway_client.get_tariff_document(
            account_id=self.seed_user.savings_accounts[0].account_id
        )

    @task(2)
    def get_contract_document(self) -> None:
        """
        Получает контракт по дебетовому счету.
        """
        self.documents_gateway_client.get_contract_document(
            account_id=self.seed_user.debit_card_accounts[0].account_id
        )


class GetDocumentsScenarioUser(LocustBaseUser):
    """
    Виртуальный пользователь, который выполняет сценарий
    GetDocumentsTaskSet.
    """
    tasks = [GetDocumentsTaskSet]
