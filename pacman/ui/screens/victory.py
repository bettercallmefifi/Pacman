import pygame

from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_BORDER,
    YELLOW,
)

from pacman.ui.screens.result_screen import ResultScreen


class VictoryScreen(ResultScreen):
    """Manage the victory screen."""
    def draw_title(self) -> None:
        """Draw the victory title."""
        self.draw_text(
            "VICTORY!",
            self.title_font,
            self.screen.get_width() // 2,
            110
        )

    def draw_trophy(self) -> None:
        """Draw the victory trophy."""

        x = self.screen.get_width() // 2
        y = 340
        pygame.draw.circle(
            self.screen,
            BUTTON_BORDER,
            (x - 65, y - 15),
            35,
            width=12
        )
        pygame.draw.circle(
            self.screen,
            BUTTON_BORDER,
            (x + 65, y - 15),
            35,
            width=12
        )
        points = [
            (x - 75, y - 50),
            (x + 75, y - 50),
            (x + 55, y + 25),
            (x + 25, y + 55),
            (x - 25, y + 55),
            (x - 55, y + 25)
        ]
        pygame.draw.polygon(
            self.screen,
            YELLOW,
            points
        )
        pygame.draw.polygon(
            self.screen,
            BUTTON_BORDER,
            points,
            width=5
        )

        stem = (x - 13, y + 55, 26, 30)

        pygame.draw.rect(
            self.screen,
            YELLOW,
            stem
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            stem,
            width=5
        )

        base = (x - 55, y + 85, 110, 20)

        pygame.draw.rect(
            self.screen,
            YELLOW,
            base
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            base,
            width=5
        )

    def draw_level(self, level: int) -> None:
        """Display the completed levels."""

        self.draw_text(
            f"All {level} levels completed!",
            self.text_font,
            self.screen.get_width() // 2,
            720
        )

    def draw(self, score: int, level: int) -> None:
        """Draw the victory screen."""

        self.screen.fill(MENU_BACKGROUND)

        self.draw_title()
        self.draw_panel()
        self.draw_trophy()
        self.draw_score(score)
        self.draw_level(level)
        self.draw_continue_button()
