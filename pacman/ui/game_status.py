from enum import Enum, auto


class GameStatus(Enum):
    """Represent the current gameplay status."""

    PLAYING = auto()
    LEVEL_DONE = auto()
    WON = auto()
    LOST = auto()
