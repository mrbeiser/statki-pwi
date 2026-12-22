from globalconfig import STATE, LENGTH, SHOT_HIT, SHOT_KILL, SHOT_MISS, SHOT_WRONG


def czesci_statku(plansza, wiersz, kolumna):
    """Zwraca listę pól (wiersz, kolumna) statku, do którego należy to pole."""
    statek = []
    do_sprawdzenia = [(wiersz, kolumna)]
    odwiedzone = set()
    while do_sprawdzenia:
        w, k = do_sprawdzenia.pop()
        if (w, k) in odwiedzone or not (0 <= w < LENGTH and 0 <= k < LENGTH):
            continue
        odwiedzone.add((w, k))
        if plansza.pobierz_stan(k, w) not in (STATE.SHIP, STATE.HIT):
            continue
        statek.append((w, k))
        for dw, dk in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            do_sprawdzenia.append((w + dw, k + dk))
    return statek


def oddaj_strzal(plansza, wiersz, kolumna):
    """Zmienia stan pola na planszy i zwraca komunikat z globalconfig."""
    stan = plansza.pobierz_stan(kolumna, wiersz)
    if stan in (STATE.HIT, STATE.MISS):
        return SHOT_WRONG
    if stan == STATE.EMPTY:
        plansza.ustaw_stan(kolumna, wiersz, STATE.MISS)
        return SHOT_MISS

    plansza.ustaw_stan(kolumna, wiersz, STATE.HIT)
    statek = czesci_statku(plansza, wiersz, kolumna)
    if all(plansza.pobierz_stan(k, w) == STATE.HIT for w, k in statek):
        return SHOT_KILL
    return SHOT_HIT


def czy_dalej_strzela(komunikat):
    """Po trafieniu gracz strzela dalej, po pudle zmiana tury."""
    return komunikat != SHOT_MISS


def wszystkie_zatopione(plansza):
    """True, jeśli na planszy nie został żaden nietrafiony kawałek statku."""
    return not any(pole.stan_pola == STATE.SHIP
                   for rzad in plansza.pola for pole in rzad)