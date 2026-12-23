from enum import Enum

# ROZMIAR OKNA
WIDTH = 1600
HEIGHT = 900

# ROZMIAR PLANSZY
LENGTH = 10
CELL_SIZE = 36  # rozmiar jednego pola planszy w pikselach

# ZESTAW STATKOW
FLEET=[4,3,3,2,2,2,1,1,1,1]
# STAN POLA
class STATE(Enum):
    EMPTY = 0
    SHIP = 1
    MISS = 2
    HIT = 3


# POZIOM BOTA
class BOTDIFFICULTY(Enum):
    BEGGINER = 0
    MEDIUM = 1
    HIGH = 2


# KOMUNIKATY POLACZENIA LAN
CONNECTION_SUCCESS = "Połączenie udane"
CONNECTION_FAIL = "Połączenie nieudane"
GAME_FULL = "Gra jest pełna!"
GAME_NOT_READY = "Statki nie zostały ustawione!"
GAME_SHOT_NOT_ALLOWED = "Trwa tura przeciwnika!"
BAD_MESSAGE = "Serwer odrzucił wiadomość"


class MessageType(str, Enum):  # typy wiadomości w komunikacji serwer-klient
    READY = "ready"
    SHOT = "shot"
    SHOT_RESULT = "shot_result"
    GAME_OVER = "game_over"
    ERROR = "error"


# USTAWIENIA LAN
PORT = 8000
LOCAL_IP = "0.0.0.0"
HOST_IP = "67.67.67.67"  # by się połączyć, należy podać ip servera
# KOMUNIKATY NA INTERFEJS
SHOT_HIT = "Trafiony!"
SHOT_KILL = "Zatopiony!"
SHOT_MISS = "Pudło :("
SHOT_WRONG = "W to pole już strzelano"



# Klasa pola. Domyślny stan pola to pusty
class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.cell_state = STATE.EMPTY
        self.saved_length = 0 #mozemu to dodac tu pls na potrzebe budowy statku?

    def change_state(self, stan):
        self.cell_state = stan
