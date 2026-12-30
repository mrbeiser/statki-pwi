import threading

import pygame

from globalconfig import HEIGHT, WIDTH
from lan.server import start_host, get_host_ip
from scenes.scene import Scene
from surfaces.button import Button


class LanHost(Scene):
    """Uruchamia serwer LAN i pokazuje jego adres pozostałym graczom."""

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
        self.lobby_button = Button(
            WIDTH // 2 - WIDTH // 10,
            HEIGHT // 2 + 95,
            WIDTH // 5,
            HEIGHT // 10,
            "blue",
            "Poczekalnia",
            lambda: manager.change(LanLobby(manager, self.host_ip, self)),
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))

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

        self.lobby_button.draw(screen)


class LanLobby(Scene):
    """Placeholder poczekalni; nie pokazuje jeszcze stanu graczy z serwera."""

    def __init__(self, manager, host_ip, host_scene):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.note_font = pygame.font.Font(None, 30)
        self.host_ip = host_ip
        self.host_scene = host_scene
        self.ip_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 50, 500, 56)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.manager.change(self.host_scene)

    def draw(self, screen):
        screen.fill("black")
        title = self.font.render("Poczekalnia LAN", True, "white")
        screen.blit(title, title.get_rect(center=(WIDTH // 2, self.ip_box.top - 30)))
        pygame.draw.rect(screen, "white", self.ip_box, 2)

        address = self.font.render(str(self.host_ip), True, "white")
        screen.blit(address, address.get_rect(center=self.ip_box.center))

        note = self.note_font.render(
            "Status graczy pojawi się tutaj.", True, "white"
        )
        screen.blit(note, note.get_rect(center=(WIDTH // 2, self.ip_box.bottom + 40)))

        back_hint = self.note_font.render("Esc - wróć", True, "white")
        screen.blit(back_hint, back_hint.get_rect(center=(WIDTH // 2, HEIGHT - 50)))

