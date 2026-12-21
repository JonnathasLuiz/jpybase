"""
Classes base abstratas de domínio (Shared Kernel / DDD) e Contexto de Execução.
"""

from abc import ABC
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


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

