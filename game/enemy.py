"""
Simple patrol enemy: walks back and forth, reverses when hitting a wall or platform edge.
"""
from __future__ import annotations

from typing import List

import pygame

from physics import move_and_collide_x, move_and_collide_y

PATROL_SPEED = 100.0


class Enemy:
    def __init__(self, x: float, y: float, w: int, h: int) -> None:
        self.rect = pygame.Rect(int(x), int(y), w, h)
        self.vel_x = PATROL_SPEED
        self.vel_y = 0.0
        self.alive = True
        self.gravity = 2200.0

    def update(self, dt: float, solids: List[pygame.Rect]) -> None:
        if not self.alive:
            return

        self.vel_y = min(self.vel_y + self.gravity * dt, 900.0)

        prev_x = self.rect.x
        _, hit_x = move_and_collide_x(self.rect, self.vel_x * dt, solids)
        if hit_x:
            self.vel_x *= -1.0

        new_vy, on_ground, _ = move_and_collide_y(self.rect, self.vel_y * dt, solids)
        self.vel_y = new_vy

        # If we walk off a ledge, turn around (probe just ahead and below feet)
        if on_ground:
            probe = pygame.Rect(
                self.rect.centerx + (20 if self.vel_x > 0 else -20),
                self.rect.bottom + 1,
                4,
                8,
            )
            supported = any(probe.colliderect(p) for p in solids)
            if not supported:
                self.vel_x *= -1.0
                # Nudge back if we partially stepped off
                self.rect.x = prev_x
