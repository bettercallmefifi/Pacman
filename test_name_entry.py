import pygame

from pacman.ui.window import Window
from pacman.ui.screens.name_entry import NameEntryScreen
from pacman.ui.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    FPS,
)


def main() -> None:
    """Test the name entry screen."""

    window = Window(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        WINDOW_TITLE
    )

    name_entry = NameEntryScreen(window.screen)

    clock = pygame.time.Clock()
    running = True
    score = 15000

    try:
        while running:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key == pygame.K_RETURN:
                        if name_entry.is_valid_name():
                            print(
                                name_entry.get_name(),
                                score
                            )
                        else:
                            print("Invalid name")

                    else:
                        name_entry.handle_input(event)

            name_entry.draw(score)
            window.refresh()
            clock.tick(FPS)

    finally:
        window.close()


if __name__ == "__main__":
    main()
