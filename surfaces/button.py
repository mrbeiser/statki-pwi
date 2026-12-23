import pygame


class Button:
    def __init__(
        self,
        x,
        y,
        width,
        height,
        color,
        text="",
        on_click=None,
        font=None,
        radius=5,
        on_hover=None,
        on_leave=None,
    ):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.font = font or pygame.font.SysFont("Arial", 40)
        self.text_surface = self.font.render(text, True, "white") if text else None
        self.on_click = on_click
        self.radius = radius
        self.hovered = False
        self.on_hover = on_hover
        self.on_leave = on_leave

    def draw(self, surface):
        color = (
            pygame.Color(self.color).lerp("white", 0.25) if self.hovered else self.color
        )
        pygame.draw.rect(surface, color, self.rect, border_radius=self.radius)
        if self.text_surface:
            text_rect = self.text_surface.get_rect(center=self.rect.center)
            surface.blit(self.text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            inside = self.rect.collidepoint(event.pos)
            if inside and not self.hovered:
                self.hovered = True
                if self.on_hover:
                    self.on_hover()
            if not inside and self.hovered:
                self.hovered = False
                if self.on_leave:
                    self.on_leave()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.on_click:
                self.on_click()
