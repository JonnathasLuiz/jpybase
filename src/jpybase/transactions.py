"""
Módulo do Gerenciador de Transações Atômicas (TransactionBatchManager).
"""

from typing import Any, Callable, List, Optional


class TransactionError(Exception):
    """Exceção genérica para erros durante transações."""
    pass


class TransactionBatchManager:
    """
    Gerenciador de transações em lote (TransactionBatchManager).

    Garante atomicidade na execução de alterações de estado no sistema,
    permitindo registrar ações de compensação/rollback caso ocorra alguma falha.
    Também suporta o uso como gerenciador de contexto (`with`).
    """

    def __init__(self) -> None:
        self._in_transaction: bool = False
        self._rollback_actions: List[Callable[[], None]] = []

    @property
    def is_in_transaction(self) -> bool:
        """Indica se há uma transação ativa."""
        return self._in_transaction

    def begin_transaction(self) -> None:
        """
        Inicia uma nova transação.

        :raises TransactionError: Se já houver uma transação ativa.
        """
        if self._in_transaction:
            raise TransactionError("Já existe uma transação em andamento.")

        self._in_transaction = True
        self._rollback_actions.clear()

    def add_rollback_action(self, action: Callable[[], None]) -> None:
        """
        Adiciona uma ação compensatória para ser executada em caso de rollback.

        :param action: Função sem argumentos que desfaz a alteração realizada.
        :raises TransactionError: Se nenhuma transação estiver ativa.
        """
        if not self._in_transaction:
            raise TransactionError("Nenhuma transação ativa para adicionar ação de rollback.")

        self._rollback_actions.append(action)

    def commit(self) -> None:
        """
        Finaliza e confirma a transação ativa com sucesso.

        :raises TransactionError: Se nenhuma transação estiver ativa.
        """
        if not self._in_transaction:
            raise TransactionError("Nenhuma transação ativa para commit.")

        self._in_transaction = False
        self._rollback_actions.clear()

    def rollback(self) -> None:
        """
        Desfaz todas as alterações executando as ações de rollback na ordem inversa (LIFO).

        :raises TransactionError: Se nenhuma transação estiver ativa.
        """
        if not self._in_transaction:
            raise TransactionError("Nenhuma transação ativa para rollback.")

        errors: List[Exception] = []
        # Executa rollback em ordem LIFO (Last In, First Out)
        for action in reversed(self._rollback_actions):
            try:
                action()
            except Exception as e:
                errors.append(e)

        self._in_transaction = False
        self._rollback_actions.clear()

        if errors:
            raise TransactionError(f"Ocorreram erros durante o rollback: {errors}")

    def __enter__(self) -> "TransactionBatchManager":
        """Suporte ao gerenciador de contexto `with`."""
        self.begin_transaction()
        return self

    def __exit__(self, exc_type: Optional[type], exc_val: Optional[BaseException], exc_tb: Optional[Any]) -> bool:
        """Finaliza a transação com commit ou rollback dependendo da ocorrência de exceções."""
        if exc_type is not None:
            self.rollback()
            # Retorna False para permitir que a exceção continue propagando
            return False

        self.commit()
        return True
