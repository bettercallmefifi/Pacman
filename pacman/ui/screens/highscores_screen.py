import pygame
from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_COLOR,
    BUTTON_BORDER,
    BUTTON_SHADOW,
    HIGHSCORE_PANEL_WIDTH,
    HIGHSCORE_PANEL_HEIGHT,
    HIGHSCORE_PANEL_RADIUS,
    HIGHSCORE_TITLE_FONT_SIZE,
    HIGHSCORE_HEADER_FONT_SIZE,
    HIGHSCORE_ROW_FONT_SIZE,
    HIGHSCORE_ROW_HEIGHT,
    HIGHSCORE_PANEL_Y,
    BUTTON_SELECTED,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
)


class HighscoresScreen:
    """Display the top ten highscores."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the highscores screen."""
        self.screen = screen

        self.title_font = pygame.font.Font(
            None,
            HIGHSCORE_TITLE_FONT_SIZE
        )

        self.header_font = pygame.font.Font(
            None,
            HIGHSCORE_HEADER_FONT_SIZE
        )

        self.row_font = pygame.font.Font(
            None,
            HIGHSCORE_ROW_FONT_SIZE
        )

    def draw_title(self) -> None:
        """Draw the highscores title."""

        title_surface = self.title_font.render(
            "HIGHSCORES",
            True,
            BUTTON_BORDER
        )

        title_rect = title_surface.get_rect(
            center=(self.screen.get_width() // 2, 80)
        )
        self.screen.blit(title_surface, title_rect)

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        x: int,
        y: int
    ) -> None:
        """Draw centered text."""

        text_surface = font.render(
            text,
            True,
            BUTTON_BORDER
        )

        text_rect = text_surface.get_rect(
            center=(x, y)
        )

        self.screen.blit(text_surface, text_rect)

    def draw_panel(self) -> None:
        """Draw the highscores table panel."""

        x = (
            self.screen.get_width() - HIGHSCORE_PANEL_WIDTH
        ) // 2

        y = HIGHSCORE_PANEL_Y

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                HIGHSCORE_PANEL_WIDTH,
                HIGHSCORE_PANEL_HEIGHT
            ),
            border_radius=HIGHSCORE_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_COLOR,
            (
                x,
                y,
                HIGHSCORE_PANEL_WIDTH,
                HIGHSCORE_PANEL_HEIGHT
            ),
            border_radius=HIGHSCORE_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                HIGHSCORE_PANEL_WIDTH,
                HIGHSCORE_PANEL_HEIGHT
            ),
            width=5,
            border_radius=HIGHSCORE_PANEL_RADIUS
        )

    def draw_header(self) -> None:
        """Draw the table column labels."""

        panel_x = (
            self.screen.get_width() - HIGHSCORE_PANEL_WIDTH
        ) // 2

        rank_x = panel_x + HIGHSCORE_PANEL_WIDTH // 10

        name_x = panel_x + HIGHSCORE_PANEL_WIDTH * 45 // 100

        score_x = panel_x + HIGHSCORE_PANEL_WIDTH * 85 // 100

        y = HIGHSCORE_PANEL_Y + 45

        self.draw_text("RANK", self.header_font, rank_x, y)
        self.draw_text("PLAYER", self.header_font, name_x, y)
        self.draw_text("SCORE", self.header_font, score_x, y)

    def draw_row(
        self,
        rank: int,
        name: str,
        score: int
    ) -> None:
        """Draw one highscore entry."""

        panel_x = (
            self.screen.get_width() - HIGHSCORE_PANEL_WIDTH
        ) // 2

        rank_x = panel_x + HIGHSCORE_PANEL_WIDTH // 10
        name_x = panel_x + HIGHSCORE_PANEL_WIDTH * 45 // 100
        score_x = panel_x + HIGHSCORE_PANEL_WIDTH * 85 // 100

        y = HIGHSCORE_PANEL_Y + 110
        y += (rank - 1) * HIGHSCORE_ROW_HEIGHT

        if rank == 1:
            pygame.draw.rect(
                self.screen,
                BUTTON_SELECTED,
                (
                    panel_x + 20,
                    y - HIGHSCORE_ROW_HEIGHT // 2,
                    HIGHSCORE_PANEL_WIDTH - 40,
                    HIGHSCORE_ROW_HEIGHT
                ),
                border_radius=8
            )

        self.draw_text(
            f"{rank:02d}", self.row_font, rank_x, y
        )

        self.draw_text(
            name, self.row_font, name_x, y
        )

        self.draw_text(
            f"{score:05d}", self.row_font, score_x, y
        )

    def draw_scores(
        self,
        scores: list[tuple[str, int]]
    ) -> None:
        """Display the top ten highscores."""

        if not scores:
            self.draw_text(
                "No highscores yet!",
                self.row_font,
                self.screen.get_width() // 2,
                HIGHSCORE_PANEL_Y + HIGHSCORE_PANEL_HEIGHT // 2
            )
            return

        for rank, (name, score) in enumerate(
            scores[:10],
            start=1
        ):
            self.draw_row(rank, name, score)

    def draw_back_button(self) -> None:
        """Draw the return button."""

        x = (
            self.screen.get_width() - BUTTON_WIDTH
        ) // 2

        y = HIGHSCORE_PANEL_Y + HIGHSCORE_PANEL_HEIGHT + 40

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
            "BACK TO MENU",
            self.header_font,
            x + BUTTON_WIDTH // 2,
            y + BUTTON_HEIGHT // 2
        )

        self.draw_text(
            "Press ESC or ENTER",
            self.row_font,
            self.screen.get_width() // 2,
            y + BUTTON_HEIGHT + 40
        )

    def draw(
        self,
        scores: list[tuple[str, int]]
    ) -> None:
        """Draw the highscores screen."""

        self.screen.fill(MENU_BACKGROUND)
        self.draw_title()
        self.draw_panel()
        self.draw_header()
        self.draw_scores(scores)
        self.draw_back_button()
