from pacman.ui.window import Window
import pygame
from pacman.ui.constants import (
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    WINDOW_TITLE,
    FPS,
    BLACK,
    RED,
    PINK,
    CYAN,
    ORANGE,
)
from pacman.ui.input import InputManager
from pacman.ui.renderer import Renderer
from mazegenerator import MazeGenerator
from pacman.ui.state import ScreenState
from pacman.ui.screens.main_menu import MainMenu
from pacman.ui.screens.pause_menu import PauseMenu
from pacman.ui.hud import HUD
from pacman.ui.screens.highscores_screen import HighscoresScreen
from pacman.ui.screens.instructions_screen import InstructionsScreen


class App:
    """Manage the Pac-Man application."""

    def __init__(self) -> None:
        """Initialize the application."""
        self.window = Window(
            WINDOW_WIDTH,
            WINDOW_HEIGHT,
            WINDOW_TITLE,
        )
        self.running = True
        self.clock = pygame.time.Clock()
        self.input_manager = InputManager()
        self.renderer = Renderer(self.window.screen)
        self.maze_generator = MazeGenerator(
            size=(27, 15),
            perfect=False,
            seed=42
        )
        self.maze = self.maze_generator.maze
        self.renderer.set_maze_position(
            len(self.maze),
            len(self.maze[0])
        )

        self.hud = HUD(self.window.screen)

        self.score = 0
        self.lives = 3
        self.level = 1
        self.time_left = 180
        
        self.player_row = len(self.maze) // 2
        self.player_col = len(self.maze[0]) // 2

        self.player_direction = "RIGHT"
        rows = len(self.maze)
        cols = len(self.maze[0])

        self.ghosts = [
            (0, 0, RED, False),
            (0, cols - 1, PINK, False),
            (rows - 1, 0, CYAN, False),
            (rows - 1, cols - 1, ORANGE, True)
        ]
        self.super_pacgums = [
            (0, 0),
            (0, cols - 1),
            (rows - 1, 0),
            (rows - 1, cols - 1)
        ]
        self.pacgums = []
        for row, cells in enumerate(self.maze):
            for col, walls in enumerate(cells):
                if walls != 15:
                    if (row, col) not in self.super_pacgums:
                        self.pacgums.append((row, col))

        self.screen_state = ScreenState.MAIN_MENU
        self.main_menu = MainMenu(self.window.screen)
        self.pause_menu = PauseMenu(self.window.screen)
        self.highscores_screen = HighscoresScreen(
            self.window.screen
            )

        # remove after add Asmae's HighscoreManager
        self.highscores: list[tuple[str, int]] = [
            ("FIFI", 9850),
            ("ASMAE", 8700),
            ("PLAYER 3", 7500),
            ("PLAYER 4", 6200),
            ("PLAYER 5", 5000),
            ("PLAYER 6", 4200),
            ("PLAYER 7", 3500),
            ("PLAYER 8", 2800),
            ("PLAYER 9", 1500),
            ("PLAYER 10", 900)
        ]
        self.instructions_screen = InstructionsScreen(
            self.window.screen
        )

    def handle_events(self) -> None:
        """Process application events."""
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.stop()
                return
            self.handle_screen_events(event)
            if not self.running:
                return
            if self.screen_state != ScreenState.PLAYING:
                continue
            direction = self.input_manager.get_direction(
                event
            )
            if direction is not None:
                self.player_direction = direction

            if direction == "UP":
                if self.player_row > 0:
                    self.player_row -= 1
            elif direction == "DOWN":
                if self.player_row < len(self.maze) - 1:
                    self.player_row += 1
            elif direction == "LEFT":
                if self.player_col > 0:
                    self.player_col -= 1
            elif direction == "RIGHT":
                if self.player_col < len(self.maze[0]) - 1:
                    self.player_col += 1
                

    def run(self) -> None:
        """Execute the main application loop."""
        try:
            while self.running:
                self.handle_events()

                if not self.running:
                    break

                self.window.clear(BLACK)
                self.render()
                self.window.refresh()
                self.clock.tick(FPS)

        finally:    
            self.window.close()

    def stop(self) -> None:
        """Stop the application loop."""
        self.running = False

    def handle_screen_events(
        self,
        event: pygame.event.Event
    ) -> None:
        """Handle transitions between application screens."""
        if event.type != pygame.KEYDOWN:
            return

        if self.screen_state == ScreenState.MAIN_MENU:
            self.handle_main_menu_events(event)

        elif self.screen_state == ScreenState.PLAYING:
            if event.key == pygame.K_ESCAPE:
                self.pause_menu.reset()
                self.screen_state = ScreenState.PAUSED

        elif self.screen_state == ScreenState.PAUSED:
            self.handle_pause_menu_events(event)

        elif self.screen_state in (
            ScreenState.HIGHSCORES,
            ScreenState.INSTRUCTIONS
        ):
            if event.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                self.screen_state = ScreenState.MAIN_MENU

    def draw_game(self) -> None:
        """Render all gameplay elements."""
        self.renderer.draw_maze(self.maze) 
        for row, col in self.pacgums:
            self.renderer.draw_pacgum(row, col)
        
        for row, col in self.super_pacgums:
            self.renderer.draw_super_pacgum(row, col)               
        
        for row, col, color, edible in self.ghosts:
            self.renderer.draw_ghost(
                row,
                col,
                color,
                edible
            )
        
        self.renderer.draw_player(
            self.player_row,
            self.player_col,
            self.player_direction
        )
        self.hud.draw(
            self.score,
            self.lives,
            self.level,
            self.time_left
        )

    def render(self) -> None:
        """Render the active application screen."""
        if self.screen_state == ScreenState.MAIN_MENU:
            self.main_menu.draw()

        elif self.screen_state == ScreenState.PLAYING:
            self.draw_game()

        elif self.screen_state == ScreenState.PAUSED:
            self.draw_game()
            self.pause_menu.draw()

        elif self.screen_state == ScreenState.HIGHSCORES:
            self.highscores_screen.draw(self.highscores)

        elif self.screen_state == ScreenState.INSTRUCTIONS:
            self.instructions_screen.draw()

    def handle_main_menu_events(
        self,
        event: pygame.event.Event
    ) -> None:
        """Handle main menu keyboard events."""

        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_UP, pygame.K_w):
            self.main_menu.move_up()

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.main_menu.move_down()

        elif event.key == pygame.K_RETURN:
            option = self.main_menu.get_selected_option()
            if option == "PLAY":
                self.screen_state = ScreenState.PLAYING

            elif option == "HIGHSCORES":
                self.screen_state = ScreenState.HIGHSCORES

            elif option == "INSTRUCTIONS":
                self.screen_state = ScreenState.INSTRUCTIONS

            elif option == "EXIT":
                self.stop()

    def handle_pause_menu_events(
        self,
        event: pygame.event.Event
    ) -> None:
        """Handle pause menu keyboard events."""

        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_UP, pygame.K_w):
            self.pause_menu.move_up()

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.pause_menu.move_down()

        elif event.key == pygame.K_ESCAPE:
            self.screen_state = ScreenState.PLAYING

        elif event.key == pygame.K_RETURN:
            option = self.pause_menu.get_selected_option()

            if option == "RESUME":
                self.screen_state = ScreenState.PLAYING

            elif option == "MAIN MENU":
                self.screen_state = ScreenState.MAIN_MENU