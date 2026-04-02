"""
Physics helpers: AABB (axis-aligned bounding box) collision and separation.

We resolve movement on the X axis first, then Y. That way, landing on a platform
clears vertical velocity and sets "on_ground", and wall slides work naturally.
"""
from __future__ import annotations

from typing import List, Tuple

import pygame


def rects_overlap(a: pygame.Rect, b: pygame.Rect) -> bool:
    """True if two axis-aligned rectangles intersect."""
    return a.colliderect(b)


def move_and_collide_x(
    body: pygame.Rect,
    velocity_x: float,
    solids: List[pygame.Rect],
) -> Tuple[float, List[pygame.Rect]]:
    """
    Move `body` horizontally by velocity_x (truncated to int pixels this frame).
    Returns (remaining_velocity_x or 0 after hit, list of rects we touched).
    """
    body.x += int(round(velocity_x))
    touched: List[pygame.Rect] = []
    for plat in solids:
        if not body.colliderect(plat):
            continue
        touched.append(plat)
        if velocity_x > 0:
            body.right = min(body.right, plat.left)
        elif velocity_x < 0:
            body.left = max(body.left, plat.right)
    return (0.0 if touched else velocity_x, touched)


def move_and_collide_y(
    body: pygame.Rect,
    velocity_y: float,
    solids: List[pygame.Rect],
) -> Tuple[float, bool, List[pygame.Rect]]:
    """
    Move `body` vertically by velocity_y.

    Returns:
      - adjusted_velocity_y (0 if landed or bonked head)
      - on_ground: True if we landed on top of a platform
      - touched: platforms involved in collision
    """
    body.y += int(round(velocity_y))
    on_ground = False
    touched: List[pygame.Rect] = []
    for plat in solids:
        if not body.colliderect(plat):
            continue
        touched.append(plat)
        if velocity_y > 0:
            # Falling: land on top
            body.bottom = min(body.bottom, plat.top)
            on_ground = True
        elif velocity_y < 0:
            # Jumping up: hit ceiling
            body.top = max(body.top, plat.bottom)
    new_vy = 0.0 if touched else velocity_y
    return new_vy, on_ground, touched
