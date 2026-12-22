"""
Módulo do Container de Inversão de Controle (IoC) e Provedores de Serviço.
"""

from abc import ABC, abstractmethod
from typing import Any, Callable, Dict, List, TypeVar

from jpybase.protocols import ServiceProviderProtocol

T = TypeVar("T")
FactoryCallable = Callable[["AppContainer"], Any]


class ServiceNotFoundError(Exception):
    """Exceção lançada quando um serviço não é encontrado no container."""

    def __init__(self, key: str) -> None:
        super().__init__(f"Serviço '{key}' não foi registrado no AppContainer.")
        self.key = key


class ServiceProvider(ABC, ServiceProviderProtocol):
    """
    Classe abstrata base para os Service Providers do sistema.

    Cada módulo implementa um ServiceProvider para registrar e inicializar
    suas dependências no AppContainer.
    """

    @abstractmethod
    def register(self, container: "AppContainer") -> None:
        """
        Registra bindings, singletons ou factories no container.

        :param container: Instância do AppContainer.
        """
        pass

    @abstractmethod
    def boot(self, container: "AppContainer") -> None:
        """
        Inicializa recursos, listeners ou regras de negócio após a fase de registro.

        :param container: Instância do AppContainer.
        """
        pass


class AppContainer:
    """
    Container central de Inversão de Controle (IoC) / Registry / ServiceLocator.

    Gerencia o ciclo de vida e resolução de dependências da aplicação.
    """

    def __init__(self) -> None:
        self._singletons: Dict[str, Any] = {}
        self._factories: Dict[str, FactoryCallable] = {}
        self._providers: List[ServiceProviderProtocol] = []
        self._booted: bool = False

    def register_singleton(self, key: str, instance: Any) -> None:
        """
        Registra uma instância única (singleton) associada a uma chave.

        :param key: Chave identificadora do serviço.
        :param instance: Instância do objeto.
        """
        self._singletons[key] = instance

    def register_factory(self, key: str, factory: FactoryCallable) -> None:
        """
        Registra uma função factory que criará uma nova instância sempre que resolvida.

        :param key: Chave identificadora do serviço.
        :param factory: Função que recebe o AppContainer e retorna uma nova instância.
        """
        self._factories[key] = factory

    def resolve(self, key: str) -> Any:
        """
        Resolve e retorna a instância associada à chave especificada.

        :param key: Chave identificadora do serviço.
        :return: Instância tratada do serviço.
        :raises ServiceNotFoundError: Se a chave não estiver registrada.
        """
        if key in self._singletons:
            return self._singletons[key]

        if key in self._factories:
            return self._factories[key](self)

        raise ServiceNotFoundError(key)

    def is_registered(self, key: str) -> bool:
        """
        Verifica se um serviço está registrado como singleton ou factory.

        :param key: Chave identificadora do serviço.
        :return: True se estiver registrado, False caso contrário.
        """
        return key in self._singletons or key in self._factories

    def register_provider(self, provider: ServiceProviderProtocol) -> None:
        """
        Registra um ServiceProvider no container e executa seu método `register`.

        Se os providers já tiverem sido inicializados (`boot_providers`), o método `boot`
        do novo provider é chamado imediatamente após o registro.

        :param provider: Instância do ServiceProvider.
        """
        self._providers.append(provider)
        provider.register(self)

        if self._booted:
            provider.boot(self)

    def boot_providers(self) -> None:
        """
        Inicializa todos os ServiceProviders registrados chamando o método `boot`.
        """
        if self._booted:
            return

        for provider in self._providers:
            provider.boot(self)

        self._booted = True

    @property
    def is_booted(self) -> bool:
        """Indica se os provedores já foram inicializados."""
        return self._booted
