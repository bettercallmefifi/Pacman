import pygame
from pacman.ui.constants import CHEAT_KEYS
from pacman.ui.constants import (
    MENU_BACKGROUND,
    BUTTON_COLOR,
    BUTTON_BORDER,
    BUTTON_SHADOW,
    BUTTON_SELECTED,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
    INSTRUCTIONS_PANEL_WIDTH,
    INSTRUCTIONS_PANEL_HEIGHT,
    INSTRUCTIONS_PANEL_Y,
    INSTRUCTIONS_PANEL_RADIUS,
    INSTRUCTIONS_TITLE_FONT_SIZE,
    INSTRUCTIONS_SECTION_FONT_SIZE,
    INSTRUCTIONS_TEXT_FONT_SIZE,
    INSTRUCTIONS_ROW_SPACING,
    KEY_HEIGHT,
    KEY_RADIUS,
    KEY_SHADOW_OFFSET,
    KEY_SPACING,
    KEY_WIDTH,
    BLACK,
    WHITE,
    YELLOW,
    RED,
    BLUE,
    DARK_BLUE,
)


class InstructionsScreen:
    """Display the game instructions."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the instructions screen."""
        self.screen = screen

        self.title_font = pygame.font.Font(
            None,
            INSTRUCTIONS_TITLE_FONT_SIZE
        )

        self.section_font = pygame.font.Font(
            None,
            INSTRUCTIONS_SECTION_FONT_SIZE
        )

        self.text_font = pygame.font.Font(
            None,
            INSTRUCTIONS_TEXT_FONT_SIZE
        )

        self.show_cheats = False

    def get_panel_x(self) -> int:
        """Return the horizontal position of the panel."""

        return (
            self.screen.get_width() - INSTRUCTIONS_PANEL_WIDTH
        ) // 2
    
    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        x: int,
        y: int
    ) -> None:
        """Draw centered text."""

        title_surface = font.render(
            text,
            True,
            BUTTON_BORDER
        )

        title_rect = title_surface.get_rect(
            center=(x, y)
        )
        self.screen.blit(title_surface, title_rect)

    def draw_title(self) -> None:
        """Draw the instructions title."""

        self.draw_text(
            "HOW TO PLAY",
            self.title_font,
            self.screen.get_width() // 2,
            65
        )

    def draw_panel(self) -> None:
        """Draw the instructions panel."""

        x = self.get_panel_x()
        y = INSTRUCTIONS_PANEL_Y

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + 7,
                y + 7,
                INSTRUCTIONS_PANEL_WIDTH,
                INSTRUCTIONS_PANEL_HEIGHT
            ),
            border_radius=INSTRUCTIONS_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_COLOR,
            (
                x,
                y,
                INSTRUCTIONS_PANEL_WIDTH,
                INSTRUCTIONS_PANEL_HEIGHT
            ),
            border_radius=INSTRUCTIONS_PANEL_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (
                x,
                y,
                INSTRUCTIONS_PANEL_WIDTH,
                INSTRUCTIONS_PANEL_HEIGHT
            ),
            width=5,
            border_radius=INSTRUCTIONS_PANEL_RADIUS
        )

    def draw_key(
        self,
        text: str,
        x: int,
        y: int,
        width: int = KEY_WIDTH
    ) -> None:
        """Draw a keyboard key."""

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (
                x + KEY_SHADOW_OFFSET,
                y + KEY_SHADOW_OFFSET,
                width,
                KEY_HEIGHT
            ),
            border_radius=KEY_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_SELECTED,
            (x, y, width, KEY_HEIGHT),
            border_radius=KEY_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (x, y, width, KEY_HEIGHT),
            width=3,
            border_radius=KEY_RADIUS
        )

        self.draw_text(
            text,
            self.text_font,
            x + width // 2,
            y + KEY_HEIGHT // 2
        )

    def draw_wasd(self, x: int, y: int) -> None:
        """Draw the WASD keyboard controls."""

        step_x = KEY_WIDTH + KEY_SPACING
        step_y = KEY_HEIGHT + KEY_SPACING

        self.draw_key("W", x + step_x, y)

        self.draw_key("A", x, y + step_y)

        self.draw_key(
            "S", x + step_x, y + step_y
        )

        self.draw_key(
            "D", x + 2 * step_x, y + step_y
        )

    def draw_arrows(self, x: int, y: int) -> None:
        """Draw the arrow keyboard controls."""

        width = 100
        step_x = width + KEY_SPACING
        step_y = KEY_HEIGHT + KEY_SPACING

        self.draw_key("UP", x + step_x, y, width)

        self.draw_key("LEFT", x, y + step_y, width)

        self.draw_key(
            "DOWN", x + step_x, y + step_y, width
        )

        self.draw_key(
            "RIGHT", x + 2 * step_x, y + step_y, width
        )

    def draw_controls(self) -> None:
        """Draw the keyboard controls section."""

        x = self.get_panel_x()
        y = INSTRUCTIONS_PANEL_Y
        center_x = self.screen.get_width() // 2

        self.draw_text(
            "CONTROLS",
            self.section_font,
            center_x,
            y + 35
        )

        self.draw_arrows(x + 65, y + 80)

        self.draw_wasd(x + 490, y + 80)

        self.draw_key(
            "ESC", x + 830, y + 80, 120
        )

        self.draw_text(
            "Pause / Resume",
            self.text_font,
            x + 1160,
            y + 107
        )

        self.draw_key(
            "ENTER", x + 830, y + 155, 120
        )

        self.draw_text(
            "Confirm selection",
            self.text_font,
            x + 1160,
            y + 182
        )

        self.draw_text(
            "Use arrow keys or WASD to move Pac-Man.",
            self.text_font,
            center_x,
            y + 240
        )

    def draw_separator(self, y: int) -> None:
        """Draw a horizontal section separator."""

        x = self.get_panel_x()

        pygame.draw.line(
            self.screen,
            BUTTON_BORDER,
            (x + 40, y),
            (x + INSTRUCTIONS_PANEL_WIDTH - 40, y),
            3
        )

    def draw_pacman_icon(self, x: int, y: int) -> None:
        """Draw a small Pac-Man illustration."""

        radius = 18

        pygame.draw.circle(
            self.screen,
            YELLOW,
            (x, y),
            radius
        )

        pygame.draw.polygon(
            self.screen,
            BUTTON_COLOR,
            [
                (x, y),
                (x + radius, y - 13),
                (x + radius, y + 13)
            ]
        )

    def draw_pacgum_icon(
        self,
        x: int,
        y: int,
        super_pacgum: bool = False
    ) -> None:
        """Draw a normal or super pacgum."""

        radius = 12 if super_pacgum else 5

        pygame.draw.circle(
            self.screen,
            WHITE,
            (x, y),
            radius
        )

    def draw_ghost_icon(
        self,
        x: int,
        y: int,
        edible: bool = False
    ) -> None:
        """Draw a normal or edible ghost."""

        radius = 16

        color = DARK_BLUE if edible else RED

        pygame.draw.circle(
            self.screen,
            color,
            (x, y),
            radius
        )
        pygame.draw.rect(
            self.screen,
            color,
            (
                x - radius,
                y,
                radius * 2,
                radius
            )
        )
        pygame.draw.circle(
            self.screen,
            WHITE,
            (
                x - 5,
                y - 4
            ),
            4
        )
        pygame.draw.circle(
            self.screen,
            WHITE,
            (
                x + 5,
                y - 4
            ),
            4
        )
        pygame.draw.circle(
            self.screen,
            BLUE,
            (
                x - 5,
                y - 4
            ),
            1
        )
        pygame.draw.circle(
            self.screen,
            BLUE,
            (
                x + 5,
                y - 4
            ),
            1
        )

    def draw_rules(self) -> None:
        """Display the game rules."""

        x = self.get_panel_x()
        y = INSTRUCTIONS_PANEL_Y
        center_x = self.screen.get_width() // 2

        self.draw_separator(y + 275)

        self.draw_text(
            "GAME RULES",
            self.section_font,
            center_x,
            y + 310
        )

        rules = [
            "Collect all pacgums to complete the level.",
            "Pacgums increase your score.",
            "Super pacgums make ghosts temporarily edible.",
            "Avoid ghosts or you will lose a life.",
            "Catch edible ghosts to earn extra points."
        ]

        for i, rule in enumerate(rules):
            row_y = y + 365 + i * INSTRUCTIONS_ROW_SPACING

            self.draw_text(
                rule,
                self.text_font,
                x + 750,
                row_y
            )

            if i == 0:
                self.draw_pacman_icon(x + 150, row_y)
            elif i == 1:
                self.draw_pacgum_icon(x + 150, row_y)
            elif i == 2:
                self.draw_pacgum_icon(x + 150, row_y, True)
            elif i == 3:
                self.draw_ghost_icon(x + 150, row_y)
            elif i == 4:
                self.draw_ghost_icon(x + 150, row_y, True)

    def draw_objective(self) -> None:
        """Display the objective of the game."""

        y = INSTRUCTIONS_PANEL_Y
        center_x = self.screen.get_width() // 2

        self.draw_separator(y + 630)

        self.draw_text(
            "OBJECTIVE",
            self.section_font,
            center_x,
            y + 665
        )

        self.draw_text(
            "Complete all levels before time runs out.",
            self.text_font,
            center_x,
            y + 705
        )

        self.draw_text(
            "Protect your lives and achieve the highest score!",
            self.text_font,
            center_x,
            y + 735
        )

    def draw_back_button(self) -> None:
        """Draw the return button."""

        x = (
            self.screen.get_width() - BUTTON_WIDTH
        ) // 2

        y = INSTRUCTIONS_PANEL_Y + INSTRUCTIONS_PANEL_HEIGHT + 25

        pygame.draw.rect(
            self.screen,
            BUTTON_SHADOW,
            (x + 7, y + 7, BUTTON_WIDTH, BUTTON_HEIGHT),
            border_radius=BUTTON_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_SELECTED,
            (x, y, BUTTON_WIDTH, BUTTON_HEIGHT),
            border_radius=BUTTON_RADIUS
        )

        pygame.draw.rect(
            self.screen,
            BUTTON_BORDER,
            (x, y, BUTTON_WIDTH, BUTTON_HEIGHT),
            width=5,
            border_radius=BUTTON_RADIUS
        )

        self.draw_text(
            "BACK TO MENU",
            self.section_font,
            x + BUTTON_WIDTH // 2,
            y + BUTTON_HEIGHT // 2
        )

        self.draw_text(
            "Press ESC or ENTER",
            self.text_font,
            self.screen.get_width() // 2,
            y + BUTTON_HEIGHT + 35
        )

    def toggle_page(self) -> None:
        """Switch between normal and cheat instructions."""

        self.show_cheats = not self.show_cheats

    def reset(self) -> None:
        """Reset the instructions page."""

        self.show_cheats = False

    def draw_cheat_instructions(self) -> None:
        """Display the available cheat controls."""

        self.screen.fill(MENU_BACKGROUND)

        self.draw_title()
        self.draw_panel()

        title_font = pygame.font.Font(None, 60)
        text_font = pygame.font.Font(None, 40)

        center_x = self.screen.get_width() // 2

        self.draw_text(
            "CHEAT CONTROLS",
            title_font,
            center_x,
            220
        )

        for i, (key, description) in enumerate(CHEAT_KEYS):
            y = 320 + i * 75

            self.draw_text(
                f"{key}  -  {description}",
                text_font,
                center_x,
                y
            )

        self.draw_text(
            "Enable cheat mode with F1 first",
            text_font,
            center_x,
            800
        )

        self.draw_back_button()

        self.draw_text(
            "TAB: Normal controls",
            text_font,
            center_x,
            1080
        )

    def draw(self) -> None:
        """Draw the instructions screen."""

        if self.show_cheats:
            self.draw_cheat_instructions()
            return

        self.screen.fill(MENU_BACKGROUND)
        self.draw_title()
        self.draw_panel()
        self.draw_controls()
        self.draw_rules()
        self.draw_objective()
        self.draw_back_button()

        font = pygame.font.Font(None, 40)

        self.draw_text(
            "TAB: Cheat controls",
            font,
            self.screen.get_width() // 2,
            1080
        )
