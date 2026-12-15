import pygame
from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_COLOR,
    YELLOW,
)
from pacman.ui.screens.result_screen import ResultScreen


class GameOverScreen(ResultScreen):
    """Manage the game over screen."""

    def draw_title(self) -> None:
        """Draw the game over title."""
        self.draw_text(
            "GAME OVER",
            self.title_font,
            self.screen.get_width() // 2,
            110
        )

    def draw_level(self, level: int) -> None:
        """Display the level reached."""

        x = self.screen.get_width() // 2

        self.draw_text(
            f"Level reached: {level:02d}",
            self.text_font,
            x,
            720
        )

    def draw_player_icon(self) -> None:
        """Draw the Pac-Man icon."""

        x = self.screen.get_width() // 2
        y = 350
        radius = 65
        mouth = radius * 3 // 4

        pygame.draw.circle(
            self.screen,
            YELLOW,
            (x, y),
            radius
        )

        points = [
            (x, y),
            (x + radius, y - mouth),
            (x + radius, y + mouth)
        ]

        pygame.draw.polygon(
            self.screen,
            BUTTON_COLOR,
            points
        )

    def draw(self, score: int, level: int) -> None:
        """Draw the game over screen."""

        self.screen.fill(MENU_BACKGROUND)

        self.draw_title()
        self.draw_panel()
        self.draw_player_icon()
        self.draw_score(score)
        self.draw_level(level)
        self.draw_continue_button()
