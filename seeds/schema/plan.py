from pydantic import BaseModel, Field


class SeedCardsPlan(BaseModel):
    """
    План генерации карт на счёте.

    count: Количество карт (виртуальных или физических).
    """
    count: int = 0


class SeedOperationsPlan(BaseModel):
    """
    План генерации операций на счёте.

    count: Количество операций одного типа, например покупок.
    """
    count: int = 0


class SeedAccountsPlan(BaseModel):
    """
    План генерации счетов одного типа, например кредитных.

    count: Количество счетов данного типа.
    virtual_cards: План по созданию виртуальных карт.
    physical_cards: План по созданию физических карт.
    top_up_operations: План по созданию операций пополнения.
    purchase_operations: План по созданию операций покупки.
    transfer_operations: План по созданию операций перевода.
    cash_withdrawal_operations: План по созданию операций
        снятия наличных.
    """
    count: int = 0
    virtual_cards: SeedCardsPlan = Field(default_factory=SeedCardsPlan)
    physical_cards: SeedCardsPlan = Field(default_factory=SeedCardsPlan)
    top_up_operations: SeedOperationsPlan = Field(
        default_factory=SeedOperationsPlan
    )
    purchase_operations: SeedOperationsPlan = Field(
        default_factory=SeedOperationsPlan
    )
    transfer_operations: SeedOperationsPlan = Field(
        default_factory=SeedOperationsPlan
    )
    cash_withdrawal_operations: SeedOperationsPlan = Field(
        default_factory=SeedOperationsPlan
    )


class SeedUsersPlan(BaseModel):
    """
    План генерации пользователей и их счетов разных типов.

    count: Количество пользователей.
    deposit_accounts: План по депозитным счетам.
    savings_accounts: План по сберегательным счетам.
    debit_card_accounts: План по дебетовым счетам.
    credit_card_accounts: План по кредитным счетам.
    """
    count: int = 0
    deposit_accounts: SeedAccountsPlan = Field(
        default_factory=SeedAccountsPlan
    )
    savings_accounts: SeedAccountsPlan = Field(
        default_factory=SeedAccountsPlan
    )
    debit_card_accounts: SeedAccountsPlan = Field(
        default_factory=SeedAccountsPlan
    )
    credit_card_accounts: SeedAccountsPlan = Field(
        default_factory=SeedAccountsPlan
    )


class SeedsPlan(BaseModel):
    """
    Главная модель плана сидинга.

    users: План по созданию пользователей и связанных данных.
    """
    users: SeedUsersPlan = Field(default_factory=SeedUsersPlan)
