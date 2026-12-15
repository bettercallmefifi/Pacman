from typing import Protocol
from pacman.ui.game_status import GameStatus


class GameProtocol(Protocol):
    """Define the game interface required by the UI."""

    score: int
    lives: int
    level: int
    time_left: int

    player_row: int
    player_col: int
    player_direction: str

    maze: list[list[int]]
    pacgums: list[tuple[int, int]]
    super_pacgums: list[tuple[int, int]]

    ghosts: list[
        tuple[int, int, tuple[int, int, int], bool]
    ]

    status: GameStatus

    def set_direction(self, direction: str) -> None:
        """Set the requested player direction."""
        ...

    def update(self, dt: float) -> None:
        """Update the game state."""
        ...

    def reset(self) -> None:
        """Reset the game state."""
        ...

    def next_level(self) -> None:
        """Start the next level."""
        ...
