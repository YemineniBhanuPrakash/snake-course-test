# Easy Snake Game — Project Guide (`AGENTS.md`)

## Overview

A beginner-friendly, single-file Snake game built with Python's standard library (`tkinter` and `random`). Designed to be easy to read, easy to customize, and easy to play out of the box (slower speed and wrap-around walls by default).

## Repository Layout

| File | Purpose |
| --- | --- |
| `snake_game.py` | Complete game implementation: top-level config constants, `SnakeGame` class (UI, input handling, game loop, collision logic, canvas rendering), and `main()` entry point. |
| `README.md` | User-facing overview, requirements, run instructions, controls table, and customization tips. |

## Commands & Environment

- **Run the game**: `python snake_game.py` (fallback: `py snake_game.py` on Windows, `python3 snake_game.py` on macOS/Linux).
- **Syntax check**: `python -m py_compile snake_game.py`
- **Tests / Linting**: No automated test suite, formatter, or linter config exists in this repo.
- **Windows GUI note**: Launching `snake_game.py` opens a desktop `tkinter` window and requires access to the host Python binary (outside the sandbox on Windows). Keep it running as a background/daemon process when launching for interactive play.

## Architecture & Invariants

When modifying `snake_game.py`, preserve these constraints:

1. **Zero external dependencies**: Use only Python's standard library (`tkinter`, `random`, etc.). Do not add third-party packages like `pygame` unless explicitly requested.
2. **Python version compatibility**: Type annotations use built-in generics (`tuple[int, int]`, Python 3.9+); `README.md` targets Python 3.10+.
3. **Top-level configuration**: Keep editable gameplay settings (`GRID_WIDTH`, `GRID_HEIGHT`, `CELL_SIZE`, `SPEED_MS`, `WRAP_WALLS`), color hex constants, and direction vectors (`UP`, `DOWN`, `LEFT`, `RIGHT`) grouped at the top of `snake_game.py`.
4. **Single active game loop**: Always cancel `self.after_id` via `self.root.after_cancel(...)` before starting a new timer in `reset_game()`, and clear `self.after_id = None` at the start of `_game_loop()`, so duplicate ticks never stack on restart.
5. **Safe direction buffering**: Validate `new_dir` in `change_direction()` against `self.direction` (the last executed move), *not* `self.next_direction`. This prevents rapid double-key inputs within one tick from causing an accidental 180-degree self-collision.
6. **Accurate self-collision & win detection**:
   - When not eating, check self-collision against `self.snake[:-1]` because the tail vacates on that step.
   - When `WRAP_WALLS` is `True`, wrap coordinates with `% GRID_WIDTH` and `% GRID_HEIGHT`.
   - When `_spawn_food()` returns `None` (no empty cells left), set `self.won = True` and `self.game_over = True`.
7. **Cross-platform `tkinter` rendering & input**:
   - Do not use 8-digit RGBA hex colors (`#rrggbbaa`); `tkinter` does not support them reliably. Use solid hex colors and `stipple="gray50"` for dimmed overlays.
   - Bind letter keys in both lowercase and uppercase (`w/W`, `a/A`, `s/S`, `d/D`, `p/P`, `r/R`) on `self.root`.
   - Capture loop variables via default arguments in key-binding lambdas (e.g., `lambda _event, d=direction: ...`).
   - Only allow `Enter` to restart when `self.game_over` is `True`, avoiding accidental mid-game resets.

## Controls Contract

Keep `snake_game.py` (`_bind_keys()` and the bottom hint label) in sync with `README.md`:

- `Arrow Keys` / `WASD`: Move
- `Space` / `P`: Pause / Resume
- `R`: Restart anytime
- `Enter`: Play again (only on Game Over / Win screen)
- `Esc`: Quit

## Style & Contribution Guidelines

- Keep the project simple and approachable for beginners: clear variable names, brief docstrings, and minimal abstraction.
- Stay in a single file (`snake_game.py`) unless a requested feature genuinely warrants splitting into modules.
- Preserve `"Easy Mode"` defaults (`WRAP_WALLS = True`, `SPEED_MS = 160`) unless asked to change default difficulty.
- Whenever you change defaults, settings, controls, or features in `snake_game.py`, update `README.md` (and this file if invariants change) in the same edit.
- After code changes, verify syntax with `python -m py_compile snake_game.py` and keep any GUI-only testing clear when headless.
