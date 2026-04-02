# Computer Graphics Playground

A two-module learning project: a **browser gradient tool** (HTML, Tailwind, JavaScript canvas) and a **Pygame platformer** with a small engine-style layout (physics, AABB collisions, camera, levels).

## Project layout

| Path | Description |
|------|-------------|
| `index.html` | Homepage linking both modules |
| `serve.py` | **Recommended:** local server on port 8080, opens your browser, **Play Game** button runs Pygame |
| `gradient/index.html` | Color gradient generator (Canvas + RGB interpolation) |
| `game/` | Pygame platformer (`main.py` entry point) |
| `requirements.txt` | `pygame`, `numpy` |

## Quick start (web + Play Game button)

From the project root:

```bash
cd /path/to/Computer_Graphics_Projects
pip install -r requirements.txt
python serve.py
```

Your browser should open to `http://127.0.0.1:8080/index.html`. Use **Play Game** on the homepage to launch `game/main.py` (same as running `python main.py` inside `game/`).

**Why not only `python -m http.server 8080`?** That command does not open the browser by itself, and it cannot run the Pygame process when you click a button (a security limit in browsers). `serve.py` adds both behaviors on the same port **8080**.

You can still use plain `python -m http.server 8080` if you only need static files and will start the game from a terminal yourself.

## Module 1 — Gradient generator (web)

No build step. Open the homepage or the gradient page in a browser (via `serve.py` or any static server).

1. With `serve.py` running, open `http://127.0.0.1:8080/gradient/index.html` or use the link from the homepage.

**Features:** two color pickers, step count for banded RGB interpolation, live canvas preview, hover tooltip with RGB values, **Download PNG**.

**RGB interpolation:** each of R, G, B is linearly blended between start and end:  
`channel(t) = start + (end - start) * t` with `t` from 0 to 1 across the bar. See comments in `gradient/index.html`.

## Module 2 — Pygame platformer (game engine-style)

### Install

```bash
cd /path/to/Computer_Graphics_Projects
pip install -r requirements.txt
```

### Run

```bash
cd game
python main.py
```

**Controls:** Arrow keys or **A/D** move, **Space** (or **W**/Up) jump, **R** restart current level, **Esc** quit.

**Included systems:**

- **Game loop** — fixed FPS via `clock.tick`, delta-time updates (`main.py`).
- **Physics** — gravity, velocity caps, separated X/Y movement (`player.py`, `physics.py`).
- **Collision** — AABB blocks; resolve X then Y so landing and walls behave predictably (`physics.py`).
- **Sprites** — player, platforms, coins, enemies, goal (simple `pygame.Rect` drawing).
- **Camera** — smooth follow with world bounds (`camera.py`).
- **Levels** — two hand-authored levels in `level.py` (platforms, coins, patrol enemies, goal flag).
- **Score** — coins add points; enemies and falling apply small penalties; restart on fall or **R**.
- **Sound** — optional short coin beep via `numpy` + `pygame.sndarray` (safe no-op if mixer or NumPy fails).

### Code map (beginner-friendly)

| File | Role |
|------|------|
| `constants.py` | Screen size, gravity, speeds, colors |
| `physics.py` | `move_and_collide_x` / `move_and_collide_y` (AABB) |
| `platform.py` | `Platform` dataclass |
| `player.py` | Input, gravity, jump, collision resolution |
| `enemy.py` | Patrol, ledge turn-around |
| `camera.py` | Follow + clamp |
| `level.py` | Level dicts + `build_level` |
| `main.py` | Pygame init, loop, HUD, win state |

## Bonus ideas (not required)

- Grid **level editor** that writes Python dicts for `level.py`.
- Sprite sheet **animation** for the player instead of the subtle bounce.
- Extra levels or moving platforms.

## Requirements

- Python 3.10+ recommended  
- A desktop with a display (Pygame window). For headless servers, you’d need a virtual framebuffer; this project targets normal desktop use.
