from pacman.ui.app import App
from tests.fake_game import FakeGame


def main() -> None:
    """Test the application with a temporary engine."""

    game = FakeGame()
    app = App(game)
    app.run()


if __name__ == "__main__":
    main()
