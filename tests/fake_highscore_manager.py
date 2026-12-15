class FakeHighscoreManager:
    """Simulate highscore management for UI testing."""

    def __init__(self) -> None:
        """Initialize temporary highscores."""

        self.scores: list[tuple[str, int]] = [
            ("FIFI", 9850),
            ("ASMAE", 8700),
            ("PLAYER 3", 7500),
            ("PLAYER 4", 6200),
            ("PLAYER 5", 5000),
            ("PLAYER 6", 4200),
            ("PLAYER 7", 3500),
            ("PLAYER 8", 2800),
            ("PLAYER 9", 1500),
            ("PLAYER 10", 900)
        ]

    def load(self) -> None:
        """Simulate loading highscores."""
        pass

    def add(self, name: str, score: int) -> None:
        """Add a temporary player score."""

        self.scores.append((name, score))

        self.scores.sort(
            key=lambda item: item[1],
            reverse=True
        )

        self.scores = self.scores[:10]

    def top10(self) -> list[tuple[str, int]]:
        """Return the ten highest scores."""

        return self.scores[:10]

