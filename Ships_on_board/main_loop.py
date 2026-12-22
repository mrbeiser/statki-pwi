import pygame
from pygame.locals import K_ESCAPE, KEYDOWN, QUIT, MOUSEBUTTONDOWN, K_RETURN
from globalconfig import STATE, FLEET
from Ships_on_board.ship_confirm_or_delate import ship_confirm, ship_delate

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
                y, x=last_button
                if ship_confirm(plansza, x, y, fleet) == True:
                    text = f"ships remaining: {fleet} "
                else:
                    text = "you can't construct this ship"
                    # USUWANIE STATKU!!!!
                    for butto in last_button.ship_delate():
                        for bx, by in ship_delate(plansza, x, y):
                            plansza.ustaw_stan(bx, by, STATE.EMPTY)
                            plansza.pola[by][bx].saved_length = 0
                last_button = None

        elif event.type == MOUSEBUTTONDOWN:
            button=plansza.pole_z_myszy(event.pos)
            if button!=None:
                y,x=button
                if event.button == 1 and plansza.pobierz_stan(x,y)==STATE.EMPTY:  # lewy przycisk to dodaj pole statku
                    plansza.ustaw_stan(x, y, STATE.SHIP)
                    if last_button != None and plansza.pobierz_stan(last_button[0], last_button[1]) == STATE.SHIP and last_pole not in ship_delate(plansza, x, y):
                        plansza.ustaw_stan(x, y, STATE.SHIP)  # to inny statek, cofnij
                        text = "press Enter first"
                        if button.build_ship() == False:
                            plansza.ustaw_stan(x, y, STATE.SHIP)
                        else:
                            last_button = (x,y)

                elif event.button == 3 and plansza.pobierz_stan(x,y)==STATE.SHIP:  # prawy przycisk to usuń pole
                            plansza.ustaw_stan(x, y, STATE.SHIP)
                            previous_length = plansza.pola[(y,x)].saved_length
                            plansza.pola[(y,x)].saved_length = 0
                            if previous_length != 0:
                                fleet.append(previous_button)
                                fleet.sort()
                                text = f"ships remaining: {fleet} "
             # poprawka co do pomniejszych bledow przy ustawianiu statkow- pozycja ostatniego przycisku
                last_button = None
                for by in range(10):
                    for bx in range(10):
                        if plansza.pobierz_stan(x,y)==STATE.SHIP and plansza.pola[(by,bx)].saved_length == 0:
                            last_button = button
    screen.fill((255, 192, 203))
    board()
    napis()