import pygame
from pacman.ui.window import Window
from pacman.ui.hud import HUD
from pacman.ui.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BLACK,
    FPS,
)


def main() -> None:
    """Test the HUD independently."""

    window = Window(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        "HUD Test"
    )

    hud = HUD(window.screen)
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

            window.clear(BLACK)

            hud.draw(
                score=150,
                lives=3,
                level=1,
                time_left=165
            )

            window.refresh()
            clock.tick(FPS)

    finally:
        window.close()


if __name__ == "__main__":
    main()