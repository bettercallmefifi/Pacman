import pygame

from pacman.ui.window import Window
from pacman.ui.screens.game_over import GameOverScreen
from pacman.ui.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
)
from pacman.ui.screens.victory import VictoryScreen


def main() -> None:
    """Test the game over screen."""

    window = Window(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        WINDOW_TITLE
    )

    victory = VictoryScreen(window.screen)
    game_over = GameOverScreen(window.screen)
    clock = pygame.time.Clock()
    running = True

    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            victory.draw(15000, 10)
            game_over.draw(2500, 4)

            window.refresh()
            clock.tick(60)
    finally:
        window.close()


if __name__ == "__main__":
    main()
