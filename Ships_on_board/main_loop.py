from Ships_on_board.globalconfig import STATE
from surfaces.plansza import *
import pygame
import Ships_on_board.ship_construction
import Ships_on_board.ship_build
import Ships_on_board.ship_confirm_or_delate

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
                if last_button.ship_confirm() == True:
                    text = f"ships remaining: {fleet} "
                else:
                    text = "you can't construct this ship"
                    # USUWANIE STATKU!!!!
                    for pole in last_button.ship_delate():
                        plansza.ustaw_stan(x, y, STATE.EMPTY)
                        pole.saved_length = 0
                last_button = None

        elif event.type == MOUSEBUTTONDOWN:
            button=plansza.pole_z_myszy(event.pos)
            if button!=None:
                y,x=button
            if event.button == 1:  # lewy przycisk to dodaj pole statku
                for button in buttons:
                    if button.rect.collidepoint(event.pos) and plansza.pobierz_stan(x,y)==STATE.EMPTY:
                        plansza.ustaw_stan(x, y, STATE.SHIP)
                        if last_button != None and last_button.marked == True and last_button not in button.ship_delate():
                            plansza.ustaw_stan(x, y, STATE.SHIP)  # to inny statek, cofnij
                            text = "najpierw zatwierdź poprzedni statek Enterem"
                        if button.build_ship() == False:
                            plansza.ustaw_stan(x, y, STATE.SHIP)
                        else:
                            last_button = button

            elif event.button == 3:  # prawy przycisk to usuń pole
                for button in buttons:
                    if button.rect.collidepoint(event.pos) == True and plansza.pobierz_stan(x,y)==STATE.SHIP:
                        plansza.ustaw_stan(x, y, STATE.SHIP)
                        previous_button = button.saved_length
                        button.saved_length = 0
                        if previous_button != 0:
                            fleet.append(previous_button)
                            fleet.sort()
                            text = f"ships remaining: {fleet} "
             # poprawka co do pomniejszych bledow przy ustawianiu statkow- pozycja ostatniego przycisku
            last_button = None
            for button in buttons:
                if plansza.pobierz_stan(x,y)==STATE.SHIP and button.saved_length == 0:
                    last_button = button
    screen.fill((255, 192, 203))
    board()
    napis()