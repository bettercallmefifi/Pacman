import pygame

from pacman.ui.app import App
from pacman.ui.state import ScreenState
from pacman.ui.highscore_protocol import HighscoreProtocol
from tests.fake_game import FakeGame


class DebugApp(App):
    """Extend App with temporary testing controls."""

    def __init__(
        self,
        game: FakeGame,
        highscore_manager: HighscoreProtocol
    ) -> None:
        """Initialize the testing application."""

        super().__init__(game, highscore_manager)
        self.fake_game = game

    def handle_screen_events(
        self,
        event: pygame.event.Event
    ) -> None:
        """Handle temporary testing shortcuts."""

        if (
            event.type == pygame.KEYDOWN
            and self.screen_state == ScreenState.PLAYING
        ):
            if event.key == pygame.K_g:
                self.fake_game.simulate_loss()
                return

            elif event.key == pygame.K_v:
                self.fake_game.simulate_victory()
                return

            elif event.key == pygame.K_n:
                self.fake_game.simulate_level_done()
                return

        super().handle_screen_events(event)
