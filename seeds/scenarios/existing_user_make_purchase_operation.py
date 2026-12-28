from seeds.scenario import SeedsScenario
from seeds.schema.plan import (
    SeedAccountsPlan,
    SeedCardsPlan,
    SeedsPlan,
    SeedUsersPlan,
)


class ExistingUserMakePurchaseOperationSeedsScenario(SeedsScenario):
    """
    Сидинг для сценария покупки существующим пользователем.
    Создаёт 300 пользователей с кредитным счётом и физической картой.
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
                    physical_cards=SeedCardsPlan(count=1)
                )
            )
        )

    @property
    def scenario(self) -> str:
        """
        :return: Название сценария, используется в имени файла.
        """
        return "existing_user_make_purchase_operation"


if __name__ == "__main__":
    seeds_scenario = ExistingUserMakePurchaseOperationSeedsScenario()
    seeds_scenario.build()
