# Easy Snake Game (Python)

A simple, beginner-friendly Snake game built with Python's built-in `tkinter` library. **No extra packages needed!**

## Features

- **Easy Mode by default**:
  - Comfortable, slower snake speed so it's easy to play.
  - **Wrap-around walls**: Going off one edge brings the snake out on the opposite side instead of ending the game.
- **No dependencies**: Uses only Python's standard library (`tkinter` and `random`).
- **Simple, readable code**: Everything lives in one well-commented file (`snake_game.py`).
- **High score tracking**: Keeps track of your best score during the session.
- **Pause & instant restart** anytime.

## Requirements

- **Python 3.10+** (includes `tkinter` by default on Windows and macOS).
  - On some Linux distributions, install it with `sudo apt install python3-tk`.

## How to Run

1. Open a terminal in this folder.
2. Run:

   ```bash
   python snake_game.py
   ```

   *(If `python` isn't recognized, try `py snake_game.py` on Windows or `python3 snake_game.py` on macOS/Linux.)*

## Controls

| Key | Action |
| --- | --- |
| `Arrow Keys` or `W A S D` | Move the snake |
| `Space` or `P` | Pause / Resume |
| `R` | Restart game |
| `Enter` | Play again (on Game Over / Win screen) |
| `Esc` | Quit |

## Easy Customization

Open [snake_game.py](snake_game.py) and edit the settings near the top of the file:

```python
GRID_WIDTH = 20        # Board width in squares
GRID_HEIGHT = 20       # Board height in squares
CELL_SIZE = 26         # Size of each square in pixels
SPEED_MS = 160         # Higher = slower/easier, lower = faster/harder
WRAP_WALLS = True      # Set to False for classic solid walls
```

## Tips

- Try setting `SPEED_MS = 220` for an even calmer game, or `SPEED_MS = 100` for a challenge.
- Set `WRAP_WALLS = False` if you want classic Snake rules where hitting a wall ends the game.
