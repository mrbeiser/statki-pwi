import ipaddress
import threading

import pygame

from globalconfig import HEIGHT, WIDTH
from lan.client import start_client
from scenes.scene import Scene
from surfaces.button import Button


BACKGROUND = (24, 30, 45)
PANEL = (36, 44, 64)
TEXT_COLOR = (244, 246, 255)
SUBTITLE_COLOR = (170, 180, 202)
ACCENT = (112, 142, 255)
ERROR_COLOR = (255, 135, 145)


class LanJoin(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 56)
        self.body_font = pygame.font.Font(None, 29)
        self.input_font = pygame.font.Font(None, 38)
        self.input_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 42, 500, 68)
        self.user_input = ""
        self.status = ""
        self.status_color = SUBTITLE_COLOR
        self.client_thread: threading.Thread | None = None
        self.connect_button = Button(
            WIDTH // 2 - 125,
            HEIGHT // 2 + 66,
            250,
            64,
            ACCENT,
            "Połącz",
            self.connect,
            font=self.body_font,
            radius=12,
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
            ipaddress.IPv4Address(address)
        except ipaddress.AddressValueError:
            self.status = "Wpisz poprawny adres IPv4, np. 192.168.1.10."
            self.status_color = ERROR_COLOR
            return

        if self.client_thread is not None and self.client_thread.is_alive():
            self.status = "Klient jest już uruchomiony."
            self.status_color = ERROR_COLOR
            return

        # Klient korzysta z konsoli, więc nie uruchamiamy go w pętli zdarzeń pygame.
        self.client_thread = threading.Thread(
            target=start_client, args=(address,), daemon=True
        )
        self.client_thread.start()
        self.status = f"Uruchomiono klienta dla {address}."
        self.status_color = SUBTITLE_COLOR

    def draw(self, screen):
        screen.fill(BACKGROUND)
        self.draw_text(screen, self.title_font, "DOŁĄCZ DO GRY", WIDTH // 2, HEIGHT // 4)
        self.draw_text(
            screen,
            self.body_font,
            "Wpisz lokalny adres IPv4 hosta",
            WIDTH // 2,
            HEIGHT // 4 + 50,
            SUBTITLE_COLOR,
        )

        panel = pygame.Rect(WIDTH // 2 - 310, HEIGHT // 2 - 118, 620, 280)
        pygame.draw.rect(screen, PANEL, panel, border_radius=18)
        self.draw_text(
            screen, self.body_font, "ADRES IP HOSTA", WIDTH // 2, panel.y + 32, SUBTITLE_COLOR
        )
        pygame.draw.rect(screen, (17, 23, 38), self.input_box, border_radius=10)
        pygame.draw.rect(screen, ACCENT, self.input_box, 2, border_radius=10)

        shown_address = self.user_input or "np. 192.168.1.10"
        address_color = TEXT_COLOR if self.user_input else SUBTITLE_COLOR
        address = self.input_font.render(shown_address, True, address_color)
        screen.blit(address, address.get_rect(center=self.input_box.center))

        self.connect_button.draw(screen)
        if self.status:
            self.draw_text(
                screen,
                self.body_font,
                self.status,
                WIDTH // 2,
                panel.bottom + 42,
                self.status_color,
            )
        self.draw_text(
            screen,
            self.body_font,
            "Enter - połącz  |  Esc - powrót",
            WIDTH // 2,
            HEIGHT - 54,
            SUBTITLE_COLOR,
        )

    @staticmethod
    def draw_text(
        screen: pygame.Surface,
        font: pygame.font.Font,
        text: str,
        center_x: int,
        y: int,
        color: tuple[int, int, int] = TEXT_COLOR,
    ) -> None:
        image = font.render(text, True, color)
        screen.blit(image, image.get_rect(center=(center_x, y)))
