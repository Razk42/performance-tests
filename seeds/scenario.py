from abc import ABC, abstractmethod

from seeds.builder import build_grpc_seeds_builder
from seeds.dumps import load_seeds_result, save_seeds_result
from seeds.schema.plan import SeedsPlan
from seeds.schema.result import SeedsResult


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
        save_seeds_result(result=result, scenario=self.scenario)

    def load(self) -> SeedsResult:
        """
        Загружает результат сидинга из файла.

        :return: Результат сидинга, загруженный из файла.
        """
        return load_seeds_result(scenario=self.scenario)

    def build(self) -> None:
        """
        Генерирует данные по плану и сохраняет результат в файл.
        """
        result = self.builder.build(self.plan)
        self.save(result)
