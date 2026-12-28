import threading
import pygame
from scenes.scene import Scene
class GameClient(Scene): # okno ktore widzi uzytkownik po kliklnieciu join w lan_menu
    def __init__(self, manager, thread):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.font_opis = pygame.font.Font(None, 26)
        self.font_zegar = pygame.font.Font(None, 27)
        self.font_tytul = pygame.font.Font(None, 36)
        self.text_color = (255, 255, 255)
        self._client_thread = thread
        # pole na wpisanie ip
        self.box = pygame.Rect(50, 70, 400, 45)
        self.user_input = ""
        self.saved_ip = ""
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import (
                MainMenu,
            )  # lokalnie - unika importu kołowego
            self.manager.change(MainMenu(self.manager))
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.saved_ip = self.user_input
            self.user_input = ""
            self._client_thread = threading.Thread(target=start_client, args=(self.saved_ip,), daemon=True)
            self._client_thread.start()
            self.manager.change(GameClient(self.manager))
            # Optional: pass to manager / switch scene
            # self.manager.on_text_submitted(self.saved_input)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
            self.user_input = self.user_input[:-1]
        elif event.type == pygame.KEYDOWN and (event.unicode.isdigit() or event.key == pygame.K_PERIOD):
            self.user_input += event.unicode

    def draw(self, screen):
        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, (60, 60, 60), self.box)
        pygame.draw.rect(screen, (180, 180, 180), self.box, 2)
        text_surf = self.font.render(self.user_input, True, (255, 255, 255))
        screen.blit(text_surf, (self.box.x + 10, self.box.y + 10))
    def text(self, screen, font, text, x, y, is_centered=False, right_aligned=False):
        text_rect = font.render(text, True, self.text_color)
        if is_centered:
            x -= text_rect.get_width() // 2
        if right_aligned:
            x -= text_rect.get_width()
        screen.blit(text_rect, (x, y))


