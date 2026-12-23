from globalconfig import LENGTH, SHOT_HIT, SHOT_KILL, SHOT_MISS, SHOT_WRONG, STATE
from surfaces.plansza import Plansza


def get_ship_fields(plansza: Plansza, x: int, y: int) -> list[(int, int)]:
    """Zwraca listę pól (wiersz, kolumna) statku, do którego należy to pole."""
    ship = []
    pos_to_check = [(x, y)]
    checked = set()
    while pos_to_check:
        w, k = pos_to_check.pop()
        if (w, k) in checked or not (0 <= w < LENGTH and 0 <= k < LENGTH):
            continue
        checked.add((w, k))
        if plansza.pobierz_stan(k, w) not in (STATE.SHIP, STATE.HIT):
            continue
        ship.append((w, k))
        for dw, dk in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            pos_to_check.append((w + dw, k + dk))
    return ship


def shot(board: Plansza, x: int, y: int) -> STATE:
    """Zmienia stan pola na planszy i zwraca komunikat z globalconfig."""
    stan = board.pobierz_stan(x, y)
    if stan in (STATE.HIT, STATE.MISS):
        return SHOT_WRONG
    if stan == STATE.EMPTY:
        board.ustaw_stan(x, y, STATE.MISS)
        return SHOT_MISS

    board.ustaw_stan(x, y, STATE.HIT)
    statek = get_ship_fields(board, x, y)
    if all(board.pobierz_stan(column, row) == STATE.HIT for column, row in statek):
        return SHOT_KILL
    return SHOT_HIT


def is_still_shooting(komunikat):
    """Po trafieniu gracz strzela dalej, po pudle zmiana tury."""
    return komunikat != SHOT_MISS


def are_all_sunk(plansza):
    """True, jeśli na planszy nie został żaden nietrafiony kawałek statku."""
    return not any(
        pole.stan_pola == STATE.SHIP for rzad in plansza.pola for pole in rzad
    )
