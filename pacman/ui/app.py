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



    def handle_events(self) -> None:
        for event in pygame.event.get():
            direction = self.input_manager.get_direction(
                event
            )
            if direction is not None:
                self.player_direction = direction
            if event.type == pygame.QUIT:
                self.stop()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.stop()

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

                self.window.refresh()
                self.clock.tick(FPS)

        finally:    
            self.window.close()

    def stop(self) -> None:
        """Stop the application loop."""
        self.running = False

