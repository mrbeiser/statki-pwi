import pygame

from globalconfig import HEIGHT, WIDTH
from scenes.lan_host import LanHost
from scenes.lan_join import LanJoin
from scenes.scene import Scene
from surfaces.button import Button


class LanMenu(Scene):
    """Ekran wyboru między uruchomieniem hosta a dołączeniem do istniejącej gry."""

    def __init__(self, manager):
        super().__init__(manager)
        button_width = WIDTH / 5
        button_height = HEIGHT / 5
        button_gap = WIDTH / 15
        first_button_x = (WIDTH - (2 * button_width + button_gap)) / 2
        button_y = HEIGHT / 2 - button_height / 2

        self.host_button = Button(
            first_button_x,
            button_y,
            button_width,
            button_height,
            "blue",
            "Host",
            lambda: manager.change(LanHost(manager)),
        )
        self.join_button = Button(
            first_button_x + button_width + button_gap,
            button_y,
            button_width,
            button_height,
            "blue",
            "Join",
            lambda: manager.change(LanJoin(manager)),
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))
            return

        self.host_button.handle_event(event)
        self.join_button.handle_event(event)

    def draw(self, screen):
        screen.fill("black")
        self.host_button.draw(screen)
        self.join_button.draw(screen)
