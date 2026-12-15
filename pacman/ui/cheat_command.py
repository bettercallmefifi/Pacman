from enum import Enum, auto


class CheatCommand(Enum):
    """Represent available cheat commands."""

    TOGGLE_MODE = auto()
    TOGGLE_INVINCIBILITY = auto()
    ADD_LIFE = auto()
    SKIP_LEVEL = auto()
    TOGGLE_FREEZE = auto()
    TOGGLE_SPEED = auto()
