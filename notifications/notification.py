# System działania powiadomień

# Aby gdzieś wyświetlać powiadomienie trzeba zaimportować
# from notifications.notification import Notification
# from globalconfig import NotificationType
# Wtedy tworzymy sobie notification = Notification()
# Przykladowe powiadomienie :
# notification.show(
#                     NotificationType.SUCCESS,
#                     "Sukces!",
#                     "Statek został ustawiony."
#                 )
import pygame
import globalconfig as config

class Notification:
    def __init__(self):
        self.active = False
        self.notification_type = None

        self.title = ""
        self.message = ""

        # Czcionki od tytułu i treści
        self.title_font = pygame.font.SysFont(config.NOTIFICATION_FONT, config.NOTIFICATION_TITLE_SIZE, bold=True)
        self.message_font = pygame.font.SysFont(config.NOTIFICATION_FONT, config.NOTIFICATION_MESSAGE_SIZE)

        # Wielkość i pozycja okienka
        self.width = config.NOTIFICATION_WIDTH
        self.height = config.NOTIFICATION_HEIGHT
        self.y = -self.height
        self.target_y = config.NOTIFICATION_MARGIN_TOP

        self.duration = config.NOTIFICATION_DURATION
        self.elapsed_time = 0
        self.animation_duration = config.NOTIFICATION_ANIMATION_DURATION

    def show(self, notification_type, title, message, duration=config.NOTIFICATION_DURATION):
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

        color = config.NOTIFICATION_COLORS[self.notification_type]

        rect = pygame.Rect(x, y, self.width, self.height)

        pygame.draw.rect(screen, color, rect, border_radius=config.NOTIFICATION_BORDER_RADIUS)

        pygame.draw.rect(screen, config.NOTIFICATION_BORDER_COLOR, rect,
                         width=config.NOTIFICATION_BORDER_WIDTH, border_radius=config.NOTIFICATION_BORDER_RADIUS)

        title_surface = self.title_font.render(self.title, True, config.NOTIFICATION_TEXT_COLOR)
        screen.blit(title_surface, (x + 20, y + 15))

        message_surface = self.message_font.render(self.message, True, config.NOTIFICATION_TEXT_COLOR)
        screen.blit(message_surface, (x + 20, y + 48))
