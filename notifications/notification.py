# System działania powiadomień

# Aby gdzieś wyświetlać powiadomienie trzeba: from notification import Notification, NotificationType
# Wtedy tworzymy sobie notification = Notification()
# Przykladowe powiadomienie :
# notification.show(
#                     NotificationType.SUCCESS,
#                     "Sukces!",
#                     "Statek został ustawiony."
#                 )
import pygame
from enum import Enum

class NotificationType(Enum):
    SUCCESS = 1
    WARNING = 2
    ERROR = 3

class Notification:
    def __init__(self):
        self.active = False
        self.notification_type = None

        self.title = ""
        self.message = ""
        
        # Tutaj mozemy zmieniac czcionke od tytulu i tresci
        self.title_font = pygame.font.SysFont("Arial", 22, bold=True)
        self.message_font = pygame.font.SysFont("Arial", 16)
        
        # Kolory tła do odpowiednich typów powiadomień
        self.colors = {
            NotificationType.SUCCESS: (130, 230, 150),
            NotificationType.WARNING: (255, 195, 90),
            NotificationType.ERROR: (255, 110, 125)
        }

        # Tutaj wielkosc okienka zmieniamy
        self.width = 400
        self.height = 90
        self.y = -self.height
        self.target_y = 20

        self.duration = 0
        self.elapsed_time = 0
        self.animation_duration = 0.3





    def show(self, notification_type, title, message, duration=3):
        self.notification_type = notification_type
        self.title = title
        self.message = message
        self.duration = duration

        self.elapsed_time = 0
        self.y = -self.height
        self.active = True
        
        
        

    def update(self, dt):
        if not self.active:
            return

        self.elapsed_time += dt

        # Wjazd
        if self.elapsed_time < self.animation_duration:
            progress = self.elapsed_time / self.animation_duration
            ease = 1 - (1 - progress) ** 3

            self.y = -self.height + (self.target_y + self.height) * ease

        # Wyświetlanie
        elif self.elapsed_time < self.animation_duration + self.duration:
            self.y = self.target_y

        # Wyjazd
        elif self.elapsed_time < self.duration + 2 * self.animation_duration:
            progress = (
                self.elapsed_time - self.duration - self.animation_duration
            ) / self.animation_duration

            ease = progress ** 3

            self.y = self.target_y - (self.target_y + self.height) * ease

        # Koniec powiadomienia
        else:
            self.active = False
            self.y = -self.height
            
            
            
            
    def draw(self, screen):
        if not self.active:
            return

        x = (screen.get_width() - self.width) // 2
        y = int(self.y)

        color = self.colors[self.notification_type]

        rect = pygame.Rect(x, y, self.width, self.height)

        
        pygame.draw.rect(screen, color, rect, border_radius=15)

        
        pygame.draw.rect(screen, (0, 0, 0), rect, width=3, border_radius=15)

        
        title_surface = self.title_font.render(self.title, True, (0, 0, 0))
        screen.blit(title_surface, (x + 20, y + 15))

        
        message_surface = self.message_font.render(self.message, True, (0, 0, 0))
        screen.blit(message_surface, (x + 20, y + 48))