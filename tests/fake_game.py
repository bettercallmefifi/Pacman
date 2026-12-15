from mazegenerator import MazeGenerator

from pacman.ui.game_status import GameStatus
from pacman.ui.cheat_command import CheatCommand

from pacman.ui.constants import (
    RED,
    PINK,
    CYAN,
    ORANGE,
)


class FakeGame:
    """Simulate the game engine for UI testing."""

    def __init__(self) -> None:
        """Initialize temporary game data."""

        self.move_interval = 0.2
        self.reset()

    def reset(self) -> None:
        """Reset the game to its initial state."""

        self.maze_generator = MazeGenerator(
            size=(35, 25),
            perfect=False,
            seed=42
        )

        self.maze = self.maze_generator.maze

        self.score = 0
        self.lives = 3
        self.level = 1
        self.time_left = 180

        self.player_row = len(self.maze) // 2
        self.player_col = len(self.maze[0]) // 2
        self.player_direction = "RIGHT"

        self.move_elapsed = 0.0

        rows = len(self.maze)
        cols = len(self.maze[0])

        self.ghosts = [
            (0, 0, RED, False),
            (0, cols - 1, PINK, False),
            (rows - 1, 0, CYAN, False),
            (rows - 1, cols - 1, ORANGE, True)
        ]

        self.super_pacgums = [
            (0, 0),
            (0, cols - 1),
            (rows - 1, 0),
            (rows - 1, cols - 1)
        ]

        self.pacgums: list[tuple[int, int]] = []

        for row, cells in enumerate(self.maze):
            for col, walls in enumerate(cells):
                if walls != 15:
                    if (row, col) not in self.super_pacgums:
                        self.pacgums.append((row, col))

        self.status = GameStatus.PLAYING

        self.cheat_enabled = False
        self.invincible = False
        self.ghosts_frozen = False
        self.speed_boost = False

    def set_direction(self, direction: str) -> None:
        """Set the requested player direction."""

        if direction in ("UP", "DOWN", "LEFT", "RIGHT"):
            self.player_direction = direction

    def move_player(self) -> None:
        """Move the player in the current direction."""

        if self.player_direction == "UP":
            if self.player_row > 0:
                self.player_row -= 1

        elif self.player_direction == "DOWN":
            if self.player_row < len(self.maze) - 1:
                self.player_row += 1

        elif self.player_direction == "LEFT":
            if self.player_col > 0:
                self.player_col -= 1

        elif self.player_direction == "RIGHT":
            if self.player_col < len(self.maze[0]) - 1:
                self.player_col += 1

    def update(self, dt: float) -> None:
        """Update the temporary game state."""

        if self.status != GameStatus.PLAYING:
            return

        self.move_elapsed += dt

        while self.move_elapsed >= self.move_interval:
            self.move_player()
            self.move_elapsed -= self.move_interval

    def simulate_loss(self) -> None:
        """Simulate losing the game."""

        self.score = 4500
        self.lives = 0
        self.status = GameStatus.LOST

    def simulate_victory(self) -> None:
        """Simulate winning the game."""

        self.score = 15000
        self.level = 10
        self.status = GameStatus.WON

    def simulate_level_done(self) -> None:
        """Simulate completing a level."""

        if self.level >= 10:
            self.status = GameStatus.WON
        else:
            self.status = GameStatus.LEVEL_DONE

    def next_level(self) -> None:
        """Simulate starting the next level."""

        if self.status != GameStatus.LEVEL_DONE:
            return

        self.level += 1
        self.time_left = 180

        self.player_row = len(self.maze) // 2
        self.player_col = len(self.maze[0]) // 2

        self.move_elapsed = 0.0
        self.status = GameStatus.PLAYING

    def apply_cheat(self, command: CheatCommand) -> None:
        """Simulate cheat commands for UI testing."""

        if self.status != GameStatus.PLAYING:
            return

        if command == CheatCommand.TOGGLE_MODE:
            self.cheat_enabled = not self.cheat_enabled

            if not self.cheat_enabled:
                self.invincible = False
                self.ghosts_frozen = False
                self.speed_boost = False

            return

        if not self.cheat_enabled:
            return

        if command == CheatCommand.TOGGLE_INVINCIBILITY:
            self.invincible = not self.invincible

        elif command == CheatCommand.ADD_LIFE:
            self.lives += 1

        elif command == CheatCommand.SKIP_LEVEL:
            self.simulate_level_done()

        elif command == CheatCommand.TOGGLE_FREEZE:
            self.ghosts_frozen = not self.ghosts_frozen

        elif command == CheatCommand.TOGGLE_SPEED:
            self.speed_boost = not self.speed_boost
