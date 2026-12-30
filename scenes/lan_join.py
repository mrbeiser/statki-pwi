import ipaddress
import threading

import pygame

from globalconfig import HEIGHT, WIDTH
from lan.client import start_client
from scenes.scene import Scene
from surfaces.button import Button


class LanJoin(Scene):
    """Zbiera adres hosta i uruchamia klienta LAN poza pętlą zdarzeń Pygame."""

    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.input_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 50, 500, 56)
        self.user_input = ""
        self.status = ""
        self.status_color = "white"
        self.client_thread: threading.Thread | None = None
        self.connect_button = Button(
            WIDTH // 2 - WIDTH // 10,
            HEIGHT // 2 + 40,
            WIDTH // 5,
            HEIGHT // 10,
            "blue",
            "Połącz",
            self.connect,
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                from scenes.lan_menu import LanMenu

                self.manager.change(LanMenu(self.manager))
                return
            if event.key == pygame.K_RETURN:
                self.connect()
            elif event.key == pygame.K_BACKSPACE:
                self.user_input = self.user_input[:-1]
                self.status = ""
            elif (event.unicode.isdigit() or event.key == pygame.K_PERIOD) and len(
                self.user_input
            ) < 15:
                self.user_input += event.unicode
                self.status = ""

        self.connect_button.handle_event(event)

    def connect(self) -> None:
        address = self.user_input.strip()
        try:
            # Nie uruchamiamy klienta, dopóki wpisany adres nie jest poprawnym IPv4.
            ipaddress.IPv4Address(address)
        except ipaddress.AddressValueError:
            self.status = "Wpisz poprawny adres IPv4, np. 192.168.1.10."
            self.status_color = "red"
            return

        if self.client_thread is not None and self.client_thread.is_alive():
            self.status = "Trwa próba połączenia."
            self.status_color = "white"
            return

        # Klient korzysta z konsoli, więc nie uruchamiamy go w pętli zdarzeń pygame.
        self.client_thread = threading.Thread(
            target=start_client, args=(address,), daemon=True
        )
        self.client_thread.start()
        self.manager.change(
            LanConnection(self.manager, address, self.client_thread, self)
        )

    def draw(self, screen):
        screen.fill("black")
        label = self.font.render("Adres IP hosta:", True, "white")
        screen.blit(label, label.get_rect(center=(WIDTH // 2, self.input_box.top - 30)))
        pygame.draw.rect(screen, "white", self.input_box, 2)

        shown_address = self.user_input or "np. 192.168.1.10"
        address_color = "white" if self.user_input else "gray"
        address = self.font.render(shown_address, True, address_color)
        screen.blit(
            address,
            address.get_rect(midleft=(self.input_box.left + 12, self.input_box.centery)),
        )
        self.connect_button.draw(screen)
        if self.status:
            message = self.font.render(self.status, True, self.status_color)
            screen.blit(
                message,
                message.get_rect(
                    center=(WIDTH // 2, self.connect_button.rect.bottom + 35)
                ),
            )


class LanConnection(Scene):
    """Ekran przejściowy pokazujący adres, z którym klient próbuje się połączyć."""

    def __init__(self, manager, address, client_thread, join_scene):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.note_font = pygame.font.Font(None, 30)
        self.address = address
        self.client_thread = client_thread
        self.join_scene = join_scene
        self.address_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 50, 500, 56)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.manager.change(self.join_scene)

    def draw(self, screen):
        screen.fill("black")
        title = self.font.render("Próba połączenia z:", True, "white")
        screen.blit(title, title.get_rect(center=(WIDTH // 2, self.address_box.top - 30)))
        pygame.draw.rect(screen, "white", self.address_box, 2)

        address = self.font.render(self.address, True, "white")
        screen.blit(address, address.get_rect(center=self.address_box.center))

        note = self.note_font.render(
            "Status połączenia pojawi się tutaj.", True, "white"
        )
        screen.blit(note, note.get_rect(center=(WIDTH // 2, self.address_box.bottom + 40)))

        back_hint = self.note_font.render("Esc - wróć", True, "white")
        screen.blit(back_hint, back_hint.get_rect(center=(WIDTH // 2, HEIGHT - 50)))
