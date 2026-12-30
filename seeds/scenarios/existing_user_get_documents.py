from seeds.scenario import SeedsScenario
from seeds.schema.plan import SeedAccountsPlan, SeedsPlan, SeedUsersPlan


class ExistingUserGetDocumentsSeedsScenario(SeedsScenario):
    """
    Сидинг для сценария получения документов.
    Создаёт 100 пользователей со сберегательным и дебетовым счетами.
    """

    @property
    def plan(self) -> SeedsPlan:
        """
        :return: План с количеством пользователей и их данных.
        """
        return SeedsPlan(
            users=SeedUsersPlan(
                count=100,
                savings_accounts=SeedAccountsPlan(count=1),
                debit_card_accounts=SeedAccountsPlan(count=1)
            )
        )

    @property
    def scenario(self) -> str:
        """
        :return: Название сценария, используется в имени файла.
        """
        return "existing_user_get_documents"


if __name__ == "__main__":
    seeds_scenario = ExistingUserGetDocumentsSeedsScenario()
    seeds_scenario.build()
