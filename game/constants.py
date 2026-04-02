"""
Shared constants for the platformer.
Tweak these to change how movement and gravity feel.
"""
import pygame

# Display
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
FPS = 60

# Grid / tiles (useful if you extend to a tile map or level editor)
TILE_SIZE = 40

# Physics (pixels are in "units per second" for velocity; gravity adds velocity per second)
GRAVITY = 2200.0
JUMP_STRENGTH = -560.0
MOVE_SPEED = 280.0
MAX_FALL_SPEED = 950.0

# Player hitbox inside the sprite rect (a bit smaller feels nicer for platform edges)
PLAYER_WIDTH = 36
PLAYER_HEIGHT = 52

# When player goes below this Y (world space), we trigger a restart
DEATH_MARGIN_BELOW_SCREEN = 120

# Colors (R, G, B)
COLOR_BG = (15, 23, 42)
COLOR_PLATFORM = (71, 85, 105)
COLOR_PLATFORM_TOP = (100, 116, 139)
COLOR_PLAYER = (52, 211, 153)
COLOR_ENEMY = (248, 113, 113)
COLOR_COIN = (251, 191, 36)
COLOR_GOAL = (167, 139, 250)
COLOR_TEXT = (241, 245, 249)

# Input keys (arrow + WASD)
KEY_LEFT = (pygame.K_LEFT, pygame.K_a)
KEY_RIGHT = (pygame.K_RIGHT, pygame.K_d)
KEY_JUMP = (pygame.K_SPACE, pygame.K_w, pygame.K_UP)
