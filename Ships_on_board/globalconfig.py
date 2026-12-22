from enum import Enum

# ROZMIAR OKNA
WIDTH = 1600
HEIGHT = 900

# ROZMIAR PLANSZY
LENGTH = 10


# STAN POLA
class STATE(Enum):
    EMPTY = 0
    SHIP = 1
    MISS = 2
    HIT = 3


# POZIOM BOTA
class BOTDIFFICULTY(Enum):
    POCZATKUJACY = 0
    SREDNIOZA = 1
    HIGH = 2


# KOMUNIKATY POLACZENIA LAN
CONNECTION_SUCCESS = "Połączenie udane"
CONNECTION_FAIL = "Połączenie nieudane"

# USTAWIENIA LAN
PORT = 8000
LOCAL_IP = "0.0.0.0"
HOST_IP = "67.67.67.67"  # by się połączyć, należy podać ip servera
# KOMUNIKATY NA INTERFEJS
SHOT_HIT = "Trafiony!"
SHOT_KILL = "Zatopiony!"
SHOT_MISS = "Pudło :("
SHOT_WRONG = "To pole zostało już strzelone"


# Klasa pola. Domyślny stan pola to pusty
class Pole:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.stan_pola = STATE.EMPTY
        self.saved_length = 0 #mozemu to dodac tu pls na potrzebe budowy statku?

    def zmiana_stanu(self, stan):
        self.stan_pola = stan
