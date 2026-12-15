from dataclasses import dataclass


@dataclass
class GameViewData:
    """Contain the data required to render gameplay."""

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

    cheat_enabled: bool = False
    invincible: bool = False
    ghosts_frozen: bool = False
    speed_boost: bool = False
