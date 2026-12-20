import pygame
from scenes.scene import Scene
from surfaces.button import Button
from surfaces.iconbutton import IconButton
from globalconfig import *

class MainMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        from scenes.settings import SettingsMenu
        self.buttons = [
            Button((WIDTH / 6), (HEIGHT / 2 - HEIGHT/5/2), (WIDTH/5), (HEIGHT / 5), "blue", "Lan", lambda: manager.change(SettingsMenu(manager))),
            Button((WIDTH / 6 + WIDTH / 6 + WIDTH / 15), (HEIGHT / 2 - HEIGHT / 5 / 2), (WIDTH / 5), (HEIGHT / 5), "blue", "Bot",
                   lambda: manager.change(SettingsMenu(manager))),
            Button((WIDTH / 6 + 2*(WIDTH / 6 + WIDTH / 15)), (HEIGHT / 2 - HEIGHT/5/2), WIDTH / 5, HEIGHT / 5, "red", "Wyjście", lambda: manager.quit()),
            IconButton((WIDTH - WIDTH/10), 10, WIDTH/10,WIDTH/10, "black", 'assets/settings-gear.svg')
        ]
    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)
    def draw(self, screen):
        screen.fill("black")
        for b in self.buttons:
            b.draw(screen)

