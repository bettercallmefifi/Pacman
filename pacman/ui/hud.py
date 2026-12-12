import pygame
from pacman.ui.constants import (
    HUD_HEIGHT,
    HUD_LABEL_FONT_SIZE,
    HUD_VALUE_FONT_SIZE,
    HUD_MARGIN,
    BLACK,
    WHITE,
    YELLOW,
    RED,
    HUD_LIFE_RADIUS,
    HUD_LIFE_SPACING,
)


class HUD:
    """Display gameplay information."""

    def __init__(self, screen: pygame.Surface) -> None:
        """initialize the HUD"""
        self.screen = screen
        self.label_font = pygame.font.Font(
            None,
            HUD_LABEL_FONT_SIZE
        )
        self.value_font = pygame.font.Font(
            None,
            HUD_VALUE_FONT_SIZE
        )

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        x: int,
        y: int
    ) -> None:
        """Draw centered text on the HUD."""

        text_surface = font.render(
            text,
            True,
            color
        )

        text_rect = text_surface.get_rect(
            center=(x, y)
        )

        self.screen.blit(text_surface, text_rect)

    def draw_score(self, score: int) -> None:
        """Display the current score."""

        section_width = self.screen.get_width() // 4
        x = section_width // 2

        self.draw_text(
            "SCORE",
            self.label_font,
            WHITE,
            x,
            25
        )

        self.draw_text(
            f"{score:05d}",
            self.value_font,
            YELLOW,
            x,
            65
        )

    def draw_life_icon(self, x: int, y: int) -> None:
        """Draw a small Pac-Man life icon."""
        radius = HUD_LIFE_RADIUS

        pygame.draw.circle(
            self.screen,
            YELLOW,
            (x, y),
            radius
        )

        pygame.draw.polygon(
            self.screen,
            BLACK,
            [
                (x, y),
                (x + radius, y - radius),
                (x + radius, y + radius)
            ]
        )

    def draw_lives(self, lives: int) -> None:
        """Display the remaining lives."""

        section_width = self.screen.get_width() // 4
        x = section_width + section_width // 2

        self.draw_text(
                "LIVES",
                self.label_font,
                WHITE,
                x,
                25
            )
        start_x = x - (lives - 1) * HUD_LIFE_SPACING // 2

        for i in range(lives):
            icon_x = start_x + i * HUD_LIFE_SPACING
            self.draw_life_icon(icon_x, 65)

    def draw_level(self, level: int) -> None:
        """Display the current level."""

        section_width = self.screen.get_width() // 4
        x = 2 * section_width + section_width // 2

        self.draw_text(
            "LEVEL",
            self.label_font,
            WHITE,
            x,
            25
        )

        self.draw_text(
            f"{level:02d}",
            self.value_font,
            YELLOW,
            x,
            65
        )

    def draw_time(self, time_left: int) -> None:
        """Display the remaining time."""

        section_width = self.screen.get_width() // 4
        x = 3 * section_width + section_width // 2

        time_left = max(0, time_left)

        minutes = time_left // 60
        seconds = time_left % 60

        time_text = f"{minutes:02d}:{seconds:02d}"

        if time_left <= 30:
            color = RED
        else:
            color = YELLOW

        self.draw_text(
            "TIME",
            self.label_font,
            WHITE,
            x,
            25
        )

        self.draw_text(
            time_text,
            self.value_font,
            color,
            x,
            65
        )

    def draw(
        self,
        score: int,
        lives: int,
        level: int,
        time_left: int
    ) -> None:
        """Draw all gameplay information."""

        pygame.draw.rect(
            self.screen,
            BLACK,
            (
                0,
                0,
                self.screen.get_width(),
                HUD_HEIGHT
            )
        )

        self.draw_score(score)
        self.draw_lives(lives)
        self.draw_level(level)
        self.draw_time(time_left)