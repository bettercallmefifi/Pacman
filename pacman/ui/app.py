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
    BLUE,
)
from pacman.ui.input import InputManager
from pacman.ui.renderer import Renderer
from mazegenerator import MazeGenerator
from pacman.ui.state import ScreenState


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



    def handle_events(self) -> None:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.stop()
                return
            self.handle_screen_events(event)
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
        """Handle tansitions between application screens"""

        if event.type != pygame.KEYDOWN:
            return

        if self.screen_state == ScreenState.MAIN_MENU:
            if event.key == pygame.K_RETURN:
                self.screen_state = ScreenState.PLAYING
        elif self.screen_state == ScreenState.PLAYING:
            if event.key == pygame.K_ESCAPE:
                self.screen_state = ScreenState.PAUSED
        elif self.screen_state == ScreenState.PAUSED:
            if event.key == pygame.K_ESCAPE:
                self.screen_state = ScreenState.PLAYING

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

    def render(self) -> None:
        """Render the active application screen."""
        if self.screen_state == ScreenState.MAIN_MENU:
            self.window.clear(BLUE)

        elif self.screen_state == ScreenState.PLAYING:
            self.draw_game()

        elif self.screen_state == ScreenState.PAUSED:
            self.window.clear(RED)