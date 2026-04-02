"""
Level definitions: platforms, coins, enemies, spawn, and goal.

Levels are plain dicts for beginner-friendly editing — tweak numbers and reload the game.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

import pygame

from enemy import Enemy
from platform import Platform


def _rect(d: Dict[str, int]) -> pygame.Rect:
    return pygame.Rect(d["x"], d["y"], d["w"], d["h"])


@dataclass
class LevelState:
    name: str
    world_w: int
    world_h: int
    spawn: tuple
    death_y: int
    goal: pygame.Rect
    platforms: List[Platform] = field(default_factory=list)
    solid_rects: List[pygame.Rect] = field(default_factory=list)
    coins: List[pygame.Rect] = field(default_factory=list)
    enemies: List[Enemy] = field(default_factory=list)


def build_level(spec: Dict[str, Any]) -> LevelState:
    plats = [Platform.from_xywh(p["x"], p["y"], p["w"], p["h"]) for p in spec["platforms"]]
    solids = [p.rect for p in plats]
    coins = [_rect(c) for c in spec.get("coins", [])]
    enemies = [
        Enemy(e["x"], e["y"], e.get("w", 36), e.get("h", 40))
        for e in spec.get("enemies", [])
    ]
    return LevelState(
        name=spec["name"],
        world_w=spec["world_w"],
        world_h=spec["world_h"],
        spawn=tuple(spec["spawn"]),
        death_y=spec["death_y"],
        goal=_rect(spec["goal"]),
        platforms=plats,
        solid_rects=solids,
        coins=coins,
        enemies=enemies,
    )


# --- Level data -----------------------------------------------------------------

LEVEL_1: Dict[str, Any] = {
    "name": "Sunrise Ridge",
    "world_w": 1800,
    "world_h": 900,
    "spawn": (80, 420),
    "death_y": 820,
    "goal": {"x": 1650, "y": 340, "w": 48, "h": 96},
    "platforms": [
        {"x": 0, "y": 520, "w": 600, "h": 400},
        {"x": 520, "y": 480, "w": 220, "h": 40},
        {"x": 820, "y": 400, "w": 180, "h": 40},
        {"x": 1080, "y": 320, "w": 200, "h": 40},
        {"x": 1320, "y": 440, "w": 500, "h": 480},
    ],
    "coins": [
        {"x": 560, "y": 430, "w": 28, "h": 28},
        {"x": 880, "y": 350, "w": 28, "h": 28},
        {"x": 1140, "y": 270, "w": 28, "h": 28},
    ],
    "enemies": [
        {"x": 600, "y": 440, "w": 36, "h": 40},
        {"x": 1220, "y": 280, "w": 36, "h": 40},
    ],
}

LEVEL_2: Dict[str, Any] = {
    "name": "Twilight Steps",
    "world_w": 2200,
    "world_h": 1000,
    "spawn": (60, 200),
    "death_y": 920,
    "goal": {"x": 2080, "y": 260, "w": 48, "h": 96},
    "platforms": [
        {"x": 0, "y": 280, "w": 320, "h": 60},
        {"x": 380, "y": 360, "w": 200, "h": 40},
        {"x": 640, "y": 300, "w": 160, "h": 40},
        {"x": 860, "y": 420, "w": 240, "h": 40},
        {"x": 1140, "y": 340, "w": 200, "h": 40},
        {"x": 1400, "y": 260, "w": 180, "h": 40},
        {"x": 1620, "y": 360, "w": 580, "h": 640},
    ],
    "coins": [
        {"x": 440, "y": 310, "w": 28, "h": 28},
        {"x": 700, "y": 250, "w": 28, "h": 28},
        {"x": 940, "y": 370, "w": 28, "h": 28},
        {"x": 1460, "y": 210, "w": 28, "h": 28},
    ],
    "enemies": [
        {"x": 900, "y": 380, "w": 36, "h": 40},
        {"x": 1500, "y": 220, "w": 36, "h": 40},
    ],
}


ALL_LEVELS = [LEVEL_1, LEVEL_2]
