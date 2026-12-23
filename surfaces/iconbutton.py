from collections.abc import Callable

import pygame
from pygame.event import Event


class IconButton:
    def __init__(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        color: str,
        image: str,
        on_click: Callable[[], None] | None = None,
        on_hover: Callable[[], None] | None = None,
        on_leave: Callable[[], None] | None = None,
    ) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.on_click = on_click
        self.hovered = False
        self.on_hover = on_hover
        self.on_leave = on_leave
        self.image = image
        if image:
            size = (self.rect.width, self.rect.height)
            self.icon = pygame.image.load_sized_svg(image, size).convert_alpha()

    def draw(self, surface: pygame.Surface) -> None:
        color = (
            pygame.Color(self.color).lerp("white", 0.25) if self.hovered else self.color
        )
        pygame.draw.rect(surface, color, self.rect, border_radius=100)
        if self.image:
            surface.blit(self.icon, self.icon.get_rect(center=self.rect.center))

    def handle_event(self, event: Event) -> None:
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
