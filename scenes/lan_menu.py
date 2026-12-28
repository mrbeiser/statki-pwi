import pygame
from scenes.scene import Scene
from scenes.lan_host import LanHost
from scenes.lan_join import LanJoin
from surfaces.button import Button
from globalconfig import (
    WIDTH, HEIGHT,
)
class LanMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 23)
        self.font_opis = pygame.font.Font(None, 26)
        self.font_zegar = pygame.font.Font(None, 27)
        self.font_tytul = pygame.font.Font(None, 36)
        # wspolrzedne dotyczace przycisku "HOST"
        hb_x = WIDTH // 5
        hb_y = HEIGHT // 2.5
        hb_width = WIDTH//5
        hb_height = HEIGHT // 5
        # wspolrzedne dotyczace przycisku "JOIN"
        jb_x = WIDTH-hb_x
        jb_y = HEIGHT-hb_y
        jb_width = hb_width
        jb_height = hb_height
        self.host_button = Button(hb_x, hb_y, (hb_width), (hb_height), "red", "Host", lambda: manager.change(LanHost(manager)))
        self.join_button = Button(jb_x, jb_y, jb_width, jb_height, "blue", "Join", lambda: manager.change(LanJoin(manager)))
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import (
                MainMenu,
            )  # lokalnie - unika importu kołowego

            self.manager.change(MainMenu(self.manager))
            
            return

        self.host_button.handle_event(event)
        self.join_button.handle_event(event)
    def draw(self, screen):
        screen.fill("black")
        self.host_button.draw(screen)
        self.join_button.draw(screen)

