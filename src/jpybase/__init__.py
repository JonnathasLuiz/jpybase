"""
Módulo re-exportador do pacote core.
"""

from jpybase.container import AppContainer, ServiceProvider, ServiceNotFoundError
from jpybase.event_bus import EventDispatcher, EventListener
from jpybase.transactions import TransactionBatchManager, TransactionError
from jpybase.domain import Entity, ValueObject
from jpybase.provider import ServiceProvider
from jpybase.protocols import ServiceProviderProtocol

__all__ = [
    "ServiceProviderProtocol",
    "AppContainer",
    "ServiceNotFoundError",
    "EventDispatcher",
    "EventListener",
    "TransactionBatchManager",
    "TransactionError",
    "Entity",
    "ValueObject",
    "ServiceProvider",
]
