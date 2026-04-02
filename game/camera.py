"""
Camera that follows the player and clamps to level bounds so we do not show empty void.
"""
from __future__ import annotations

import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH


class Camera:
    def __init__(self) -> None:
        self.offset_x = 0.0
        self.offset_y = 0.0
        # Smooth follow (lerp factor per frame at ~60 FPS)
        self.smooth = 8.0

    def update(self, target_rect: pygame.Rect, level_width: int, level_height: int) -> None:
        """Center on target, clamp so the view stays inside the level rectangle."""
        desired_x = target_rect.centerx - SCREEN_WIDTH // 2
        desired_y = target_rect.centery - SCREEN_HEIGHT // 2

        max_x = max(0, level_width - SCREEN_WIDTH)
        max_y = max(0, level_height - SCREEN_HEIGHT)

        desired_x = max(0.0, min(float(desired_x), float(max_x)))
        desired_y = max(0.0, min(float(desired_y), float(max_y)))

        # Smoothly interpolate current offset toward desired
        ax = 1.0 - pow(0.5, self.smooth / 60.0)
        self.offset_x += (desired_x - self.offset_x) * ax
        self.offset_y += (desired_y - self.offset_y) * ax

    def apply(self, rect: pygame.Rect) -> pygame.Rect:
        """Translate a world-space rect to screen space for drawing."""
        return rect.move(-int(self.offset_x), -int(self.offset_y))
