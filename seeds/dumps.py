import os

from seeds.schema.result import SeedsResult


def save_seeds_result(result: SeedsResult, scenario: str) -> None:
    """
    Сохраняет результат сидинга в файл ./dumps/{scenario}_seeds.json.

    :param result: Результат сидинга, сгенерированный билдером.
    :param scenario: Название сценария нагрузки.
    """
    # Создаём папку dumps, если её ещё нет
    if not os.path.exists("dumps"):
        os.mkdir("dumps")

    with open(
            f"./dumps/{scenario}_seeds.json", "w+", encoding="utf-8"
    ) as file:
        file.write(result.model_dump_json())


def load_seeds_result(scenario: str) -> SeedsResult:
    """
    Загружает результат сидинга из файла.

    :param scenario: Название сценария нагрузки.
    :return: Результат сидинга, восстановленный из файла.
    """
    with open(
            f"./dumps/{scenario}_seeds.json", "r", encoding="utf-8"
    ) as file:
        return SeedsResult.model_validate_json(file.read())
