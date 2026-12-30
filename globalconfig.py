from enum import Enum

# ROZMIAR OKNA
WIDTH = 1600
HEIGHT = 900

# ROZMIAR PLANSZY
LENGTH = 10
CELL_SIZE = 36  # rozmiar jednego pola planszy w pikselach

# ZESTAW STATKOW
# Każdy element to długość statku; powtórzenia określają liczbę statków danego rozmiaru.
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
GAME_ALREADY_OVER = "Gra została zakończona."
BAD_MESSAGE = "Serwer odrzucił wiadomość"
# Te teksty trafiają do `response.reason` w odrzuconym READY.
READY_BAD_FLEET = "Flota musi być listą statków."
READY_BAD_SHIP = "Każdy statek musi zawierać współrzędne."
READY_BAD_COORDINATE = "Współrzędne muszą mieć postać [kolumna, wiersz]."
READY_OUT_OF_BOUNDS = "Współrzędne statku są poza planszą."
READY_DUPLICATE_CELL = "Pola statków nie mogą się powtarzać."
READY_NOT_STRAIGHT = "Statek musi być prosty i poziomy albo pionowy."
READY_NOT_CONTIGUOUS = "Pola statku muszą tworzyć ciągłą linię."
READY_WRONG_FLEET = "Liczba i długość statków muszą odpowiadać wymaganej flocie."
READY_SHIPS_TOUCH = "Statki nie mogą stykać się bokiem ani po przekątnej."
READY_GAME_STARTED = "Gra już się rozpoczęła."


# W kopercie JSON `type` wybiera operację, a `response` niesie jej dane.
# W odpowiedziach serwer dodaje `role`; przy odrzuceniu READY podaje `reason`.
class MessageType(str, Enum):  # typy wiadomości w komunikacji serwer-klient
    READY = "ready"
    READY_RESULT = "ready_result"
    GAME_STARTED = "game_started"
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


############################### USTAWIENIA SYSTEMU POWIADOMIEŃ ###############################

# TYPY POWIADOMIEŃ
class NotificationType(Enum):
    SUCCESS = 1
    WARNING = 2
    ERROR = 3


# WYMIARY POWIADOMIEŃ
NOTIFICATION_WIDTH = 400
NOTIFICATION_HEIGHT = 98
NOTIFICATION_MARGIN_TOP = 20
NOTIFICATION_BORDER_RADIUS = 18
NOTIFICATION_BORDER_WIDTH = 2
NOTIFICATION_PADDING_X = 20
NOTIFICATION_PADDING_Y = 12
NOTIFICATION_TEXT_GAP = 20
NOTIFICATION_SHADOW = 4

# CZAS POWIADOMIEŃ
NOTIFICATION_DURATION = 3
NOTIFICATION_ANIMATION_DURATION = 0.3

# KOLORY POWIADOMIEŃ
NOTIFICATION_COLORS = {
    NotificationType.SUCCESS: (138, 233, 178),
    NotificationType.WARNING: (255, 203, 108),
    NotificationType.ERROR: (255, 130, 140)
}

NOTIFICATION_BORDER_COLOR = (0, 0, 0)
NOTIFICATION_TEXT_COLOR = (36, 21, 33)
NOTIFICATION_SHADOW_COLOR = (65, 16, 43, 65)

# CZCIONKI POWIADOMIEŃ
NOTIFICATION_FONT = "Trebuchet MS,Arial"
NOTIFICATION_TITLE_SIZE = 24
NOTIFICATION_MESSAGE_SIZE = 18
