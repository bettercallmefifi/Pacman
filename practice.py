from tests.debug_app import DebugApp
from tests.fake_game import FakeGame
from tests.fake_highscore_manager import FakeHighscoreManager


def main() -> None:
    """Test the application with temporary dependencies."""

    game = FakeGame()
    highscore_manager = FakeHighscoreManager()

    app = DebugApp(game, highscore_manager)
    app.run()


if __name__ == "__main__":
    main()
