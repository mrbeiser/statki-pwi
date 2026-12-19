import pygame
from scenes.scene import Scene
from surfaces.button import Button
from globalconfig import *

class MainMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        from scenes.settings import SettingsMenu
        self.buttons = [
            Button(100, 100, WIDTH / 5, HEIGHT / 5, "blue", "test", lambda: manager.change(SettingsMenu(manager))),
            Button(500, 100, WIDTH / 5, HEIGHT / 5, "red", "Wyjście", lambda: manager.quit()),
        ]
    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)
    def draw(self, screen):
        screen.fill("black")
        for b in self.buttons:
            b.draw(screen)

