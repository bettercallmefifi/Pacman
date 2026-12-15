import pygame

from pacman.ui.window import Window
from pacman.ui.screens.victory import VictoryScreen
from pacman.ui.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    FPS,
)


def main() -> None:
    """Test the victory screen."""

    window = Window(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        WINDOW_TITLE
    )

    victory = VictoryScreen(window.screen)
    clock = pygame.time.Clock()
    running = True

    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            victory.draw(15000, 10)

            window.refresh()
            clock.tick(FPS)

    finally:
        window.close()


if __name__ == "__main__":
    main()
