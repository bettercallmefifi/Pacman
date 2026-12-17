from tests.fake_game import FakeGame
from tests.fake_highscore_manager import FakeHighscoreManager
from tests.debug_app import DebugApp


def main() -> None:
    """Run the graphical interface with a simulated game engine."""
    game = FakeGame()
    highscore_manager = FakeHighscoreManager()

    app = DebugApp(game, highscore_manager)
    app.run()


if __name__ == "__main__":
    main()