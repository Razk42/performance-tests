from abc import ABC, abstractmethod

from seeds.builder import build_grpc_seeds_builder
from seeds.dumps import load_seeds_result, save_seeds_result
from seeds.schema.plan import SeedsPlan
from seeds.schema.result import SeedsResult
from tools.logger import get_logger

logger = get_logger("SEEDS_SCENARIO")


class SeedsScenario(ABC):
    """
    Базовый класс для сценариев сидинга.
    Содержит общую логику генерации, сохранения и загрузки данных.
    """

    def __init__(self) -> None:
        """
        Создаёт билдер, который генерирует данные через gRPC.
        """
        self.builder = build_grpc_seeds_builder()

    @property
    @abstractmethod
    def plan(self) -> SeedsPlan:
        """
        :return: План сидинга, задаётся в дочерних классах.
        """
        ...

    @property
    @abstractmethod
    def scenario(self) -> str:
        """
        :return: Название сценария, задаётся в дочерних классах.
        """
        ...

    def save(self, result: SeedsResult) -> None:
        """
        Сохраняет результат сидинга в файл.

        :param result: Результат со сгенерированными данными.
        """
        logger.info(f"[{self.scenario}] Saving seeding result to file.")
        save_seeds_result(result=result, scenario=self.scenario)
        logger.info(f"[{self.scenario}] Seeding result saved successfully.")

    def load(self) -> SeedsResult:
        """
        Загружает результат сидинга из файла.

        :return: Результат сидинга, загруженный из файла.
        """
        logger.info(f"[{self.scenario}] Loading seeding result from file.")
        result = load_seeds_result(scenario=self.scenario)
        logger.info(f"[{self.scenario}] Seeding result loaded successfully.")

        return result

    def build(self) -> None:
        """
        Генерирует данные по плану и сохраняет результат в файл.
        """
        # В лог попадает только то, что отличается от значений по умолчанию
        plan_json = self.plan.model_dump_json(indent=2, exclude_defaults=True)
        logger.info(
            f"[{self.scenario}] Starting seeding data generation "
            f"for plan: {plan_json}"
        )
        result = self.builder.build(self.plan)
        logger.info(f"[{self.scenario}] Seeding data generation completed.")

        self.save(result)
