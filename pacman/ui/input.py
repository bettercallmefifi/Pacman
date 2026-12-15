import pygame

from pacman.ui.cheat_command import CheatCommand


class InputManager:
    """Manage player keyboard input."""

    def get_direction(
        self,
        event: pygame.event.Event
    ) -> str | None:
        """Return the requested movement direction."""

        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            return "UP"

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            return "DOWN"

        elif event.key in (pygame.K_LEFT, pygame.K_a):
            return "LEFT"

        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            return "RIGHT"

        return None

    def get_cheat_command(
        self,
        event: pygame.event.Event
    ) -> CheatCommand | None:
        """Return the requested cheat command."""

        if event.type != pygame.KEYDOWN:
            return None

        cheat_keys = {
            pygame.K_F1: CheatCommand.TOGGLE_MODE,
            pygame.K_F2: CheatCommand.TOGGLE_INVINCIBILITY,
            pygame.K_F3: CheatCommand.ADD_LIFE,
            pygame.K_F4: CheatCommand.SKIP_LEVEL,
            pygame.K_F5: CheatCommand.TOGGLE_FREEZE,
            pygame.K_F6: CheatCommand.TOGGLE_SPEED,
        }

        return cheat_keys.get(event.key)
