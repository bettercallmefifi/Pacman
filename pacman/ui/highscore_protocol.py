from typing import Protocol


class HighscoreProtocol(Protocol):
    """Define the highscore interface required by the UI."""

    def load(self) -> None:
        """Load existing highscores."""
        ...

    def add(self, name: str, score: int) -> None:
        """Add a player score."""
        ...

    def top10(self) -> list[tuple[str, int]]:
        """Return the ten highest scores."""
        ...
