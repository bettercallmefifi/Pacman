import sys

from pacman.ui.app import App

# Adapt these imports to the real engine.
from pacman.config import Config
from pacman.engine.game import Game
from pacman.highscore import HighscoreManager


def main() -> int:
    """Launch the Pac-Man application."""

    if len(sys.argv) != 2:
        print(
            "Usage: python3 pac-man.py config.json",
            file=sys.stderr
        )
        return 1

    try:
        config = Config(sys.argv[1])

        game = Game(config)

        highscore_manager = HighscoreManager()

        app = App(game, highscore_manager)
        app.run()

    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
