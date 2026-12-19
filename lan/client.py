# skrypt wymaga modułu websockets - pamiętaj o instalacji komendą pip install -r requirements.txt
#
#
#
# do uruchomienia klienta wykorzystaj komendę python -m lan.client
# plik należy uruchamiać z głównego katalogu (zostanie to naprawione po dodaniu pętli gry)
# obecnie ip podaje sie w globalconfig.py, normalnie powinno się je podawać w samej grze
#
#

import asyncio
import json

import websockets
from websockets.asyncio.client import ClientConnection

from globalconfig import CONNECTION_SUCCESS, HOST_IP, PORT

URI = f"ws://{HOST_IP}:{PORT}"


async def take_input() -> dict:
    message = input("Wpisz wiadomosc ")
    return {"message": message}


async def connect_to_host():  # nawiąż połączenie z hostem
    async with websockets.connect(URI) as connection:
        try:
            reply = await connection.recv()
            if reply == CONNECTION_SUCCESS:
                await game_loop(connection)
            else:
                print(reply)
                return
        except websockets.ConnectionClosed:
            print("Lost connection to the server")
            return


async def game_loop(  # obecnie polega jedynie na wysyłaniu wiadomości, w przyszłości należy dodać ustawianie statków, strzały itp.
    connection: ClientConnection,
):
    while True:
        try:
            message = await take_input()
            await send_message(message, connection)
            reply = await connection.recv()
            print(reply)
        except websockets.ConnectionClosed:
            print("Lost connection to the server")
            return


async def send_message(message: dict, connection: ClientConnection):
    await connection.send(
        json.dumps(message)
    )  # konwertuje dict na json, dzięki czemu można przesłać wiadomość (connection obsługuje tylko string lub suche bajty)


try:
    asyncio.run(connect_to_host())
except (
    KeyboardInterrupt
):  # dodane na potrzeby testów, by nie było brzydkiego tracebacku
    print("\nClient terminated")
