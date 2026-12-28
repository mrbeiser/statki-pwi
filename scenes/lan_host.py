import threading
import pygame
from scenes.scene import Scene
from lan.server import start_host, get_host_ip
from globalconfig import (
        WIDTH, HEIGHT,
)
class LanHost(Scene): # zmien tak zeby byl serwer
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.font_opis = pygame.font.Font(None, 26)
        self.font_zegar = pygame.font.Font(None, 27)
        self.font_tytul = pygame.font.Font(None, 36)
        self.text_color = (255, 255, 255)
        self.host_ip = get_host_ip()
        self.is_game_ready = False
        self._server_thread = threading.Thread(target=start_host, daemon=True)
        self._server_thread.start()
        

        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import (
                MainMenu,
            )  # lokalnie - unika importu kołowego
            self.manager.change(MainMenu(self.manager))
            
            return

    def draw(self, screen):
        screen.fill("black")
        self.text(screen,self.font, f"Your host ip is {self.host_ip}", WIDTH//4, HEIGHT//4, True, False)
    def text(self, screen, font, text, x, y, is_centered=False, right_aligned=False):
        text_rect = font.render(text, True, self.text_color)
        if is_centered:
            x -= text_rect.get_width() // 2
        if right_aligned:
            x -= text_rect.get_width()
        screen.blit(text_rect, (x, y))

