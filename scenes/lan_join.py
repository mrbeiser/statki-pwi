import ipaddress

import pygame

from globalconfig import HEIGHT, WIDTH
from scenes.game_client import GameClient
from scenes.scene import Scene
from surfaces.button import Button


# Zbiera adres hosta i uruchamia klienta LAN poza pętlą zdarzeń Pygame.
class LanJoin(Scene):

    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.Font(None, 40)
        self.input_box = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 - 50, 500, 56)
        self.user_input = ""
        self.status = ""
        self.status_color = "white"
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

        self.manager.change(GameClient(self.manager, address))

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
