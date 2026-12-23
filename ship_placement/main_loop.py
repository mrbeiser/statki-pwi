from pygame.locals import K_RETURN, KEYDOWN, MOUSEBUTTONDOWN

from globalconfig import STATE
from surfaces.board import Board
from ship_placement.ship_build import build_ship
from ship_placement.ship_confirm_or_delete import ship_confirm, ship_delete


class ShipPlacement:
    def __init__(self, board: Board, font, font_header, title="TWOJA PLANSZA"):
        self.board = board
        self.font = font
        self.font_header = font_header
        self.title = title
        self.text = ""
        self.last_button = None

    # było texts()
    def draw(self,screen):
        self.board.draw(screen, self.font, self.font_header, self.title)
        screen.blit(self.font.render(self.text, True, (0, 0, 0)), (20, 520))

    def show_fleet(self):
        self.text = f"ships remaining: {self.board.fleet}"

    def handle_event(self,event):
        if event.type == KEYDOWN and event.key == K_RETURN:
            self.confirm()
        elif event.type == MOUSEBUTTONDOWN:
            button = self.board.cell_from_mouse(event.pos)
            if button is None:
                return
            x, y = button
            state = self.board.get_state(x, y)
            if event.button == 1 and state == STATE.EMPTY:
                self.add_cell(x, y)
            elif event.button == 3 and state == STATE.SHIP:
                self.remove_cell(x, y)
            self.last_button = self.find_unconfirmed()

    # zatwierdzanie statkow za pomoca enteru
    def confirm(self):
        if self.last_button is None:
            return
        x, y = self.last_button
        if ship_confirm(self.board, x, y) == True:
            self.show_fleet()
        else:
            self.text = "you can't construct this ship"
            # USUWANIE STATKU!!!!
            for bx, by in ship_delete(self.board, x, y):
                self.board.set_state(bx, by, STATE.EMPTY)
                self.board.cells[bx][by].saved_length = 0
        self.last_button = self.find_unconfirmed()

    def add_cell(self,x,y):
        self.board.set_state(x, y, STATE.SHIP)
        if self.last_button != None and self.board.get_state(self.last_button[0], self.last_button[1]) == STATE.SHIP and self.last_button not in ship_delete(self.board, x, y):
            self.board.set_state(x, y, STATE.EMPTY)  # to inny statek, cofnij
            self.text = "press Enter first"
        elif build_ship(self.board, x, y) == False:
            self.board.set_state(x, y, STATE.EMPTY)

    def remove_cell(self,x,y):
        previous_length = self.board.cells[x][y].saved_length
        for bx, by in ship_delete(self.board, x, y):  # zapominanie statku
            self.board.cells[bx][by].saved_length = 0
        self.board.set_state(x, y, STATE.EMPTY)  # pamietamy o usuwaniu tez zaznaczonego przed chwila
        if previous_length != 0:  # powrot statku do floty
            self.board.fleet.append(previous_length)
            self.board.fleet.sort()
            self.show_fleet()

    def find_unconfirmed(self):
        for y in range(10):
            for x in range(10):
                if self.board.get_state(x, y) == STATE.SHIP and self.board.cells[x][y].saved_length == 0:
                    return x, y
        return None
