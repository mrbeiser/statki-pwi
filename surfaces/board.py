import pygame

from globalconfig import CELL_SIZE, FLEET, LENGTH, STATE, Cell


class Board:
    def __init__(self, x: int, y: int, show_ships: bool = True) -> None:
        self.x = x
        self.y = y
        self.cell_size = CELL_SIZE
        self.show_ships = show_ships
        self.cells = [
            [Cell(column, row) for row in range(LENGTH)] for column in range(LENGTH)
        ]
        self.selected: set[tuple[int, int]] = set()
        self.fleet = list(FLEET)

    def cell_from_mouse(self, position: tuple[int, int]) -> tuple[int, int] | None:
        x, y = position
        column = (x - self.x) // self.cell_size
        row = (y - self.y) // self.cell_size
        if 0 <= column < LENGTH and 0 <= row < LENGTH:
            return column, row
        return None

    def set_state(self, x: int, y: int, state: STATE) -> None:
        self.cells[x][y].change_state(state)
        self.selected.discard((x, y))

    def get_state(self, x: int, y: int) -> STATE:
        cell = self.cells[x][y]
        return cell.cell_state

    def select(self, x: int, y: int) -> bool:
        if not (0 <= x < LENGTH and 0 <= y < LENGTH):
            return False
        if (x, y) in self.selected:
            return False
        if self.get_state(x, y) in (STATE.HIT, STATE.MISS):
            return False
        self.selected.add((x, y))
        return True

    def clear_selection(self) -> None:
        self.selected.clear()

    def draw(
        self,
        display: pygame.Surface,
        font: pygame.Font,
        font_header: pygame.Font,
        title: str,
    ) -> None:
        side = LENGTH * self.cell_size
        header = font_header.render(title, True, (83, 30, 59))
        display.blit(header, (self.x + (side - header.get_width()) // 2, self.y - 69))
        pointed = self.cell_from_mouse(pygame.mouse.get_pos())

        for row in range(LENGTH):
            for column in range(LENGTH):
                state = self.get_state(column, row)
                if state == STATE.HIT:
                    colour = (220, 55, 85)
                elif state == STATE.MISS:
                    colour = (157, 177, 200)
                elif state == STATE.SHIP and self.show_ships:
                    colour = (110, 108, 132)
                elif (column, row) in self.selected:
                    colour = (255, 20, 140)
                elif pointed == (column, row) and not self.show_ships:
                    colour = (255, 100, 130)
                elif self.show_ships:
                    colour = (250, 244, 249)
                else:
                    colour = (255, 238, 243)

                rectangle = pygame.Rect(
                    self.x + column * self.cell_size,
                    self.y + row * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(display, colour, rectangle)
                pygame.draw.rect(display, (167, 73, 110), rectangle, 1)

        for i in range(LENGTH):
            char = font.render(chr(65 + i), True, (83, 30, 59))
            x = self.x + i * self.cell_size + (self.cell_size - char.get_width()) // 2
            display.blit(char, (x, self.y - 29))
            number = font.render(str(i + 1), True, (83, 30, 59))
            y = (
                self.y
                + i * self.cell_size
                + (self.cell_size - number.get_height()) // 2
            )
            display.blit(number, (self.x - number.get_width() - 8, y))
