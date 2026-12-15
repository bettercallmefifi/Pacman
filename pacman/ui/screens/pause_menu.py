import pygame
from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_BORDER,
    BUTTON_SHADOW,
    PAUSE_PANEL_WIDTH,
    PAUSE_PANEL_HEIGHT,
    PAUSE_PANEL_RADIUS,
    BUTTON_COLOR,
    BUTTON_SELECTED,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_SPACING,
    BUTTON_RADIUS,
)


class PauseMenu:
    """Initialize the pause screen."""
    def __init__(self, screen: pygame.Surface) -> None:
        """initialize the menu."""
        self.screen = screen
        self.options = [
            "RESUME",
            "MAIN MENU"
        ]
        self.selected_index = 0
        self.title_font = pygame.font.Font(None, 100)
        self.option_font = pygame.font.Font(None, 50)

    def draw_overlay(self) -> None:
        """Draw a transparent dark overlay."""
        overlay = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )
        overlay.fill((0, 0, 0, 170))
        self.screen.blit(overlay, (0, 0))

    def draw_panel(self) -> None:
        """Draw the centred pause menu panel."""
        x = (
            self.screen.get_width() - PAUSE_PANEL_WIDTH
        ) // 2
        y = (
            self.screen.get_height() - PAUSE_PANEL_HEIGHT
        ) // 2
        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                PAUSE_PANEL_WIDTH,
                PAUSE_PANEL_HEIGHT
            ),
            border_radius=PAUSE_PANEL_RADIUS
        )
        pygame.draw.rect(
            self.screen,
            MENU_BACKGROUND,
            (
                x,
                y,
                PAUSE_PANEL_WIDTH,
                PAUSE_PANEL_HEIGHT
            ),
            border_radius=PAUSE_PANEL_RADIUS
        )
        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                PAUSE_PANEL_WIDTH,
                PAUSE_PANEL_HEIGHT
            ),
            width=5,
            border_radius=PAUSE_PANEL_RADIUS
        )

    def draw_title(self) -> None:
        title_surface = self.title_font.render(
            "PAUSED",
            True,
            BUTTON_BORDER
        )
        panel_y = (
            self.screen.get_height() - PAUSE_PANEL_HEIGHT
        ) // 2
        title_rect = title_surface.get_rect(
            center=(
                self.screen.get_width() // 2,
                panel_y + 90
            )
        )
        self.screen.blit(title_surface, title_rect)

    def draw_button(
        self,
        text: str,
        x: int,
        y: int,
        selected: bool
    ) -> None:
        """Draw a menu button."""

        if selected:
            color = BUTTON_SELECTED
        else:
            color = BUTTON_COLOR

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
            color,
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

        text_surface = self.option_font.render(
            text,
            True,
            BUTTON_BORDER
        )

        text_rect = text_surface.get_rect(
            center=(
                x + BUTTON_WIDTH // 2,
                y + BUTTON_HEIGHT // 2
            )
        )

        self.screen.blit(text_surface, text_rect)

    def draw_options(self) -> None:
        """Draw all pause menu options."""

        x = (
            self.screen.get_width() - BUTTON_WIDTH
        ) // 2

        panel_y = (
            self.screen.get_height() - PAUSE_PANEL_HEIGHT
        ) // 2

        for i, option in enumerate(self.options):
            y = (
                panel_y + 190
                + i * (BUTTON_HEIGHT + BUTTON_SPACING)
            )

            selected = i == self.selected_index

            self.draw_button(option, x, y, selected)

    def draw(self) -> None:
        """Draw the pause menu."""
        self.draw_overlay()
        self.draw_panel()
        self.draw_title()
        self.draw_options()

    def move_up(self) -> None:
        """Select the previous option."""
        self.selected_index = (
            self.selected_index - 1
        ) % len(self.options)

    def move_down(self) -> None:
        """Select the next option."""
        self.selected_index = (
            self.selected_index + 1
        ) % len(self.options)

    def get_selected_option(self) -> str:
        """Return the selected option."""
        return self.options[self.selected_index]

    def reset(self) -> None:
        """Reset the selected option."""
        self.selected_index = 0
