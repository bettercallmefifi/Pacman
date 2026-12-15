import pygame
from pacman.ui.constants import (
    GAME_OVER_TITLE_FONT_SIZE,
    GAME_OVER_SCORE_FONT_SIZE,
    GAME_OVER_TEXT_FONT_SIZE,
    GAME_OVER_PANEL_WIDTH,
    GAME_OVER_PANEL_HEIGHT,
    GAME_OVER_PANEL_RADIUS,
    GAME_OVER_PANEL_Y,
    BUTTON_BORDER,
    BUTTON_SHADOW,
    BUTTON_COLOR,
    BUTTON_SELECTED,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
)


class ResultScreen:
    """Manage common graphical elements of result screens."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the result screen."""

        self.screen = screen
        self.title_font = pygame.font.Font(
            None, GAME_OVER_TITLE_FONT_SIZE
        )

        self.score_font = pygame.font.Font(
            None, GAME_OVER_SCORE_FONT_SIZE
        )

        self.text_font = pygame.font.Font(
            None, GAME_OVER_TEXT_FONT_SIZE
        )

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        x: int,
        y: int
    ) -> None:
        """Draw centered text."""

        text_surface = font.render(
            text, True, BUTTON_BORDER
        )

        text_rect = text_surface.get_rect(
            center=(x, y)
        )

        self.screen.blit(text_surface, text_rect)

    def draw_panel(self) -> None:
        """Draw the final score panel."""

        x = (
            self.screen.get_width() - GAME_OVER_PANEL_WIDTH
        ) // 2

        y = GAME_OVER_PANEL_Y

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                GAME_OVER_PANEL_WIDTH,
                GAME_OVER_PANEL_HEIGHT
            ),
            border_radius=GAME_OVER_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_COLOR,
            (
                x,
                y,
                GAME_OVER_PANEL_WIDTH,
                GAME_OVER_PANEL_HEIGHT
            ),
            border_radius=GAME_OVER_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                GAME_OVER_PANEL_WIDTH,
                GAME_OVER_PANEL_HEIGHT
            ),
            width=5,
            border_radius=GAME_OVER_PANEL_RADIUS
        )

    def draw_score(self, score: int) -> None:
        """Display the final score."""

        x = self.screen.get_width() // 2

        self.draw_text(
            "FINAL SCORE",
            self.text_font,
            x,
            480
        )

        self.draw_text(
            f"{score:05d}",
            self.score_font,
            x,
            590
        )

    def draw_continue_button(self) -> None:
        """Draw the continue button."""

        x = (self.screen.get_width() - BUTTON_WIDTH) // 2

        y = GAME_OVER_PANEL_Y + GAME_OVER_PANEL_HEIGHT + 80

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
            border_radius=BUTTON_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_SELECTED,
            (
                x,
                y,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
            border_radius=BUTTON_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                BUTTON_WIDTH,
                BUTTON_HEIGHT
            ),
            width=5,
            border_radius=BUTTON_RADIUS
        )

        self.draw_text(
            "CONTINUE",
            self.text_font,
            x + BUTTON_WIDTH // 2,
            y + BUTTON_HEIGHT // 2
        )

        self.draw_text(
            "Press ENTER to continue",
            self.text_font,
            self.screen.get_width() // 2,
            y + BUTTON_HEIGHT + 45
        )
