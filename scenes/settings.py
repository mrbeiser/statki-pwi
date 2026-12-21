from scenes.scene import Scene
from globalconfig import *

class SettingsMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        # TODO: ustawienie dźwięku oczywiście kiedy będą efekty dźwiękowe
        self.buttons = []

    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)

    def draw(self, screen):
        screen.fill("black")
        for b in self.buttons:
            b.draw(screen)