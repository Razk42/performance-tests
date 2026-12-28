from seeds.scenario import SeedsScenario
from seeds.schema.plan import SeedAccountsPlan, SeedsPlan, SeedUsersPlan


class ExistingUserIssueVirtualCardSeedsScenario(SeedsScenario):
    """
    Сидинг для сценария выпуска виртуальной карты.
    Создаёт 300 пользователей, каждому открывает дебетовый счёт.
    """

    @property
    def plan(self) -> SeedsPlan:
        """
        :return: План с количеством пользователей и их данных.
        """
        return SeedsPlan(
            users=SeedUsersPlan(
                count=300,
                debit_card_accounts=SeedAccountsPlan(count=1)
            )
        )

    @property
    def scenario(self) -> str:
        """
        :return: Название сценария, используется в имени файла.
        """
        return "existing_user_issue_virtual_card"


if __name__ == "__main__":
    seeds_scenario = ExistingUserIssueVirtualCardSeedsScenario()
    seeds_scenario.build()
