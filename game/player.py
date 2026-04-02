"""
Player sprite: reads input, applies gravity, and uses physics helpers for AABB resolution.
"""
from __future__ import annotations

from typing import List

import pygame

from constants import (
    GRAVITY,
    JUMP_STRENGTH,
    KEY_JUMP,
    KEY_LEFT,
    KEY_RIGHT,
    MAX_FALL_SPEED,
    MOVE_SPEED,
    PLAYER_HEIGHT,
    PLAYER_WIDTH,
)
from physics import move_and_collide_x, move_and_collide_y


class Player:
    def __init__(self, x: float, y: float) -> None:
        self.rect = pygame.Rect(int(x), int(y), PLAYER_WIDTH, PLAYER_HEIGHT)
        self.vel_x = 0.0
        self.vel_y = 0.0
        self.on_ground = False
        # Simple animation phase for a subtle squash (bonus polish, no image assets)
        self.anim_t = 0.0

    def reset(self, x: float, y: float) -> None:
        self.rect.topleft = (int(x), int(y))
        self.vel_x = 0.0
        self.vel_y = 0.0
        self.on_ground = False

    def _keys_pressed(self, keys: pygame.key.ScancodeWrapper) -> None:
        """Horizontal intent from arrow keys or A/D."""
        move = 0.0
        if any(keys[k] for k in KEY_LEFT):
            move -= 1.0
        if any(keys[k] for k in KEY_RIGHT):
            move += 1.0
        self.vel_x = move * MOVE_SPEED

        # Jump only when grounded (classic platformer coyote time could be added later)
        if any(keys[k] for k in KEY_JUMP) and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False

    def update(self, dt: float, keys: pygame.key.ScancodeWrapper, solid_rects: List[pygame.Rect]) -> None:
        self._keys_pressed(keys)

        # Gravity increases downward velocity each frame
        self.vel_y = min(self.vel_y + GRAVITY * dt, MAX_FALL_SPEED)

        # Integrate horizontal movement, then vertical (separated AABB resolution)
        _, _ = move_and_collide_x(self.rect, self.vel_x * dt, solid_rects)

        new_vy, grounded, _ = move_and_collide_y(self.rect, self.vel_y * dt, solid_rects)
        self.vel_y = new_vy
        self.on_ground = grounded

        self.anim_t += dt * (12.0 if abs(self.vel_x) > 10 else 4.0)
