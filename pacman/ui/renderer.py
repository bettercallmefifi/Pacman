from pacman.ui.constants import (
    CELL_SIZE,
    YELLOW,
    BLUE,
    WHITE,
    BLACK,
    WALL_THICKNESS,
    PACGUM_RADIUS,
    SUPER_PACGUM_RADIUS,
    DARK_BLUE,
    HUD_HEIGHT,
    MAZE_MARGIN,
)
import pygame


class Renderer:
    """Render the graphical elements of Pac-Man."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the renderer."""

        self.screen = screen

        self.cell_size = CELL_SIZE

        self.offset_x = 0
        self.offset_y = 0

        self.wall_thickness = WALL_THICKNESS
        self.pacgum_radius = PACGUM_RADIUS
        self.super_pacgum_radius = SUPER_PACGUM_RADIUS

    def draw_player(self, row: int, col: int, direction: str) -> None:
        """Draw Pac-Man at the given maze position."""

        x, y = self.cell_center(row, col)
        radius = max(1, self.cell_size // 3)
        mouth = radius * 3 // 4

        pygame.draw.circle(
            self.screen,
            YELLOW,
            (x, y),
            radius
        )
        if direction == "RIGHT":
            points = [
                (x, y),
                (x + radius, y - mouth),
                (x + radius, y + mouth)
            ]
        elif direction == "LEFT":
            points = [
                (x, y),
                (x - radius, y - mouth),
                (x - radius, y + mouth)
            ]
        elif direction == "UP":
            points = [
                (x, y),
                (x - mouth, y - radius),
                (x + mouth, y - radius)
            ]
        elif direction == "DOWN":
            points = [
                (x, y),
                (x - mouth, y + radius),
                (x + mouth, y + radius)
            ]
        else:
            return

        pygame.draw.polygon(
            self.screen,
            BLACK,
            points
        )

    def draw_wall(
        self,
        row: int,
        col: int,
        side: str
    ) -> None:
        """Draw a wall on the specified side of a cell."""

        x, y = self.cell_origin(row, col)

        size = self.cell_size
        thickness = self.wall_thickness

        if side == "N":
            rect = (x, y, size, thickness)

        elif side == "S":
            rect = (
                x,
                y + size - thickness,
                size,
                thickness
            )

        elif side == "E":
            rect = (
                x + size - thickness,
                y,
                thickness,
                size
            )

        elif side == "W":
            rect = (x, y, thickness, size)

        else:
            return

        pygame.draw.rect(self.screen, BLUE, rect)

    def draw_maze(
        self,
        maze: list[list[int]]
    ) -> None:
        """Draw all the walls of the maze."""
        for row, cells in enumerate(maze):
            for col, walls in enumerate(cells):
                if walls & 1:
                    self.draw_wall(row, col, "N")
                if walls & 2:
                    self.draw_wall(row, col, "E")
                if walls & 4:
                    self.draw_wall(row, col, "S")
                if walls & 8:
                    self.draw_wall(row, col, "W")

    def cell_center(
        self,
        row: int,
        col: int
    ) -> tuple[int, int]:
        """Return the center position of a maze cell."""

        x, y = self.cell_origin(row, col)

        return (
            x + self.cell_size // 2,
            y + self.cell_size // 2
        )

    def draw_pacgum(self, row: int, col: int) -> None:
        """Draw a normal pacgum."""

        x, y = self.cell_center(row, col)

        pygame.draw.circle(
            self.screen,
            WHITE,
            (x, y),
            self.pacgum_radius
        )

    def draw_super_pacgum(self, row: int, col: int) -> None:
        """Draw a super pacgum."""

        x, y = self.cell_center(row, col)

        pygame.draw.circle(
            self.screen,
            WHITE,
            (x, y),
            self.super_pacgum_radius
        )

    def draw_ghost(
        self,
        row: int,
        col: int,
        color: tuple[int, int, int],
        edible: bool
    ) -> None:
        """Draw a ghost according to its current state."""

        x, y = self.cell_center(row, col)

        radius = max(1, self.cell_size // 4)

        eye_offset_x = max(1, radius // 3)
        eye_offset_y = max(1, radius // 4)
        eye_radius = max(1, radius // 4)
        pupil_radius = max(1, eye_radius // 4)

        if edible:
            body_color = DARK_BLUE
        else:
            body_color = color

        pygame.draw.circle(
            self.screen,
            body_color,
            (x, y),
            radius
        )

        pygame.draw.rect(
            self.screen,
            body_color,
            (
                x - radius,
                y,
                radius * 2,
                radius
            )
        )

        for offset in (-eye_offset_x, eye_offset_x):
            eye_center = (
                x + offset,
                y - eye_offset_y
            )

            pygame.draw.circle(
                self.screen,
                WHITE,
                eye_center,
                eye_radius
            )

            pygame.draw.circle(
                self.screen,
                BLUE,
                eye_center,
                pupil_radius
            )

    def set_maze_position(self, rows: int, cols: int) -> None:
        """Calculate maze dimensions and rendering position."""

        if rows <= 0 or cols <= 0:
            raise ValueError("Invalid maze dimensions")

        available_width = (
            self.screen.get_width() - 2 * MAZE_MARGIN
        )

        available_height = (
            self.screen.get_height()
            - HUD_HEIGHT
            - 2 * MAZE_MARGIN
        )

        cell_width = available_width // cols
        cell_height = available_height // rows

        self.cell_size = min(cell_width, cell_height)

        if self.cell_size < 1:
            raise ValueError("Maze is too large for the window")

        maze_width = cols * self.cell_size
        maze_height = rows * self.cell_size

        self.offset_x = (
            self.screen.get_width() - maze_width
        ) // 2

        self.offset_y = HUD_HEIGHT + (
            self.screen.get_height()
            - HUD_HEIGHT
            - maze_height
        ) // 2

        self.update_sizes()

    def cell_origin(
        self,
        row: int,
        col: int
    ) -> tuple[int, int]:
        """Return the top-left position of a maze cell."""

        x = col * self.cell_size + self.offset_x
        y = row * self.cell_size + self.offset_y

        return x, y

    def update_sizes(self) -> None:
        """Scale graphical elements according to cell size."""

        self.wall_thickness = max(
            1, self.cell_size * WALL_THICKNESS // CELL_SIZE
        )

        self.pacgum_radius = max(
            1, self.cell_size * PACGUM_RADIUS // CELL_SIZE
        )

        self.super_pacgum_radius = max(
            1, self.cell_size * SUPER_PACGUM_RADIUS // CELL_SIZE
        )
