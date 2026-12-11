
from typing import List, Protocol

class ServiceProviderProtocol(Protocol):
    def register(self, container) -> None:
        ...

    def boot(self, container) -> None:
        ...

class SelectableNode(Protocol):
    def is_selected(self) -> bool:
        ...

class Regime(Protocol):

    def get_rules(self) -> List[str]:
        ...