"""
Módulo do Barramento de Eventos (EventDispatcher / EventBus).
"""

from typing import Any, Callable, Dict, List, Union

EventListener = Callable[[Any], None]


class EventDispatcher:
    """
    Barramento central de eventos síncronos do sistema.

    Permite registrar ouvintes para eventos específicos e disparar eventos.
    """

    def __init__(self) -> None:
        self._listeners: Dict[str, List[EventListener]] = {}

    def subscribe(self, event_name: str, listener: EventListener) -> None:
        """
        Inscreve um ouvinte para um determinado evento.

        :param event_name: Nome identificador do evento.
        :param listener: Função/método callback a ser executado quando o evento for disparado.
        """
        if event_name not in self._listeners:
            self._listeners[event_name] = []

        if listener not in self._listeners[event_name]:
            self._listeners[event_name].append(listener)

    def unsubscribe(self, event_name: str, listener: EventListener) -> None:
        """
        Remove a inscrição de um ouvinte para um determinado evento.

        :param event_name: Nome identificador do evento.
        :param listener: Função/método callback inscrito previamente.
        """
        if event_name in self._listeners and listener in self._listeners[event_name]:
            self._listeners[event_name].remove(listener)

    def dispatch(self, event_name: str, payload: Any = None) -> None:
        """
        Dispara um evento para todos os ouvintes inscritos de forma síncrona.

        :param event_name: Nome identificador do evento.
        :param payload: Dados/evento passados para os ouvintes.
        """
        listeners = self._listeners.get(event_name, [])
        for listener in listeners:
            listener(payload)

    def has_listeners(self, event_name: str) -> bool:
        """
        Verifica se existem ouvintes registrados para determinado evento.

        :param event_name: Nome identificador do evento.
        :return: True se houver pelo menos um ouvinte, False caso contrário.
        """
        return bool(self._listeners.get(event_name))

    def get_listeners(self, event_name: str) -> List[EventListener]:
        """
        Retorna a lista de ouvintes registrados para determinado evento.

        :param event_name: Nome identificador do evento.
        :return: Lista de callbacks.
        """
        return list(self._listeners.get(event_name, []))
