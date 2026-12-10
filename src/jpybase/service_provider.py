"""
Provedor de Serviços para o módulo Core (CoreServiceProvider).
"""

from jpybase.container import AppContainer, ServiceProvider
from jpybase.event_bus import EventDispatcher
from jpybase.transactions import TransactionBatchManager
from jpybase.modules.dsl.selector.provider import SelectorServiceProvider


class CoreServiceProvider(ServiceProvider):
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

        selector_provider = SelectorServiceProvider()
        selector_provider.register(container)

    def boot(self, container: AppContainer) -> None:
        """
        Método de inicialização chamado no boot dos providers.
        """
        pass
