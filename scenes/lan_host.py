import threading

import pygame

from globalconfig import HEIGHT, WIDTH
from lan.server import start_host, get_host_ip
from scenes.scene import Scene
from surfaces.button import Button


# Uruchamia serwer LAN i pokazuje jego adres pozostałym graczom.
class LanHost(Scene):

    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.note_font = pygame.font.Font(None, 30)
        self.host_ip = get_host_ip()
        self.ip_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 50, 500, 56)
        self.is_game_ready = False
        # Serwer działa w tle, aby jego pętla sieciowa nie blokowała zdarzeń Pygame.
        self._server_thread = threading.Thread(target=start_host, daemon=True)
        self._server_thread.start()
        self.play_button = Button(
            WIDTH // 2 - WIDTH // 10,
            HEIGHT // 2 + 95,
            WIDTH // 5,
            HEIGHT // 10,
            "blue",
            "Zagraj jako host",
            self.join_as_host,
        )

    def join_as_host(self):
        """Host łączy się z własnym serwerem jako jeden z dwóch zwykłych graczy."""
        from scenes.game_client import GameClient

        # Serwer działa na tym samym komputerze, więc host używa adresu loopback.
        self.manager.change(GameClient(self.manager, "127.0.0.1"))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))
            return

        self.play_button.handle_event(event)

    def draw(self, screen):
        screen.fill("black")
        label = self.font.render("Adres IP hosta:", True, "white")
        screen.blit(label, label.get_rect(center=(WIDTH // 2, self.ip_box.top - 30)))
        pygame.draw.rect(screen, "white", self.ip_box, 2)

        address = self.font.render(str(self.host_ip), True, "white")
        screen.blit(address, address.get_rect(center=self.ip_box.center))

        note = self.note_font.render(
            "Podaj ten adres graczom dołączającym do gry.", True, "white"
        )
        screen.blit(note, note.get_rect(center=(WIDTH // 2, self.ip_box.bottom + 35)))

        self.play_button.draw(screen)

