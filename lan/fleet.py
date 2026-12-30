from collections import Counter

from globalconfig import (
    FLEET,
    LENGTH,
    READY_BAD_COORDINATE,
    READY_BAD_FLEET,
    READY_BAD_SHIP,
    READY_DUPLICATE_CELL,
    READY_NOT_CONTIGUOUS,
    READY_NOT_STRAIGHT,
    READY_OUT_OF_BOUNDS,
    READY_SHIPS_TOUCH,
    READY_WRONG_FLEET,
)


Fleet = tuple[tuple[tuple[int, int], ...], ...]


def validate_fleet(ships: object) -> Fleet | str:
    """Sprawdza flotę z READY; zwraca niemodyfikowalne współrzędne albo tekst błędu.

    Wejście ma format listy z JSON: lista statków, każdy jako lista pól [kolumna, wiersz].
    Akceptujemy wyłącznie flotę zgodną z FLEET, z prostymi, ciągłymi statkami bez stykania.
    """
    if not isinstance(ships, list):
        return READY_BAD_FLEET

    occupied: set[tuple[int, int]] = set()
    parsed_ships: list[list[tuple[int, int]]] = []

    for ship in ships:
        if not isinstance(ship, list) or not ship:
            return READY_BAD_SHIP

        coordinates: list[tuple[int, int]] = []
        for coordinate in ship:
            if (
                not isinstance(coordinate, list)
                or len(coordinate) != 2
                # bool jest podtypem int w Pythonie, ale nie jest współrzędną planszy.
                or any(type(value) is not int for value in coordinate)
            ):
                return READY_BAD_COORDINATE
            column, row = coordinate
            if not (0 <= column < LENGTH and 0 <= row < LENGTH):
                return READY_OUT_OF_BOUNDS
            cell = (column, row)
            if cell in occupied:
                return READY_DUPLICATE_CELL
            occupied.add(cell)
            coordinates.append(cell)

        columns = {column for column, _ in coordinates}
        rows = {row for _, row in coordinates}
        if len(coordinates) > 1:
            if len(rows) == 1:
                positions = sorted(columns)
            elif len(columns) == 1:
                positions = sorted(rows)
            else:
                return READY_NOT_STRAIGHT
            if positions != list(range(positions[0], positions[-1] + 1)):
                return READY_NOT_CONTIGUOUS
        parsed_ships.append(coordinates)

    if Counter(map(len, parsed_ships)) != Counter(FLEET):
        return READY_WRONG_FLEET

    # Różnica najwyżej 1 na obu osiach wykrywa stykanie bokiem i po przekątnej.
    for index, ship in enumerate(parsed_ships):
        for other_ship in parsed_ships[index + 1 :]:
            if any(
                abs(column - other_column) <= 1
                and abs(row - other_row) <= 1
                for column, row in ship
                for other_column, other_row in other_ship
            ):
                return READY_SHIPS_TOUCH

    # JSON wymaga list na wejściu; zaakceptowany stan zamrażamy jako krotki.
    return tuple(tuple(ship) for ship in parsed_ships)
