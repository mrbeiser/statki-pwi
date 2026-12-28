import pygame
from scenes.scene import Scene
from surfaces.button import Button
from surfaces.iconbutton import IconButton
from globalconfig import *

class MainMenu(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        from scenes.settings import SettingsMenu
        from scenes.lan_menu import LanMenu
        from scenes.game import GameScene
        buttonpos = WIDTH / 6
        padd = WIDTH/15
        self.buttons = [
            Button(buttonpos, (HEIGHT / 2 - HEIGHT/5/2), (WIDTH/5), (HEIGHT / 5), "blue", "Lan", lambda: manager.change(LanMenu(manager))),
            Button(buttonpos, (HEIGHT / 2 - HEIGHT/5 - HEIGHT/8), (WIDTH/5), (HEIGHT / 5), "blue", "Gra", lambda: manager.change(GameScene(manager))),
            Button((2*buttonpos+padd), (HEIGHT / 2 - HEIGHT / 5 / 2), (WIDTH / 5), (HEIGHT / 5), "blue", "Bot",
                   lambda: manager.change(GameScene(manager))),
            Button((3*buttonpos+2*padd), (HEIGHT / 2 - HEIGHT/5/2), WIDTH / 5, HEIGHT / 5, "red", "Wyjście", lambda: manager.quit()),
            IconButton((WIDTH - WIDTH/10), 10, WIDTH/10,WIDTH/10, "black", 'assets/settings-gear.svg', on_click=lambda: manager.change(SettingsMenu(manager))),
        ]
    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)
    def draw(self, screen):
        screen.fill("black")
        for b in self.buttons:
            b.draw(screen)
