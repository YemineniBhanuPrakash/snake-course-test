"""Easy Snake Game - Built with Python's standard tkinter library.

No extra packages required! Run with:
    python snake_game.py
"""

import random
import tkinter as tk

# --- Easy-to-edit game settings ---
GRID_WIDTH = 20        # Number of columns on the board
GRID_HEIGHT = 20       # Number of rows on the board
CELL_SIZE = 26         # Pixel size of each square
SPEED_MS = 160         # Time between moves in milliseconds (higher = easier/slower)
WRAP_WALLS = True      # True: pass through walls (easy mode), False: classic walls

# --- Colors ---
WINDOW_BG = "#1b242b"
BOARD_DARK = "#202b33"
BOARD_LIGHT = "#24303a"
SNAKE_HEAD = "#2ecc71"
SNAKE_BODY = "#27ae60"
EYE_COLOR = "#11181d"
FOOD_COLOR = "#ff6b6b"
FOOD_LEAF = "#7bed9f"
TEXT_COLOR = "#f5f6fa"
MUTED_TEXT = "#a4b0be"
CARD_BG = "#141b20"
CARD_BORDER = "#3d4f5f"

# --- Direction vectors (dx, dy) ---
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class SnakeGame:
    """A simple, beginner-friendly Snake game."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Easy Snake Game")
        self.root.resizable(False, False)
        self.root.configure(bg=WINDOW_BG)

        self.high_score = 0
        self.after_id = None

        # Top scoreboard bar
        top_bar = tk.Frame(root, bg=WINDOW_BG, padx=14, pady=10)
        top_bar.pack(fill=tk.X)

        self.score_label = tk.Label(
            top_bar,
            text="Score: 0",
            font=("Arial", 13, "bold"),
            fg=TEXT_COLOR,
            bg=WINDOW_BG,
        )
        self.score_label.pack(side=tk.LEFT)

        mode_text = "Easy Mode (Wrap Walls)" if WRAP_WALLS else "Classic Mode (Solid Walls)"
        self.mode_label = tk.Label(
            top_bar,
            text=mode_text,
            font=("Arial", 10),
            fg=MUTED_TEXT,
            bg=WINDOW_BG,
        )
        self.mode_label.pack(side=tk.LEFT, expand=True)

        self.high_score_label = tk.Label(
            top_bar,
            text="Best: 0",
            font=("Arial", 13, "bold"),
            fg=SNAKE_HEAD,
            bg=WINDOW_BG,
        )
        self.high_score_label.pack(side=tk.RIGHT)

        # Game board canvas
        board_w = GRID_WIDTH * CELL_SIZE
        board_h = GRID_HEIGHT * CELL_SIZE
        self.canvas = tk.Canvas(
            root,
            width=board_w,
            height=board_h,
            bg=BOARD_DARK,
            highlightthickness=2,
            highlightbackground=CARD_BORDER,
        )
        self.canvas.pack(padx=14)

        # Bottom controls hint
        hint = tk.Label(
            root,
            text="Arrow Keys / WASD: Move  •  Space / P: Pause  •  R: Restart  •  Esc: Quit",
            font=("Arial", 10),
            fg=MUTED_TEXT,
            bg=WINDOW_BG,
            pady=10,
        )
        hint.pack()

        self._bind_keys()
        self.canvas.focus_set()
        self.reset_game()

    def _bind_keys(self) -> None:
        """Bind keyboard controls for movement and game actions."""
        controls = {
            "<Up>": UP,
            "<w>": UP,
            "<W>": UP,
            "<Down>": DOWN,
            "<s>": DOWN,
            "<S>": DOWN,
            "<Left>": LEFT,
            "<a>": LEFT,
            "<A>": LEFT,
            "<Right>": RIGHT,
            "<d>": RIGHT,
            "<D>": RIGHT,
        }
        for key, direction in controls.items():
            self.root.bind(key, lambda _event, d=direction: self.change_direction(d))

        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("<p>", self.toggle_pause)
        self.root.bind("<P>", self.toggle_pause)
        self.root.bind("<r>", self.reset_game)
        self.root.bind("<R>", self.reset_game)
        self.root.bind("<Return>", self._handle_enter)
        self.root.bind("<Escape>", lambda _event: self.root.destroy())

    def _handle_enter(self, _event=None) -> None:
        """Restart with Enter when the game is over."""
        if self.game_over:
            self.reset_game()

    def reset_game(self, _event=None) -> None:
        """Start or restart the game."""
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.score = 0
        self.paused = False
        self.game_over = False
        self.won = False

        self.food = self._spawn_food()
        self._update_scoreboard()
        self._draw()
        self.after_id = self.root.after(SPEED_MS, self._game_loop)

    def _spawn_food(self):
        """Pick a random empty cell for the next apple."""
        occupied = set(self.snake)
        empty_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in occupied
        ]
        if not empty_cells:
            return None
        return random.choice(empty_cells)

    def change_direction(self, new_dir: tuple[int, int]) -> None:
        """Queue a direction change, preventing instant 180-degree turns."""
        if self.game_over or self.paused:
            return
        dx, dy = new_dir
        cur_dx, cur_dy = self.direction
        if (dx, dy) == (-cur_dx, -cur_dy):
            return
        self.next_direction = new_dir

    def toggle_pause(self, _event=None) -> None:
        """Pause or resume the game."""
        if self.game_over:
            return
        self.paused = not self.paused
        self._draw()

    def _update_scoreboard(self) -> None:
        """Refresh the score and high score labels."""
        self.score_label.config(text=f"Score: {self.score}")
        self.high_score_label.config(text=f"Best: {self.high_score}")

    def _game_loop(self) -> None:
        """Advance the game by one step and schedule the next step."""
        self.after_id = None
        if not self.game_over and not self.paused:
            self._move_snake()
            self._draw()

        if not self.game_over:
            self.after_id = self.root.after(SPEED_MS, self._game_loop)

    def _move_snake(self) -> None:
        """Move the snake forward and check for food or collisions."""
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_x = head_x + dx
        new_y = head_y + dy

        if WRAP_WALLS:
            new_x %= GRID_WIDTH
            new_y %= GRID_HEIGHT
        elif not (0 <= new_x < GRID_WIDTH and 0 <= new_y < GRID_HEIGHT):
            self.game_over = True
            return

        new_head = (new_x, new_y)
        eating = new_head == self.food

        # The tail vacates when not eating, so moving into it is safe
        body_to_check = self.snake if eating else self.snake[:-1]
        if new_head in body_to_check:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if eating:
            self.score += 1
            if self.score > self.high_score:
                self.high_score = self.score
            self._update_scoreboard()
            self.food = self._spawn_food()
            if self.food is None:
                self.won = True
                self.game_over = True
        else:
            self.snake.pop()

    def _draw(self) -> None:
        """Redraw the board, food, snake, and any status overlay."""
        self.canvas.delete("all")

        # Checkerboard grid background
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                color = BOARD_LIGHT if (x + y) % 2 == 0 else BOARD_DARK
                x1, y1 = x * CELL_SIZE, y * CELL_SIZE
                self.canvas.create_rectangle(
                    x1, y1, x1 + CELL_SIZE, y1 + CELL_SIZE,
                    fill=color, outline="",
                )

        # Food (apple)
        if self.food is not None:
            fx, fy = self.food
            x1 = fx * CELL_SIZE + 4
            y1 = fy * CELL_SIZE + 4
            x2 = (fx + 1) * CELL_SIZE - 4
            y2 = (fy + 1) * CELL_SIZE - 4
            self.canvas.create_oval(x1, y1, x2, y2, fill=FOOD_COLOR, outline="")
            leaf_x = (x1 + x2) / 2
            self.canvas.create_oval(
                leaf_x, y1 - 3, leaf_x + 6, y1 + 3,
                fill=FOOD_LEAF, outline="",
            )

        # Snake segments
        for index, (sx, sy) in enumerate(self.snake):
            pad = 1 if index == 0 else 2
            x1 = sx * CELL_SIZE + pad
            y1 = sy * CELL_SIZE + pad
            x2 = (sx + 1) * CELL_SIZE - pad
            y2 = (sy + 1) * CELL_SIZE - pad
            color = SNAKE_HEAD if index == 0 else SNAKE_BODY
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

            if index == 0:
                self._draw_eyes(x1, y1, x2, y2)

        # Overlays
        if self.paused:
            self._draw_overlay("PAUSED", "Press Space or P to resume")
        elif self.game_over:
            title = "YOU WIN!" if self.won else "GAME OVER"
            subtitle = f"Final Score: {self.score}  •  Press R or Enter to play again"
            self._draw_overlay(title, subtitle)

    def _draw_eyes(self, x1: float, y1: float, x2: float, y2: float) -> None:
        """Draw two eyes on the snake's head facing its movement direction."""
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        dx, dy = self.direction
        offset = 5
        side = 5
        r = 2.2

        if dx != 0:
            eyes = [(cx + dx * offset, cy - side), (cx + dx * offset, cy + side)]
        else:
            eyes = [(cx - side, cy + dy * offset), (cx + side, cy + dy * offset)]

        for ex, ey in eyes:
            self.canvas.create_oval(ex - r, ey - r, ex + r, ey + r, fill=EYE_COLOR, outline="")

    def _draw_overlay(self, title: str, subtitle: str) -> None:
        """Draw a centered message box over the dimmed board."""
        w = GRID_WIDTH * CELL_SIZE
        h = GRID_HEIGHT * CELL_SIZE
        self.canvas.create_rectangle(0, 0, w, h, fill="#0f1519", stipple="gray50", outline="")

        box_w, box_h = min(w - 40, 380), 110
        bx1, by1 = (w - box_w) / 2, (h - box_h) / 2
        bx2, by2 = bx1 + box_w, by1 + box_h

        self.canvas.create_rectangle(
            bx1, by1, bx2, by2,
            fill=CARD_BG, outline=CARD_BORDER, width=2,
        )
        self.canvas.create_text(
            w / 2, h / 2 - 16,
            text=title,
            font=("Arial", 22, "bold"),
            fill=TEXT_COLOR,
        )
        self.canvas.create_text(
            w / 2, h / 2 + 22,
            text=subtitle,
            font=("Arial", 11),
            fill=MUTED_TEXT,
        )


def main() -> None:
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
