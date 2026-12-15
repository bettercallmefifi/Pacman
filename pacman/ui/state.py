from enum import Enum, auto


class ScreenState(Enum):
    """Represent the active application screen."""

    MAIN_MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    HIGHSCORES = auto()
    INSTRUCTIONS = auto()
    GAME_OVER = auto()
    VICTORY = auto()
    NAME_ENTRY = auto()
