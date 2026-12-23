"""liczniki czasu"""


def seconds_left(t_zero: int, t_now: int, time_limit: int = 60) -> int:
    """ile sekund na zaznaczenie jeszcze pozostało zaokrąglenie w górę"""
    if time_limit <= 0:
        raise ValueError("Limit czasu musi być dodatni")
    elapsed = max(0, t_now - t_zero)
    time_left = max(0, time_limit * 1000 - elapsed)
    return (time_left + 999) // 1000


def can_select(t_zero: int, t_now: int, time_limit: int = 60) -> bool:
    """sprawdza limit czasu"""
    if time_limit <= 0:
        raise ValueError("Limit czasu musi być dodatni")
    return t_now - t_zero < time_limit * 1000


def game_time(t_zero: int, t_now: int) -> int:
    """czas gry w sekundach"""
    return max(0, (t_now - t_zero) // 1000)


def format_time(seconds: int) -> str:
    """zapisuje czas jako mm ss lub gg mm ss"""
    if seconds < 0:
        raise ValueError("Czas nie może być ujemny")
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"
