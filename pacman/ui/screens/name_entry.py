import pygame
from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_COLOR,
    BUTTON_BORDER,
    BUTTON_SHADOW,
    BUTTON_SELECTED,
    NAME_ENTRY_INPUT_FONT_SIZE,
    NAME_ENTRY_PANEL_HEIGHT,
    NAME_ENTRY_PANEL_RADIUS,
    NAME_ENTRY_PANEL_WIDTH,
    NAME_ENTRY_PANEL_Y,
    NAME_ENTRY_SCORE_FONT_SIZE,
    NAME_ENTRY_TEXT_FONT_SIZE,
    NAME_ENTRY_TITLE_FONT_SIZE,
    NAME_INPUT_HEIGHT,
    NAME_INPUT_RADIUS,
    NAME_INPUT_WIDTH,
    NAME_INPUT_Y,
    MAX_NAME_LENGTH,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
    BUTTON_DISABLED,
    BUTTON_DISABLED_SHADOW,
    NAME_ENTRY_BUTTON_Y,
)


class NameEntryScreen:
    """Manage the player name entry screen."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the name entry screen."""

        self.screen = screen
        self.name = ""
        self.max_length = MAX_NAME_LENGTH

        self.title_font = pygame.font.Font(
            None, NAME_ENTRY_TITLE_FONT_SIZE
        )

        self.score_font = pygame.font.Font(
            None, NAME_ENTRY_SCORE_FONT_SIZE
        )

        self.text_font = pygame.font.Font(
            None, NAME_ENTRY_TEXT_FONT_SIZE
        )

        self.input_font = pygame.font.Font(
            None, NAME_ENTRY_INPUT_FONT_SIZE
        )

    def handle_input(self, event: pygame.event.Event) -> None:
        """Process player name keyboard input."""

        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_BACKSPACE:
            self.name = self.name[:-1]
            return

        char = event.unicode

        if not (char.isascii() and (char.isalnum() or char == " ")):
            return
        
        if len(self.name) + len(char) > self.max_length:
            return

        self.name += char

    def is_valid_name(self) -> bool:
        """Check whether the player name is valid."""

        if not self.name.strip():
            return False

        if len(self.name) > self.max_length:
            return False

        for char in self.name:
            if not (char.isascii() and (char.isalnum() or char == " ")):
                return False

        return True
    
    def get_name(self) -> str:
        """Return the player name."""

        return self.name.strip()

    def reset(self) -> None:
        """Clear the previous player name."""

        self.name = ""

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

    def draw_title(self) -> None:
        """Draw the name entry title."""

        self.draw_text(
            "ENTER YOUR NAME",
            self.title_font,
            self.screen.get_width() // 2,
            110
        )

    def draw_panel(self) -> None:
        """Draw the name entry panel."""

        x = (
            self.screen.get_width() - NAME_ENTRY_PANEL_WIDTH
        ) // 2

        y = NAME_ENTRY_PANEL_Y

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                NAME_ENTRY_PANEL_WIDTH,
                NAME_ENTRY_PANEL_HEIGHT
            ),
            border_radius=NAME_ENTRY_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_COLOR,
            (
                x,
                y,
                NAME_ENTRY_PANEL_WIDTH,
                NAME_ENTRY_PANEL_HEIGHT
            ),
            border_radius=NAME_ENTRY_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                NAME_ENTRY_PANEL_WIDTH,
                NAME_ENTRY_PANEL_HEIGHT
            ),
            width=5,
            border_radius=NAME_ENTRY_PANEL_RADIUS
        )
        
    def draw_score(self, score: int) -> None:
        """Display the final score."""

        x = self.screen.get_width() // 2

        self.draw_text(
            "FINAL SCORE",
            self.text_font,
            x,
            320
        )

        self.draw_text(
            f"{score:05d}",
            self.score_font,
            x,
            430
        )
        
    def draw_input_box(self) -> None:
        """Draw the player name input box."""

        x = (
            self.screen.get_width() - NAME_INPUT_WIDTH
        ) // 2

        y = NAME_INPUT_Y

        rect = (
            x,
            y,
            NAME_INPUT_WIDTH,
            NAME_INPUT_HEIGHT
        )

        # Draw the background
        pygame.draw.rect(
            self.screen,
            BUTTON_SELECTED,
            rect,
            border_radius=NAME_INPUT_RADIUS
        )

        # Draw the border
        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            rect,
            width=5,
            border_radius=NAME_INPUT_RADIUS
        )

        # Manage the blinking cursor
        if pygame.time.get_ticks() % 1000 < 500:
            text = self.name + "|"
        else:
            text = self.name

        # Display the name and cursor
        self.draw_text(
            text,
            self.input_font,
            x + NAME_INPUT_WIDTH // 2,
            y + NAME_INPUT_HEIGHT // 2
        )

    def draw_character_counter(self) -> None:
        """Display the current name length."""

        counter = f"{len(self.name)}/{self.max_length}"

        x = self.screen.get_width() // 2 + 360
        y = NAME_INPUT_Y + NAME_INPUT_HEIGHT + 40

        self.draw_text(
            counter,
            self.text_font,
            x,
            y
        )

    def draw_input_label(self) -> None:
        """Display the player name label."""

        self.draw_text(
            "PLAYER NAME",
            self.text_font,
            self.screen.get_width() // 2,
            NAME_INPUT_Y - 40
        )

    def draw_hint(self) -> None:
        """Display the name input instructions."""

        self.draw_text(
            "Letters, numbers and spaces only",
            self.text_font,
            self.screen.get_width() // 2,
            790
        )

    def draw_save_button(self) -> None:
        """Draw the save score button."""

        x = (
            self.screen.get_width() - BUTTON_WIDTH
        ) // 2

        y = NAME_ENTRY_BUTTON_Y

        if self.is_valid_name():
            color = BUTTON_SELECTED
            shadow = BUTTON_SHADOW
        else:
            color = BUTTON_DISABLED
            shadow = BUTTON_DISABLED_SHADOW

        pygame.draw.rect(
            self.screen,
            shadow,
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

        self.draw_text(
            "SAVE SCORE",
            self.text_font,
            x + BUTTON_WIDTH // 2,
            y + BUTTON_HEIGHT // 2
        )

    def draw_save_hint(self) -> None:
        """Display the save instructions."""

        if self.is_valid_name():
            text = "Press ENTER to save"
        else:
            text = "Enter a valid name"

        self.draw_text(
            text,
            self.text_font,
            self.screen.get_width() // 2,
            1035
        )

    def draw(self, score: int) -> None:
        """Draw the name entry screen."""

        self.screen.fill(MENU_BACKGROUND)

        self.draw_title()
        self.draw_panel()
        self.draw_score(score)
        self.draw_input_label()
        self.draw_input_box()
        self.draw_character_counter()
        self.draw_hint()
        self.draw_save_button()
        self.draw_save_hint()