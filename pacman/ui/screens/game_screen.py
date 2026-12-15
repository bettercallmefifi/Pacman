import pygame

from pacman.ui.renderer import Renderer
from pacman.ui.hud import HUD
from pacman.ui.game_view_data import GameViewData


class GameScreen:
    """Manage the gameplay screen rendering."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the gameplay screen."""

        self.screen = screen
        self.renderer = Renderer(screen)
        self.hud = HUD(screen)

    def prepare_maze(self, maze: list[list[int]]) -> None:
        """Prepare the maze rendering position."""

        if not maze or not maze[0]:
            raise ValueError("Invalid maze")

        rows = len(maze)
        cols = len(maze[0])

        self.renderer.set_maze_position(rows, cols)

    def draw(self, data: GameViewData) -> None:
        """Draw the gameplay screen."""

        self.renderer.draw_maze(data.maze)

        for row, col in data.pacgums:
            self.renderer.draw_pacgum(row, col)

        for row, col in data.super_pacgums:
            self.renderer.draw_super_pacgum(row, col)

        for row, col, color, edible in data.ghosts:
            self.renderer.draw_ghost(
                row, col, color, edible
            )

        self.renderer.draw_player(
            data.player_row,
            data.player_col,
            data.player_direction
        )

        self.hud.draw(data)
