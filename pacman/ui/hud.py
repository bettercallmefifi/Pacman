import pygame

from pacman.ui.constants import (
    BLACK,
    WHITE,
    YELLOW,
    RED,
    BLUE,
    HUD_HEIGHT,
    HUD_LABEL_FONT_SIZE,
    HUD_VALUE_FONT_SIZE,
    CHEAT_FONT_SIZE,
    CHEAT_ACTIVE_COLOR,
    CHEAT_INACTIVE_COLOR,
    MAX_VISIBLE_LIVES,
)
from pacman.ui.game_view_data import GameViewData


class HUD:
    """Display gameplay information."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the HUD."""

        self.screen = screen

        self.label_font = pygame.font.Font(
            None, HUD_LABEL_FONT_SIZE
        )

        self.value_font = pygame.font.Font(
            None, HUD_VALUE_FONT_SIZE
        )

        self.cheat_font = pygame.font.Font(
            None, CHEAT_FONT_SIZE
        )

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        x: int,
        y: int
    ) -> None:
        """Draw centered text."""

        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(x, y))
        self.screen.blit(surface, rect)

    def draw_score(self, score: int) -> None:
        """Display the current score."""

        x = self.screen.get_width() // 8

        self.draw_text(
            "SCORE", self.label_font, WHITE, x, 15
        )

        self.draw_text(
            f"{score:05d}", self.value_font, YELLOW, x, 48
        )

    def draw_lives(self, lives: int) -> None:
        """Display remaining lives without overflowing."""

        x = self.screen.get_width() * 3 // 8

        self.draw_text(
            "LIVES", self.label_font, WHITE, x, 15
        )

        visible = min(max(0, lives), MAX_VISIBLE_LIVES)
        extra = max(0, lives - MAX_VISIBLE_LIVES)

        spacing = 35
        radius = 13

        start_x = x - (visible - 1) * spacing // 2

        if extra:
            start_x -= 25

        for i in range(visible):
            cx = start_x + i * spacing
            cy = 48

            pygame.draw.circle(
                self.screen, YELLOW, (cx, cy), radius
            )

            pygame.draw.polygon(
                self.screen,
                BLACK,
                [
                    (cx, cy),
                    (cx + radius, cy - 8),
                    (cx + radius, cy + 8)
                ]
            )

        if extra:
            self.draw_text(
                f"+{extra}",
                self.cheat_font,
                YELLOW,
                start_x + visible * spacing + 10,
                48
            )

    def draw_level(self, level: int) -> None:
        """Display the current level."""

        x = self.screen.get_width() * 5 // 8

        self.draw_text(
            "LEVEL", self.label_font, WHITE, x, 15
        )

        self.draw_text(
            f"{level:02d}", self.value_font, YELLOW, x, 48
        )

    def draw_time(self, time_left: int) -> None:
        """Display the remaining time."""

        x = self.screen.get_width() * 7 // 8

        time_left = max(0, time_left)

        minutes = time_left // 60
        seconds = time_left % 60

        color = RED if time_left <= 30 else YELLOW

        self.draw_text(
            "TIME", self.label_font, WHITE, x, 15
        )

        self.draw_text(
            f"{minutes:02d}:{seconds:02d}",
            self.value_font,
            color,
            x,
            48
        )

    def draw_cheats(self, data: GameViewData) -> None:
        """Display cheat mode and active effects."""

        width = self.screen.get_width()

        pygame.draw.line(
            self.screen,
            BLUE,
            (0, 70),
            (width, 70),
            2
        )

        mode = "ON" if data.cheat_enabled else "OFF"

        color = (
            CHEAT_ACTIVE_COLOR
            if data.cheat_enabled
            else CHEAT_INACTIVE_COLOR
        )

        self.draw_text(
            f"CHEAT MODE: {mode}",
            self.cheat_font,
            color,
            width // 8,
            85
        )

        effects = [
            ("INVINCIBLE", data.invincible),
            ("GHOSTS FROZEN", data.ghosts_frozen),
            ("SPEED BOOST", data.speed_boost),
        ]

        for i, (name, active) in enumerate(effects):
            color = (
                CHEAT_ACTIVE_COLOR
                if active and data.cheat_enabled
                else CHEAT_INACTIVE_COLOR
            )

            self.draw_text(
                name,
                self.cheat_font,
                color,
                width * (3 + i * 2) // 8,
                85
            )

    def draw(self, data: GameViewData) -> None:
        """Draw all gameplay information."""

        pygame.draw.rect(
            self.screen,
            BLACK,
            (0, 0, self.screen.get_width(), HUD_HEIGHT)
        )

        self.draw_score(data.score)
        self.draw_lives(data.lives)
        self.draw_level(data.level)
        self.draw_time(data.time_left)
        self.draw_cheats(data)
