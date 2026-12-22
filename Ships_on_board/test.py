from Ships_on_board import globalconfig
import pygame
from pygame.locals import (
    K_ESCAPE,
    KEYDOWN,
    QUIT,
    MOUSEBUTTONDOWN,
    K_RETURN,
)

# podstawowe dane, po czesci zaciagniete z globalconfiga
pygame.init()
screen = pygame.display.set_mode([500, 500])
width = globalconfig.WIDTH
height = globalconfig.HEIGHT
space = 30
cell = 36
start = 35
fleet = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


# budujemy clase dla poszczegolnych przyciskow na planszy, tworzymy plansze oraz mechanizm statkow
# sama plansza jest pogladowa i zrobiona tylko pod indywidualne testy
class board_button:
    def __init__(self, position):
        self.x, self.y = position  # pozycja x,y
        self.marked = False  # "stan" pola
        self.rect = pygame.Rect(start + space + self.x * cell, start + space + self.y * cell, cell,
                                cell)  # wiedza o kwadracie
        self.saved_length = 0  # dlugosc statku zachowywana w kazdym polu na potrzebe zmiany dlugosci statku przez gracza

    # jak kliknieto na pole to ma sie zmieniac kolor, ze pole jest zaznaczone(lewy przycisk myszy)
    def change_marked(self, event):
        if event.type == MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos[0], event.pos[1]):
                self.marked = True
                return True

    # jak pole najechane to ma sie tez zmieniac kolor
    def mouse_pos(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

    # funkcja odpowiadajaca za kolory
    def draw(self):
        if self.marked == True:
            pygame.draw.rect(screen, (255, 20, 140), self.rect)
        elif self.mouse_pos() == True:
            pygame.draw.rect(screen, (255, 100, 130), self.rect)
        else:
            pygame.draw.rect(screen, (255, 255, 255), self.rect, 1)

    def button_position(self):
        button[x * 10 + y]  # szufladka, potrzebna do zasad(nwm to pomysl klaudiusza akurat)

    # funkcja majaca za zadanie zliczenie dlugosci statku, pomocna tez przy odejmowaniu dlugosci
    def ship_construction(self):
        x = self.x
        y = self.y
        count1 = 1
        previous_count = self.saved_length  # wazne! pozwala nam badac dlugosc statkow w kazdym miejscu
        while x + 1 <= 9 and buttons[(x + 1) * 10 + y].marked == True:  # prawo
            count1 += 1
            x += 1
            previous_count = max(previous_count, buttons[x * 10 + y].saved_length)
            # wybiera maksymala wartosc aby nie zgubic starej dlugosci statku w przypadku dostawienia nowych pol
        x = self.x
        while x - 1 >= 0 and buttons[(x - 1) * 10 + y].marked == True:  # lewo
            count1 += 1
            x -= 1
            previous_count = max(previous_count, buttons[x * 10 + y].saved_length)
        x = self.x
        y = self.y
        count2 = 1
        while y + 1 <= 9 and buttons[x * 10 + (y + 1)].marked == True:  # w dół
            count2 += 1
            y += 1
            previous_count = max(previous_count, buttons[x * 10 + y].saved_length)
        y = self.y
        while y - 1 >= 0 and buttons[x * 10 + (y - 1)].marked == True:  # w górę
            count2 += 1
            y -= 1
            previous_count = max(previous_count, buttons[x * 10 + y].saved_length)
        return count1, count2, previous_count

    # zasady budowania statkow(brak mozliwosci stawiania po ukosie)
    # dzieki temu ze odolujemy sie do kazdego "klocka" osobno skos dziala dla kazdego z nich a wiec tez nie ma problemow z przerwa 1 bloku miedzy statkami
    def build_ship(self):
        maximum_lenght = 4
        if self.marked == True:
            if self.x < 9 and self.y < 9 and buttons[(self.x + 1) * 10 + (self.y + 1)].marked == True:
                return False
            if self.x > 0 and self.y > 0 and buttons[(self.x - 1) * 10 + (self.y - 1)].marked == True:
                return False
            if self.x < 9 and self.y > 0 and buttons[(self.x + 1) * 10 + (self.y - 1)].marked == True:
                return False
            if self.x > 0 and self.y < 9 and buttons[(self.x - 1) * 10 + (self.y + 1)].marked == True:
                return False
        count1, count2, previous_count = self.ship_construction()
        if count1 > maximum_lenght or count2 > maximum_lenght:
            return False
        return True

    # WARUNEK ZE JESLI COFAMY STATEK TO WRACA ON DO FLOTY, ZAMIANA STATKU NP Z 2 NA 1 ALBO Z 1 NA 2
    def ship_confirm(self):
        count1, count2, previous_count = self.ship_construction()
        count = max(count1, count2)
        # jesli sa takie same to nie zmieniamy nic
        if count == previous_count:
            return True
        if count not in fleet:
            return False
        if previous_count != 0:
            fleet.append(previous_count)
        if previous_count > count:
            fleet.append(previous_count)
        fleet.remove(count)
        self.saved_length += count
        fleet.sort()
        return True

    # system usuwania statku, niezgodnego/ wykorzystanego z floty

    def ship_delate(self):
        to_delate = [self]
        x = self.x
        while x + 1 <= 9 and buttons[(x + 1) * 10 + (self.y)].marked == True:
            x += 1
            to_delate.append(buttons[(x) * 10 + (self.y)])
        x = self.x
        while x - 1 >= 0 and buttons[(x - 1) * 10 + (self.y)].marked == True:
            x -= 1
            to_delate.append(buttons[(x) * 10 + (self.y)])
        y = self.y
        while y + 1 <= 9 and buttons[(self.x) * 10 + (y + 1)].marked == True:
            y += 1
            to_delate.append(buttons[(self.x) * 10 + (y)])
        y = self.y
        while y - 1 >= 0 and buttons[(self.x) * 10 + (y - 1)].marked == True:
            y -= 1
            to_delate.append(buttons[(self.x) * 10 + (y)])

        return to_delate


font = pygame.font.SysFont("Arial", 15)
text = ""


def napis():
    tex = font.render(text, True, (0, 0, 0))
    screen.blit(tex, (20, 465))


buttons = []  # pol mamy 10x10, kazde pole ma swoj przycisk
for i in range(10):
    for j in range(10):
        buttons.append(board_button([i, j]))


def board():
    for button in buttons:
        button.draw()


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
                        pole.marked = False
                        pole.saved_length = 0
                last_button = None

        elif event.type == MOUSEBUTTONDOWN:
            if event.button == 1:  # lewy przycisk to dodaj pole statku
                for button in buttons:
                    if button.rect.collidepoint(event.pos) and button.marked == False:
                        button.marked = True
                        if last_button != None and last_button.marked == True and last_button not in button.ship_delate():
                            button.marked = False  # to inny statek, cofnij
                            text = "najpierw zatwierdź poprzedni statek Enterem"
                        if button.build_ship() == False:
                            button.marked = False
                        else:
                            last_button = button

            elif event.button == 3:  # prawy przycisk to usuń pole
                for button in buttons:
                    if button.rect.collidepoint(event.pos) == True and button.marked == True:
                        button.marked = False
                        previous_button = button.saved_length
                        button.saved_length = 0
                        if previous_button != 0:
                            fleet.append(previous_button)
                            fleet.sort()
                            text = f"ships remaining: {fleet} "

            #poprawka co do pomniejszych bledow przy ustawianiu statkow- pozycja ostatniego przycisku
            last_button = None
            for button in buttons:
                if button.marked == True and button.saved_length == 0:
                    last_button = button
    screen.fill((255, 192, 203))
    board()
    napis()
    pygame.display.flip()
