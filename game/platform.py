"""
Static platforms (immovable blocks the player and enemies collide with).
"""
from __future__ import annotations

from dataclasses import dataclass

import pygame


@dataclass
class Platform:
    """A solid rectangle in world coordinates."""

    rect: pygame.Rect

    @classmethod
    def from_xywh(cls, x: float, y: float, w: float, h: float) -> "Platform":
        return cls(pygame.Rect(int(x), int(y), int(w), int(h)))
