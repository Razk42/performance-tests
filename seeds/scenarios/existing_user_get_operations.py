from seeds.scenario import SeedsScenario
from seeds.schema.plan import (
    SeedAccountsPlan,
    SeedOperationsPlan,
    SeedsPlan,
    SeedUsersPlan,
)


class ExistingUserGetOperationsSeedsScenario(SeedsScenario):
    """
    Сидинг для сценария получения информации об операциях.
    Создаёт 300 пользователей с кредитным счётом и операциями.
    """

    @property
    def plan(self) -> SeedsPlan:
        """
        :return: План с количеством пользователей и их данных.
        """
        return SeedsPlan(
            users=SeedUsersPlan(
                count=300,
                credit_card_accounts=SeedAccountsPlan(
                    count=1,
                    purchase_operations=SeedOperationsPlan(count=5),
                    top_up_operations=SeedOperationsPlan(count=1),
                    cash_withdrawal_operations=SeedOperationsPlan(count=1)
                )
            )
        )

    @property
    def scenario(self) -> str:
        """
        :return: Название сценария, используется в имени файла.
        """
        return "existing_user_get_operations"


if __name__ == "__main__":
    seeds_scenario = ExistingUserGetOperationsSeedsScenario()
    seeds_scenario.build()
