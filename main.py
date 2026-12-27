import pygame
from globalconfig import WIDTH, HEIGHT
from notifications.notification import Notification


class SceneManager:
    def __init__(self):
        self.scene = None
        self.running = True
        self.notification = Notification()

    def change(self, new_scene):
        self.scene = new_scene

    def quit(self):
        self.running = False


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Statki")
clock = pygame.time.Clock()

from scenes.mainmenu import MainMenu
manager = SceneManager()
manager.change(MainMenu(manager))

while manager.running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            manager.quit()
        manager.scene.handle_event(event)

    manager.scene.update(dt)
    manager.notification.update(dt)

    manager.scene.draw(screen)
    manager.notification.draw(screen)
    pygame.display.flip()

pygame.quit()
