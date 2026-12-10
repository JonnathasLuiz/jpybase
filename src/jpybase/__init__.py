"""
Módulo re-exportador do pacote core.
"""

from jpybase.container import AppContainer, ServiceProvider, ServiceNotFoundError
from jpybase.event_bus import EventDispatcher, EventListener
from jpybase.transactions import TransactionBatchManager, TransactionError
from jpybase.domain import Entity, ValueObject, AggregateRoot, ExecutionContext
from jpybase.service_provider import CoreServiceProvider

__all__ = [
    "AppContainer",
    "ServiceProvider",
    "ServiceNotFoundError",
    "EventDispatcher",
    "EventListener",
    "TransactionBatchManager",
    "TransactionError",
    "Entity",
    "ValueObject",
    "AggregateRoot",
    "ExecutionContext",
    "CoreServiceProvider",
]
