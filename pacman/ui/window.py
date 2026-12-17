import pygame


class Window:
    """Manage the graphical window of Pac-Man."""

    def __init__(self, width: int, height: int,
                 title: str) -> None:
        """Initialize Pygame and create the window."""
        self.width = width
        self.height = height
        self.title = title

        pygame.init()

        display_info = pygame.display.Info()

        scale = min(
            display_info.current_w * 0.90 / width,
            display_info.current_h * 0.85 / height
        )

        self.display_width = int(width * scale)
        self.display_height = int(height * scale)

        self.display = pygame.display.set_mode(
            (self.display_width, self.display_height)
        )

        self.screen = pygame.Surface((width, height))

        pygame.display.set_caption(self.title)

    def clear(self, color: tuple[int, int, int]) -> None:
        """Fill the logical surface with the given color."""
        self.screen.fill(color)

    def refresh(self) -> None:
        """Scale and display the current frame."""
        pygame.transform.scale(
            self.screen,
            (self.display_width, self.display_height),
            self.display
        )

        pygame.display.flip()

    def close(self) -> None:
        """Release Pygame resources."""
        pygame.quit()
