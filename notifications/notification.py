# System działania powiadomień
# Jak coś trochę wspomagałem się z ai przy niektórych rzeczach typu wygląd i błędy XD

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
        self.title_font.align = pygame.FONT_CENTER
        self.message_font.align = pygame.FONT_CENTER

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
        self.prepare_window()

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

    def prepare_window(self):
        color = config.NOTIFICATION_COLORS[self.notification_type]
        text_color = config.NOTIFICATION_TEXT_COLOR
        max_width = self.width - 2 * config.NOTIFICATION_PADDING_X

        title = self.title_font.render(self.title, True, text_color, wraplength=max_width)
        message = self.message_font.render(self.message, True, text_color, wraplength=max_width)

        gap = config.NOTIFICATION_TEXT_GAP
        text_height = title.get_height() + gap + message.get_height()
        height = max(config.NOTIFICATION_HEIGHT, text_height + 2 * config.NOTIFICATION_PADDING_Y)
        self.height = height + config.NOTIFICATION_SHADOW
        self.window = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        rect = pygame.Rect(0, 0, self.width, height)
        radius = config.NOTIFICATION_BORDER_RADIUS
        shadow = rect.move(0, config.NOTIFICATION_SHADOW)
        pygame.draw.rect(self.window, config.NOTIFICATION_SHADOW_COLOR, shadow, border_radius=radius)
        pygame.draw.rect(self.window, color, rect, border_radius=radius)
        pygame.draw.rect(self.window, config.NOTIFICATION_BORDER_COLOR, rect,
                         width=config.NOTIFICATION_BORDER_WIDTH, border_radius=radius)

        x = rect.centerx
        top = (height - text_height) // 2
        self.window.blit(title, title.get_rect(midtop=(x, top)))
        self.window.blit(message, message.get_rect(midbottom=(x, top + text_height)))

        # Separacja tytułu od treści, ta linia z gwiazdką 
        y = top + title.get_height() + gap // 2
        line_color = pygame.Color(color).lerp(text_color, 0.45)
        length = self.width // 3
        pygame.draw.line(self.window, line_color, (x - length, y), (x - 12, y))
        pygame.draw.line(self.window, line_color, (x + 12, y), (x + length, y))
        pygame.draw.polygon(self.window, text_color, [
            (x, y - 5), (x + 2, y - 2), (x + 6, y), (x + 2, y + 2),
            (x, y + 5), (x - 2, y + 2), (x - 6, y), (x - 2, y - 2)
        ])

    def draw(self, screen):
        if not self.active:
            return

        x = (screen.get_width() - self.width) // 2
        screen.blit(self.window, (x, round(self.y)))
