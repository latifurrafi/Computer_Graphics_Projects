"""
Entry point: pygame init, main loop (input → update → draw), and game rules.

The classic game loop:
  1. Process events (quit, keyboard).
  2. Update simulation with delta-time for frame-rate independence.
  3. Clear screen, draw world in camera space, flip display.

Run from project root:  python main.py
Or:  python -m game.main  from parent (if package); we use direct run from game/.
"""
from __future__ import annotations

import math
import sys
from typing import List

import pygame

from camera import Camera
from constants import (
    COLOR_BG,
    COLOR_COIN,
    COLOR_ENEMY,
    COLOR_GOAL,
    COLOR_PLATFORM,
    COLOR_PLATFORM_TOP,
    COLOR_PLAYER,
    COLOR_TEXT,
    DEATH_MARGIN_BELOW_SCREEN,
    FPS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from level import ALL_LEVELS, LevelState, build_level
from player import Player


def draw_platform(surface: pygame.Surface, cam, plat_rect: pygame.Rect) -> None:
    s = cam.apply(plat_rect)
    pygame.draw.rect(surface, COLOR_PLATFORM, s)
    top = pygame.Rect(s.x, s.y, s.w, 6)
    pygame.draw.rect(surface, COLOR_PLATFORM_TOP, top)


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Mini Platformer — Computer Graphics Project")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Segoe UI, Liberation Sans, Arial", 22)
    font_small = pygame.font.SysFont("Segoe UI, Liberation Sans, Arial", 16)

    # Optional mixer (no external sound files — avoids asset bundling for class use)
    try:
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        _sound_ok = True
    except pygame.error:
        _sound_ok = False

    def beep_short() -> None:
        if not _sound_ok:
            return
        try:
            import numpy as np
        except ImportError:
            return
        try:
            # Tiny coin pickup: short tone (numpy builds PCM samples for pygame.sndarray)
            duration = 0.08
            sample_rate = 44100
            t = np.linspace(0, duration, int(sample_rate * duration), dtype=np.float32)
            wave = (np.sin(2 * np.pi * 660 * t) * 8000 * (1 - t / duration)).astype(np.int16)
            stereo = np.column_stack((wave, wave))
            snd = pygame.sndarray.make_sound(stereo)
            snd.play()
        except (pygame.error, ValueError, TypeError):
            pass

    level_index = 0
    level: LevelState = build_level(ALL_LEVELS[level_index])
    player = Player(*level.spawn)
    camera = Camera()
    score = 0
    coins_remaining: List[pygame.Rect] = [r.copy() for r in level.coins]
    game_over_win = False

    def load_level(idx: int) -> None:
        nonlocal level, player, camera, coins_remaining, game_over_win
        level = build_level(ALL_LEVELS[idx])
        player.reset(*level.spawn)
        camera.offset_x = 0.0
        camera.offset_y = 0.0
        coins_remaining = [r.copy() for r in level.coins]
        game_over_win = False

    def reset_current_level(keep_score: bool = True) -> None:
        """Respawn player, refresh coins/enemies from data, clear win overlay."""
        nonlocal level, player, coins_remaining, game_over_win, score
        level = build_level(ALL_LEVELS[level_index])
        player = Player(*level.spawn)
        coins_remaining = [r.copy() for r in level.coins]
        game_over_win = False
        if not keep_score:
            score = 0

    def full_run_restart() -> None:
        """After win screen: return to the first level with score reset."""
        nonlocal level_index, score  # level_index is the current stage (0-based)
        level_index = 0
        score = 0
        load_level(0)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_r:
                    if game_over_win:
                        full_run_restart()
                    else:
                        reset_current_level(keep_score=True)

        if not game_over_win:
            player.update(dt, keys, level.solid_rects)

            # Death plane (fall off world)
            if player.rect.top > level.death_y + DEATH_MARGIN_BELOW_SCREEN:
                reset_current_level(keep_score=True)
                score = max(0, score - 5)  # small penalty — remove line if you want no penalty

            # Enemies
            for en in level.enemies:
                en.update(dt, level.solid_rects)
                if en.alive and player.rect.colliderect(en.rect):
                    # Touch enemy: lose points and respawn at start (simple rule)
                    score = max(0, score - 15)
                    player.reset(*level.spawn)
                    player.vel_x = 0.0
                    player.vel_y = 0.0

            # Coins
            for c in coins_remaining[:]:
                if player.rect.colliderect(c):
                    coins_remaining.remove(c)
                    score += 10
                    beep_short()

            # Goal — advance level or win
            if player.rect.colliderect(level.goal):
                if level_index + 1 < len(ALL_LEVELS):
                    level_index += 1
                    load_level(level_index)
                else:
                    game_over_win = True

        camera.update(player.rect, level.world_w, level.world_h)

        # ---- Render ------------------------------------------------------------
        screen.fill(COLOR_BG)

        for p in level.platforms:
            draw_platform(screen, camera, p.rect)

        for c in coins_remaining:
            pygame.draw.ellipse(screen, COLOR_COIN, camera.apply(c))

        for en in level.enemies:
            if en.alive:
                pygame.draw.rect(screen, COLOR_ENEMY, camera.apply(en.rect))

        pygame.draw.rect(screen, COLOR_GOAL, camera.apply(level.goal))

        # Player with simple "bounce" animation scale
        pr = player.rect.copy()
        bounce = abs(math.sin(player.anim_t * 3.0)) * 0.08
        draw_r = camera.apply(pr)
        draw_r.inflate_ip(0, int(bounce * 4))
        pygame.draw.rect(screen, COLOR_PLAYER, draw_r, border_radius=6)

        hud = f"Score: {score}   Level {level_index + 1}/{len(ALL_LEVELS)} — {level.name}"
        screen.blit(font.render(hud, True, COLOR_TEXT), (16, 12))
        screen.blit(
            font_small.render("Arrows / WASD move · Space jump · R restart · Esc quit", True, COLOR_TEXT),
            (16, SCREEN_HEIGHT - 28),
        )

        if game_over_win:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((15, 23, 42, 200))
            screen.blit(overlay, (0, 0))
            msg = font.render("You cleared all levels!", True, COLOR_TEXT)
            screen.blit(msg, (SCREEN_WIDTH // 2 - msg.get_width() // 2, SCREEN_HEIGHT // 2 - 24))

        pygame.display.flip()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
