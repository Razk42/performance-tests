import random

from pydantic import BaseModel, Field


class SeedCardResult(BaseModel):
    """
    Результат генерации карты.
    """
    card_id: str


class SeedOperationResult(BaseModel):
    """
    Результат генерации операции.
    """
    operation_id: str


class SeedAccountResult(BaseModel):
    """
    Результат генерации счёта с картами и операциями.

    account_id: Идентификатор счёта.
    virtual_cards: Список виртуальных карт.
    physical_cards: Список физических карт.
    top_up_operations: Список операций пополнения.
    purchase_operations: Список операций покупки.
    transfer_operations: Список операций перевода.
    cash_withdrawal_operations: Список операций снятия наличных.
    """
    account_id: str
    virtual_cards: list[SeedCardResult] = Field(default_factory=list)
    physical_cards: list[SeedCardResult] = Field(default_factory=list)
    top_up_operations: list[SeedOperationResult] = Field(
        default_factory=list
    )
    purchase_operations: list[SeedOperationResult] = Field(
        default_factory=list
    )
    transfer_operations: list[SeedOperationResult] = Field(
        default_factory=list
    )
    cash_withdrawal_operations: list[SeedOperationResult] = Field(
        default_factory=list
    )


class SeedUserResult(BaseModel):
    """
    Результат генерации пользователя с его счетами.

    user_id: Идентификатор пользователя.
    deposit_accounts: Список депозитных счетов.
    savings_accounts: Список сберегательных счетов.
    debit_card_accounts: Список дебетовых счетов.
    credit_card_accounts: Список кредитных счетов.
    """
    user_id: str
    deposit_accounts: list[SeedAccountResult] = Field(default_factory=list)
    savings_accounts: list[SeedAccountResult] = Field(default_factory=list)
    debit_card_accounts: list[SeedAccountResult] = Field(
        default_factory=list
    )
    credit_card_accounts: list[SeedAccountResult] = Field(
        default_factory=list
    )


class SeedsResult(BaseModel):
    """
    Главная модель результата сидинга со всеми пользователями.
    """
    users: list[SeedUserResult] = Field(default_factory=list)

    def get_next_user(self) -> SeedUserResult:
        """
        Возвращает и удаляет первого пользователя из списка.

        Подходит, когда каждому виртуальному пользователю
        нужен отдельный тестовый пользователь.

        :return: Следующий пользователь из списка.
        """
        return self.users.pop(0)

    def get_random_user(self) -> SeedUserResult:
        """
        Возвращает случайного пользователя без удаления из списка.

        :return: Случайный пользователь.
        """
        return random.choice(self.users)
