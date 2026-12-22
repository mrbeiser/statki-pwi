# skrypt wymaga modułu websockets - pamiętaj o instalacji komendą pip install -r requirements.txt
#
#
#
# do uruchomienia serwera wykorzystaj komendę python -m lan.server
# plik należy uruchamiać z głównego katalogu (zostanie to naprawione po dodaniu pętli gry)
#
#
#
import asyncio
import socket

import websockets
from websockets.asyncio.server import ServerConnection

from Ships_on_board.globalconfig import CONNECTION_SUCCESS, LOCAL_IP, PORT


class GameLAN:
    def __init__(self):
        self.player_1: ServerConnection = None
        self.player_2: ServerConnection = None


def get_host_ip():  # moze nie dzialac na niektorych distro, do naprawienia w przyszlosci
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return ip


def free_player_slot(connection):  # w razie utraty polaczenia - uwolnij slot
    if connection is game.player_1:
        game.player_1 = None
    elif connection is game.player_2:
        game.player_2 = None


async def handle_message(connection, role, message):
    print(f"Received from {role}: {message}")
    await connection.send("Message received!")


async def handler(connection):
    role = None
    try:
        if game.player_1 is None:  # jesli slot nie jest zajety -> zajmij
            game.player_1 = connection
            role = "player_1"
        elif game.player_2 is None:
            game.player_2 = connection
            role = "player_2"
        else:
            await connection.send(
                "Game is full!"
            )  # jesli wszystkie sloty sa zajęte -> rzuć komunikat
            return

        print(f"{role} connected")
        await connection.send(CONNECTION_SUCCESS)

        async for message in connection:
            await handle_message(
                connection, role, message
            )  # wyświetl wiadomość, wyślij odpowiedź (sukces)
    except websockets.ConnectionClosed:
        pass
    finally:  # jeśli gracz się odłączy - uwolnij slot
        if role is not None:
            print(f"{role} disconnected")
        free_player_slot(connection)


async def start_server():

    async with websockets.serve(handler, LOCAL_IP, PORT, close_timeout=1):
        print("Server running")
        print("Your ip is ", get_host_ip(), f"at port {PORT}")

        await asyncio.Future()  # runs forever


game = GameLAN()
asyncio.run(start_server())
