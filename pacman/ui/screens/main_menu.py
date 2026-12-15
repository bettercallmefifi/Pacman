import pygame
from pacman.ui.resources import asset_path
from pacman.ui.constants import (
    BUTTON_BORDER,
    BUTTON_COLOR,
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
    BUTTON_SELECTED,
    BUTTON_SHADOW,
    BUTTON_SPACING,
    BUTTON_WIDTH,
    MENU_BACKGROUND,
)


class MainMenu:
    """Manage the main menu screen."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the main menu."""
        self.screen = screen
        logo_path = asset_path("images/pacman_reference.png")

        image = pygame.image.load(str(logo_path)).convert()

        width, height = image.get_size()

        logo_area = pygame.Rect(
            0,
            height * 110 // 535,
            width,
            height * 218 // 535
        )

        self.logo = image.subsurface(logo_area)

        logo_width = 880
        logo_height = (
            self.logo.get_height() * logo_width
            // self.logo.get_width()
        )

        self.logo = pygame.transform.scale(
            self.logo,
            (logo_width, logo_height)
        )
        self.options = [
            "PLAY",
            "HIGHSCORES",
            "INSTRUCTIONS",
            "EXIT"
        ]
        self.selected_index = 0
        self.option_font = pygame.font.Font(None, 50)

    def draw(self) -> None:
        """Draw the main menu."""
        self.screen.fill(MENU_BACKGROUND)

        x = (
            self.screen.get_width()
            - self.logo.get_width()
        ) // 2

        self.screen.blit(self.logo, (x, 100))

        x = (self.screen.get_width() - BUTTON_WIDTH) // 2

        for i, option in enumerate(self.options):
            y = 360 + i * (BUTTON_HEIGHT + BUTTON_SPACING)
            selected = i == self.selected_index
            self.draw_button(option, x, y, selected)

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

    def move_up(self) -> None:
        """Select the previous menu option."""
        self.selected_index = (
            self.selected_index - 1
        ) % len(self.options)

    def move_down(self) -> None:
        """Select the next menu option."""
        self.selected_index = (
            self.selected_index + 1
        ) % len(self.options)

    def get_selected_option(self) -> str:
        """Return the currently selected menu option."""
        return self.options[self.selected_index]
