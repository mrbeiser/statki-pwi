import pygame

from globalconfig import HEIGHT, WIDTH
from scenes.lan_host import LanHost
from scenes.lan_join import LanJoin
from scenes.scene import Scene
from surfaces.button import Button


BACKGROUND = (24, 30, 45)
TEXT_COLOR = (244, 246, 255)
SUBTITLE_COLOR = (170, 180, 202)


class LanMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.Font(None, 64)
        self.subtitle_font = pygame.font.Font(None, 30)
        self.button_font = pygame.font.Font(None, 46)

        button_width = 300
        button_height = 116
        button_gap = 80
        # Równe wymiary i wspólny poziom utrzymują oba wybory symetrycznie.
        first_button_x = (WIDTH - (2 * button_width + button_gap)) // 2
        button_y = (HEIGHT - button_height) // 2

        self.host_button = Button(
            first_button_x,
            button_y,
            button_width,
            button_height,
            (77, 116, 255),
            "Host",
            lambda: manager.change(LanHost(manager)),
            font=self.button_font,
            radius=16,
        )
        self.join_button = Button(
            first_button_x + button_width + button_gap,
            button_y,
            button_width,
            button_height,
            (191, 91, 143),
            "Join",
            lambda: manager.change(LanJoin(manager)),
            font=self.button_font,
            radius=16,
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))
            return

        self.host_button.handle_event(event)
        self.join_button.handle_event(event)

    def draw(self, screen):
        screen.fill(BACKGROUND)
        self.draw_text(screen, self.title_font, "GRA LAN", WIDTH // 2, HEIGHT // 4)
        self.draw_text(
            screen,
            self.subtitle_font,
            "Wybierz, czy chcesz hostować grę, czy do niej dołączyć",
            WIDTH // 2,
            HEIGHT // 4 + 56,
            SUBTITLE_COLOR,
        )
        self.host_button.draw(screen)
        self.join_button.draw(screen)
        self.draw_text(
            screen,
            self.subtitle_font,
            "Esc - powrót do menu",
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
