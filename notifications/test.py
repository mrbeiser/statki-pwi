# python -m notifications.test
# Kliknij 1, 2 lub 3, żeby sprawdzić powiadomienia.

import pygame
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from notifications.notification import Notification

pygame.init()

screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Test powiadomień")
clock = pygame.time.Clock()

running = True
notification = Notification()


while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                notification.success("Sukces!", "Statek został ustawiony.")

            elif event.key == pygame.K_2:
                notification.warning("Uwaga!", "Pozostało 10 sekund na ruch.")

            elif event.key == pygame.K_3:
                notification.error("Błąd!", "Statki nie mogą się stykać.")

    screen.fill((255, 192, 203))

    notification.update(dt)
    notification.draw(screen)

    pygame.display.flip()

pygame.quit()
