from clients.grpc.gateway.accounts.client import (
    AccountsGatewayGRPCClient,
    build_accounts_gateway_grpc_client,
)
from clients.grpc.gateway.cards.client import (
    CardsGatewayGRPCClient,
    build_cards_gateway_grpc_client,
)
from clients.grpc.gateway.operations.client import (
    OperationsGatewayGRPCClient,
    build_operations_gateway_grpc_client,
)
from clients.grpc.gateway.users.client import (
    UsersGatewayGRPCClient,
    build_users_gateway_grpc_client,
)
from clients.http.gateway.accounts.client import (
    AccountsGatewayHTTPClient,
    build_accounts_gateway_http_client,
)
from clients.http.gateway.cards.client import (
    CardsGatewayHTTPClient,
    build_cards_gateway_http_client,
)
from clients.http.gateway.operations.client import (
    OperationsGatewayHTTPClient,
    build_operations_gateway_http_client,
)
from clients.http.gateway.users.client import (
    UsersGatewayHTTPClient,
    build_users_gateway_http_client,
)
from seeds.schema.plan import SeedAccountsPlan, SeedsPlan, SeedUsersPlan
from seeds.schema.result import (
    SeedAccountResult,
    SeedCardResult,
    SeedOperationResult,
    SeedsResult,
    SeedUserResult,
)


class SeedsBuilder:
    """
    Генерирует тестовые данные по плану сидинга.
    Одинаково работает с HTTP и gRPC клиентами.
    """

    def __init__(
            self,
            users_gateway_client: (
                UsersGatewayGRPCClient | UsersGatewayHTTPClient
            ),
            cards_gateway_client: (
                CardsGatewayGRPCClient | CardsGatewayHTTPClient
            ),
            accounts_gateway_client: (
                AccountsGatewayGRPCClient | AccountsGatewayHTTPClient
            ),
            operations_gateway_client: (
                OperationsGatewayGRPCClient | OperationsGatewayHTTPClient
            )
    ) -> None:
        """
        :param users_gateway_client: Клиент для работы с пользователями.
        :param cards_gateway_client: Клиент для выпуска карт.
        :param accounts_gateway_client: Клиент для открытия счетов.
        :param operations_gateway_client: Клиент для операций.
        """
        self.users_gateway_client = users_gateway_client
        self.cards_gateway_client = cards_gateway_client
        self.accounts_gateway_client = accounts_gateway_client
        self.operations_gateway_client = operations_gateway_client

    def build_virtual_card_result(
            self,
            user_id: str,
            account_id: str
    ) -> SeedCardResult:
        """
        Выпускает виртуальную карту для пользователя и счёта.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором карты.
        """
        response = self.cards_gateway_client.issue_virtual_card(
            user_id=user_id,
            account_id=account_id
        )
        return SeedCardResult(card_id=response.card.id)

    def build_physical_card_result(
            self,
            user_id: str,
            account_id: str
    ) -> SeedCardResult:
        """
        Выпускает физическую карту для пользователя и счёта.

        :param user_id: Идентификатор пользователя.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором карты.
        """
        response = self.cards_gateway_client.issue_physical_card(
            user_id=user_id,
            account_id=account_id
        )
        return SeedCardResult(card_id=response.card.id)

    def build_top_up_operation_result(
            self,
            card_id: str,
            account_id: str
    ) -> SeedOperationResult:
        """
        Выполняет операцию пополнения.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором операции.
        """
        response = self.operations_gateway_client.make_top_up_operation(
            card_id=card_id,
            account_id=account_id
        )
        return SeedOperationResult(operation_id=response.operation.id)

    def build_purchase_operation_result(
            self,
            card_id: str,
            account_id: str
    ) -> SeedOperationResult:
        """
        Выполняет операцию покупки.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором операции.
        """
        response = self.operations_gateway_client.make_purchase_operation(
            card_id=card_id,
            account_id=account_id
        )
        return SeedOperationResult(operation_id=response.operation.id)

    def build_transfer_operation_result(
            self,
            card_id: str,
            account_id: str
    ) -> SeedOperationResult:
        """
        Выполняет операцию перевода.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором операции.
        """
        response = self.operations_gateway_client.make_transfer_operation(
            card_id=card_id,
            account_id=account_id
        )
        return SeedOperationResult(operation_id=response.operation.id)

    def build_cash_withdrawal_operation_result(
            self,
            card_id: str,
            account_id: str
    ) -> SeedOperationResult:
        """
        Выполняет операцию снятия наличных.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Результат с идентификатором операции.
        """
        client = self.operations_gateway_client
        response = client.make_cash_withdrawal_operation(
            card_id=card_id,
            account_id=account_id
        )
        return SeedOperationResult(operation_id=response.operation.id)

    def build_savings_account_result(self, user_id: str) -> SeedAccountResult:
        """
        Открывает сберегательный счёт для пользователя.

        :param user_id: Идентификатор пользователя.
        :return: Результат с идентификатором счёта.
        """
        response = self.accounts_gateway_client.open_savings_account(
            user_id=user_id
        )
        return SeedAccountResult(account_id=response.account.id)

    def build_deposit_account_result(self, user_id: str) -> SeedAccountResult:
        """
        Открывает депозитный счёт для пользователя.

        :param user_id: Идентификатор пользователя.
        :return: Результат с идентификатором счёта.
        """
        response = self.accounts_gateway_client.open_deposit_account(
            user_id=user_id
        )
        return SeedAccountResult(account_id=response.account.id)

    def build_debit_card_account_result(
            self,
            plan: SeedAccountsPlan,
            user_id: str
    ) -> SeedAccountResult:
        """
        Открывает дебетовый счёт, выпускает карты
        и выполняет операции согласно плану.

        :param plan: План с количеством карт и операций.
        :param user_id: Идентификатор пользователя.
        :return: Результат с идентификаторами счёта, карт и операций.
        """
        response = self.accounts_gateway_client.open_debit_card_account(
            user_id=user_id
        )
        card_id = response.account.cards[0].id
        account_id = response.account.id

        return SeedAccountResult(
            account_id=account_id,
            virtual_cards=[
                self.build_virtual_card_result(
                    user_id=user_id,
                    account_id=account_id
                )
                for _ in range(plan.virtual_cards.count)
            ],
            physical_cards=[
                self.build_physical_card_result(
                    user_id=user_id,
                    account_id=account_id
                )
                for _ in range(plan.physical_cards.count)
            ],
            top_up_operations=[
                self.build_top_up_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.top_up_operations.count)
            ],
            purchase_operations=[
                self.build_purchase_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.purchase_operations.count)
            ],
            transfer_operations=[
                self.build_transfer_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.transfer_operations.count)
            ],
            cash_withdrawal_operations=[
                self.build_cash_withdrawal_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.cash_withdrawal_operations.count)
            ]
        )

    def build_credit_card_account_result(
            self,
            plan: SeedAccountsPlan,
            user_id: str
    ) -> SeedAccountResult:
        """
        Открывает кредитный счёт, выпускает карты
        и выполняет операции согласно плану.

        :param plan: План с количеством карт и операций.
        :param user_id: Идентификатор пользователя.
        :return: Результат с идентификаторами счёта, карт и операций.
        """
        response = self.accounts_gateway_client.open_credit_card_account(
            user_id=user_id
        )
        card_id = response.account.cards[0].id
        account_id = response.account.id

        return SeedAccountResult(
            account_id=account_id,
            virtual_cards=[
                self.build_virtual_card_result(
                    user_id=user_id,
                    account_id=account_id
                )
                for _ in range(plan.virtual_cards.count)
            ],
            physical_cards=[
                self.build_physical_card_result(
                    user_id=user_id,
                    account_id=account_id
                )
                for _ in range(plan.physical_cards.count)
            ],
            top_up_operations=[
                self.build_top_up_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.top_up_operations.count)
            ],
            purchase_operations=[
                self.build_purchase_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.purchase_operations.count)
            ],
            transfer_operations=[
                self.build_transfer_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.transfer_operations.count)
            ],
            cash_withdrawal_operations=[
                self.build_cash_withdrawal_operation_result(
                    card_id=card_id,
                    account_id=account_id
                )
                for _ in range(plan.cash_withdrawal_operations.count)
            ]
        )

    def build_user(self, plan: SeedUsersPlan) -> SeedUserResult:
        """
        Создаёт пользователя и открывает ему счета согласно плану.

        :param plan: План генерации пользователя.
        :return: Результат с идентификаторами пользователя
            и всех его данных.
        """
        response = self.users_gateway_client.create_user()
        user_id = response.user.id

        return SeedUserResult(
            user_id=user_id,
            savings_accounts=[
                self.build_savings_account_result(user_id=user_id)
                for _ in range(plan.savings_accounts.count)
            ],
            deposit_accounts=[
                self.build_deposit_account_result(user_id=user_id)
                for _ in range(plan.deposit_accounts.count)
            ],
            debit_card_accounts=[
                self.build_debit_card_account_result(
                    plan=plan.debit_card_accounts,
                    user_id=user_id
                )
                for _ in range(plan.debit_card_accounts.count)
            ],
            credit_card_accounts=[
                self.build_credit_card_account_result(
                    plan=plan.credit_card_accounts,
                    user_id=user_id
                )
                for _ in range(plan.credit_card_accounts.count)
            ]
        )

    def build(self, plan: SeedsPlan) -> SeedsResult:
        """
        Генерирует все данные по плану.

        :param plan: Полный план генерации данных.
        :return: Результат со всеми созданными пользователями.
        """
        return SeedsResult(
            users=[
                self.build_user(plan=plan.users)
                for _ in range(plan.users.count)
            ]
        )


def build_grpc_seeds_builder() -> SeedsBuilder:
    """
    Создаёт SeedsBuilder с gRPC-клиентами.

    :return: Готовый к использованию SeedsBuilder.
    """
    return SeedsBuilder(
        users_gateway_client=build_users_gateway_grpc_client(),
        cards_gateway_client=build_cards_gateway_grpc_client(),
        accounts_gateway_client=build_accounts_gateway_grpc_client(),
        operations_gateway_client=build_operations_gateway_grpc_client()
    )


def build_http_seeds_builder() -> SeedsBuilder:
    """
    Создаёт SeedsBuilder с HTTP-клиентами.

    :return: Готовый к использованию SeedsBuilder.
    """
    return SeedsBuilder(
        users_gateway_client=build_users_gateway_http_client(),
        cards_gateway_client=build_cards_gateway_http_client(),
        accounts_gateway_client=build_accounts_gateway_http_client(),
        operations_gateway_client=build_operations_gateway_http_client()
    )
