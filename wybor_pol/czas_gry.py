"""liczniki czasu"""


def pozostale_sekundy(start_ms, teraz_ms, limit_sekund=60):
    """ile sekund na zaznaczenie jeszcze pozostało zaokrąglenie w górę"""
    if limit_sekund <= 0:
        raise ValueError("Limit czasu musi być dodatni")
    minelo_ms = max(0, teraz_ms - start_ms)
    pozostalo_ms = max(0, limit_sekund * 1000 - minelo_ms)
    return (pozostalo_ms + 999) // 1000


def czy_mozna_zaznaczac(start_ms, teraz_ms, limit_sekund=60):
    """sprawdza limit czasu"""
    if limit_sekund <= 0:
        raise ValueError("Limit czasu musi być dodatni")
    return teraz_ms - start_ms < limit_sekund * 1000


def czas_rozgrywki(start_ms, teraz_ms):
    """czas gry w sekundach"""
    return max(0, (teraz_ms - start_ms) // 1000)


def formatuj_czas(sekundy):
    """zapisuje czas jako mm ss lub gg mm ss"""
    if sekundy < 0:
        raise ValueError("Czas nie może być ujemny")
    h, reszta = divmod(sekundy, 3600)
    m, s = divmod(reszta, 60)
    if h:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"
