
import pygame

from pacman.ui.window import Window
from pacman.ui.hud import HUD
from pacman.ui.game_view_data import GameViewData
from pacman.ui.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    FPS,
    BLACK,
)


def main() -> None:
    """Test the HUD independently."""
    window = Window(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        WINDOW_TITLE,
    )

    hud = HUD(window.screen)
    clock = pygame.time.Clock()

    data = GameViewData(
        score=1500,
        lives=6,
        level=3,
        time_left=120,
        player_row=0,
        player_col=0,
        player_direction="RIGHT",
        maze=[],
        pacgums=[],
        super_pacgums=[],
        ghosts=[],
        cheat_enabled=True,
        invincible=True,
        ghosts_frozen=False,
        speed_boost=True,
    )

    running = True

    try:
        while running:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            window.clear(BLACK)
            hud.draw(data)
            window.refresh()

    finally:
        window.close()


if __name__ == "__main__":
    main()
