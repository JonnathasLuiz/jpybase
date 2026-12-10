"""
Classes base abstratas de domínio (Shared Kernel / DDD) e Contexto de Execução.
"""

from abc import ABC
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from jpybase.modules.dsl.selector.domain import SelectableNode

if TYPE_CHECKING:
    from jpybase.modules.dsl.governance.domain import Regime


class Entity(ABC):
    """
    Classe base para Entidades no sistema.
    Entidades possuem uma identidade única (id).
    """

    def __init__(self, id: str) -> None:
        self._id = id

    @property
    def id(self) -> str:
        return self._id

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return False
        return type(self) is type(other) and self.id == other.id

    def __hash__(self) -> int:
        return hash((type(self), self._id))


class ValueObject(ABC):
    """
    Classe base para Objetos de Valor (Value Objects).
    Value Objects são imutáveis e definidos pela igualdade de seus atributos.
    """

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ValueObject):
            return False
        return self.__dict__ == other.__dict__

    def __hash__(self) -> int:
        return hash(tuple(sorted(self.__dict__.items())))


class AggregateRoot(Entity):
    """
    Classe base para Raízes de Agregado (Aggregate Roots).
    Garante a consistência de um limite de transação de domínio.
    """

    pass


class GovernanceNode(Entity, SelectableNode, ABC):
    """
    Classe abstrata base para qualquer nó de governança (Territórios, Empresas, Bancos, etc.).
    Centraliza navegação hierárquica, atributos genéricos e gestão de regimes.
    """

    def __init__(
        self,
        id: str,
        name: str,
        parent: Optional["GovernanceNode"] = None,
        attributes: Optional[Dict[str, Any]] = None,
        regime: Optional["Regime"] = None,
    ) -> None:
        super().__init__(id)
        self._name = name
        self._parent: Optional["GovernanceNode"] = None
        self._attributes: Dict[str, Any] = attributes if attributes is not None else {}
        self._children: List["GovernanceNode"] = []
        self.regime: Optional["Regime"] = regime

        if parent is not None:
            self.parent = parent

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = value

    @property
    def parent(self) -> Optional["GovernanceNode"]:
        return self._parent

    @parent.setter
    def parent(self, parent_node: Optional["GovernanceNode"]) -> None:
        if self._parent == parent_node:
            return
        old_parent = self._parent
        self._parent = parent_node

        if old_parent and self in old_parent.get_children():
            old_parent.remove_child(self)

        if parent_node and self not in parent_node.get_children():
            parent_node.add_child(self)

    @property
    def attributes(self) -> Dict[str, Any]:
        return self._attributes

    def get_attribute(self, key: str, default: Optional[Any] = None) -> Any:
        return self._attributes.get(key, default)

    def set_attribute(self, key: str, value: Any) -> None:
        self._attributes[key] = value

    def add_child(self, child: "GovernanceNode") -> None:
        """Adiciona um nó filho subordinado a este nó."""
        if child not in self._children:
            self._children.append(child)
            child.parent = self

    def remove_child(self, child: "GovernanceNode") -> None:
        """Remove um nó filho subordinado deste nó."""
        if child in self._children:
            self._children.remove(child)
            child.parent = None

    def get_children(self) -> List["GovernanceNode"]:
        """Retorna a lista de filhos diretos do nó."""
        return list(self._children)

    def is_composite(self) -> bool:
        """
        Indica se o nó suporta/pode conter filhos.
        Retorna True por padrão em GovernanceNode.
        """
        return True

    def get_path(self) -> str:
        """
        Retorna o caminho completo do nó na árvore hierárquica.
        Exemplo: 'EmpresaPai/EmpresaFilha/Territorio'
        """
        path_segments: List[str] = [self._name]
        current: Optional["GovernanceNode"] = self._parent

        while current is not None:
            path_segments.append(current.name)
            current = current.parent

        path_segments.reverse()
        return "/".join(path_segments)

    def getPath(self) -> str:
        """
        Alias em camelCase para `get_path()` para garantir compatibilidade técnica.
        """
        return self.get_path()

    def get_active_regime(self) -> Optional["Regime"]:
        """
        Retorna o regime ativo do nó.
        Se o regime próprio for None, busca recursivamente no nó pai.
        """
        if self.regime is not None:
            return self.regime
        if self._parent is not None:
            return self._parent.get_active_regime()
        return None


@dataclass
class ExecutionContext:
    """
    Contexto de execução carregado durante o processamento de propostas/comandos.
    Contém dados sobre o ator atual, jurisdição e parâmetros de ambiente.
    """

    actor: str
    jurisdiction_path: str
    attributes: Dict[str, Any] = field(default_factory=dict)

    @property
    def target_selector(self) -> Any:
        return self.attributes.get("target_selector")

    @target_selector.setter
    def target_selector(self, value: Any) -> None:
        self.attributes["target_selector"] = value

    def get_attribute(self, key: str, default: Optional[Any] = None) -> Any:
        return self.attributes.get(key, default)

    def set_attribute(self, key: str, value: Any) -> None:
        self.attributes[key] = value
