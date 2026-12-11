"""
Provedor de Serviços para o módulo Core (CoreServiceProvider).
"""

from jpybase.container import AppContainer
from jpybase.event_bus import EventDispatcher
from jpybase.transactions import TransactionBatchManager
from jpybase.protocols import ServiceProviderProtocol


class ServiceProvider(ServiceProviderProtocol):
    """
    Provedor do Módulo Core.
    Registra os serviços compartilhados no AppContainer (EventDispatcher e TransactionBatchManager).
    """

    def register(self, container: AppContainer) -> None:
        """
        Registra as instâncias singleton dos serviços fundamentais no container.
        """
        if not container.is_registered("EventDispatcher"):
            container.register_singleton("EventDispatcher", EventDispatcher())

        if not container.is_registered("TransactionBatchManager"):
            container.register_singleton("TransactionBatchManager", TransactionBatchManager())


    def boot(self, container: AppContainer) -> None:
        """
        Método de inicialização chamado no boot dos providers.
        """
        pass
