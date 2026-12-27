import pygame
from scenes.scene import Scene
# from scenes.lan_host import LanHost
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

        hb_x = WIDTH // 3 
        hb_y = HEIGHT // 2
        hb_width = WIDTH//5
        hb_height = HEIGHT // 5
        self.host_button = Button(hb_x, hb_y, (hb_width), (hb_height), "red", "Host")#, lambda: manager.change(LanHost(manager)))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import (
                MainMenu,
            )  # lokalnie - unika importu kołowego

            self.manager.change(MainMenu(self.manager))
            
            return

        self.host_button.handle_event(event)
    def draw(self, screen):
        screen.fill("black")
        self.host_button.draw(screen)

