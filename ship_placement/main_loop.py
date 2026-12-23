from globalconfig import STATE, WIDTH, HEIGHT
from surfaces import board
from surfaces.board import Board
from ship_placement.ship_build import build_ship
from ship_placement.ship_confirm_or_delete import ship_confirm, ship_delete
import pygame
from pygame.locals import QUIT, K_RETURN, K_ESCAPE, KEYDOWN, MOUSEBUTTONDOWN

text=""
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

def napis():
    tex = font.render(text, True, (0, 0, 0))
    screen.blit(tex, (20, 465))

last_button = None #ostatnie pole nie zaenterowanego statku

running = True
while running:

    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
            # zatwierdzanie statkow za pomoca enteru
            elif event.key == K_RETURN and last_button != None:
                x, y=last_button
                if ship_confirm(plansza, x, y, fleet) == True:
                    text = f"ships remaining: {fleet} "
                else:
                    text = "you can't construct this ship"
                    # USUWANIE STATKU!!!!
                    for butto in last_button.ship_delate():
                        for bx, by in ship_delate(plansza, x, y):
                            plansza.set_state(bx, by, STATE.EMPTY)
                            plansza.cells[by][bx].saved_length = 0
                last_button = None

        elif event.type == MOUSEBUTTONDOWN:
            button=board.cell_from_mouse(event.pos)
            if button!=None:
                y,x=button
                if event.button == 1 and board.get_state(x,y)==STATE.EMPTY:  # lewy przycisk to dodaj pole statku
                    board.set_state(x, y, STATE.SHIP)
                    if last_button != None and board.get_state(last_button[0], last_button[1]) == STATE.SHIP and last_button not in ship_delate(board, x, y):
                        board.set_state(x, y, STATE.SHIP)  # to inny statek, cofnij
                        text = "press Enter first"
                        if build_ship(board,x,y) == False:
                            board.set_state(x, y, STATE.SHIP)
                        else:
                            last_button = (x,y)

                elif event.button == 3 and board.get_state(x,y)==STATE.SHIP:  # prawy przycisk to usuń pole
                            plansza.ustaw_stan(x, y, STATE.SHIP)
                            previous_length = board.cells[(x,y)].saved_length
                            for bx, by in ship_delete(board, x, y): #zapominanie statku
                                board.cells[(bx,by)].saved_length = 0
                            board.set_state(x,y,STATE.EMPTY)# pamietamy o usuwaniu tez zaznaczonego przed chwila
                            if previous_length != 0: #powrot statku do floty
                                fleet.append(previous_length)
                                fleet.sort()
                                text = f"ships remaining: {fleet} "
             # poprawka co do pomniejszych bledow przy ustawianiu statkow- pozycja ostatniego przycisku
                last_button = None
                for by in range(10):
                    for bx in range(10):
                        if board.get_state(bx,by)==STATE.SHIP and board.cells[(bx,by)].saved_length == 0:
                            last_button = button
    screen.fill((255, 192, 203))
    board()
    napis()