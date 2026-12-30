"""Transport WebSocket dla gry LAN.

Gniazdo i pętla asyncio działają w wątku sieciowym; GUI wymienia z nim dane przez
bezpieczne wątkowo kolejki, więc wątek sieciowy nie modyfikuje obiektów Pygame.
"""

import asyncio
import json
import queue
import threading

import websockets
from websockets.asyncio.client import ClientConnection

from globalconfig import CONNECTION_SUCCESS, PORT, MessageType
from lan.fleet import Fleet


def ready_message(ships: Fleet) -> str:
    """Koduje flotę do koperty READY oczekiwanej przez serwer."""
    return json.dumps(
        {
            "type": MessageType.READY,
            "response": {"ships": ships},
        },
        ensure_ascii=False,
    )


def shot_message(column: int, row: int) -> str:
    """Koduje strzał; współrzędne są zerowane od lewego górnego pola planszy."""
    return json.dumps(
        {
            "type": MessageType.SHOT,
            "response": {"column": column, "row": row},
        },
        ensure_ascii=False,
    )


class LANClient:
    """Publiczne metody są API GUI; metody zaczynające się od `_` obsługują transport.

    Wysyłka trafia do kolejki asyncio przez `call_soon_threadsafe`, a odebrane
    obiekty JSON wracają do sceny przez standardową, wątkowo bezpieczną kolejkę.
    """

    def __init__(self, ip: str) -> None:
        self.uri = f"ws://{ip}:{PORT}"
        self.events: queue.Queue[dict] = queue.Queue()
        self._loop: asyncio.AbstractEventLoop | None = None
        self._outgoing: asyncio.Queue[str] | None = None
        self._thread = threading.Thread(target=self._run, daemon=True)

    def start(self) -> None:
        """Uruchamia wątek, który będzie obsługiwał pętlę asyncio i WebSocket."""
        self._thread.start()

    def send_ready(self, ships: Fleet) -> bool:
        """Kolejkuje READY; zwraca False, dopóki wątek nie utworzy kolejki asyncio."""
        if self._loop is None or self._outgoing is None:
            return False
        self._loop.call_soon_threadsafe(
            self._outgoing.put_nowait, ready_message(ships)
        )
        return True

    def send_shot(self, column: int, row: int) -> bool:
        """Kolejkuje strzał bez bezpośredniego dostępu GUI do gniazda."""
        if self._loop is None or self._outgoing is None:
            return False
        self._loop.call_soon_threadsafe(
            self._outgoing.put_nowait, shot_message(column, row)
        )
        return True

    def _run(self) -> None:
        asyncio.run(self._connect())

    async def _connect(self) -> None:
        self._loop = asyncio.get_running_loop()
        self._outgoing = asyncio.Queue()
        try:
            async with websockets.connect(self.uri) as connection:
                reply = await connection.recv()
                if reply != CONNECTION_SUCCESS:
                    self.events.put({"type": "connection_error", "message": reply})
                    return

                self.events.put({"type": "connected"})
                sender = asyncio.create_task(self._send_messages(connection))
                receiver = asyncio.create_task(self._receive_messages(connection))
                done, pending = await asyncio.wait(
                    (sender, receiver), return_when=asyncio.FIRST_COMPLETED
                )
                # Po zamknięciu jednego kierunku anulujemy drugie zadanie transportowe.
                for task in pending:
                    task.cancel()
                results = await asyncio.gather(
                    *done, *pending, return_exceptions=True
                )
                for result in results:
                    if isinstance(result, Exception):
                        self.events.put(
                            {"type": "connection_error", "message": str(result)}
                        )
        except (OSError, websockets.WebSocketException) as error:
            self.events.put({"type": "connection_error", "message": str(error)})

    async def _send_messages(self, connection: ClientConnection) -> None:
        assert self._outgoing is not None
        while True:
            message = await self._outgoing.get()
            await connection.send(message)

    async def _receive_messages(self, connection: ClientConnection) -> None:
        """Dekoduje odpowiedzi serwera i publikuje je dla wątku Pygame."""
        async for message in connection:
            try:
                response = json.loads(message)
                if isinstance(response, dict):
                    self.events.put(response)
                else:
                    self.events.put(
                        {
                            "type": "connection_error",
                            "message": "Błędna odpowiedź serwera.",
                        }
                    )
            except json.JSONDecodeError:
                self.events.put(
                    {"type": "connection_error", "message": "Błędna odpowiedź serwera."}
                )