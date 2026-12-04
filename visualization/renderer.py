"""Pygame renderer for the GridWorld demos."""

import pygame

from environments.grid_world import ACTION_NAMES


class GridWorldRenderer:
    def __init__(self, env, cell_size=76, panel_width=230):
        pygame.init()
        self.env = env
        self.cell_size = cell_size
        self.panel_width = panel_width
        self.width = env.cols * cell_size + panel_width
        self.height = env.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("RL-Demo | GridWorld")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 26)
        self.small_font = pygame.font.Font(None, 21)
        self.path = [env.get_state()]

    def reset_path(self):
        self.path = [self.env.get_state()]

    def add_position(self, position):
        if not self.path or self.path[-1] != position:
            self.path.append(position)

    def _text(self, text, x, y, font=None, color=(35, 40, 48)):
        surface = (font or self.font).render(str(text), True, color)
        self.screen.blit(surface, (x, y))

    def draw(self, episode=1, reward=0.0, last_action=None, paused=False):
        self.screen.fill((245, 247, 250))
        for row in range(self.env.rows):
            for col in range(self.env.cols):
                rect = pygame.Rect(
                    col * self.cell_size, row * self.cell_size,
                    self.cell_size, self.cell_size
                )
                position = (row, col)
                color = (255, 255, 255)
                if position in self.env.walls:
                    color = (75, 82, 95)
                elif position == self.env.goal:
                    color = (130, 205, 150)
                elif position == self.env.start:
                    color = (190, 215, 245)
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, (215, 220, 228), rect, 1)

        for position in self.path:
            row, col = position
            center = (col * self.cell_size + self.cell_size // 2,
                      row * self.cell_size + self.cell_size // 2)
            pygame.draw.circle(self.screen, (245, 190, 90), center, 5)

        row, col = self.env.goal
        self._text("G", col * self.cell_size + 30, row * self.cell_size + 25)
        row, col = self.env.start
        self._text("S", col * self.cell_size + 30, row * self.cell_size + 25)
        row, col = self.env.get_state()
        center = (col * self.cell_size + self.cell_size // 2,
                  row * self.cell_size + self.cell_size // 2)
        pygame.draw.circle(self.screen, (55, 115, 220), center, 19)
        pygame.draw.circle(self.screen, (255, 255, 255), center, 19, 2)

        panel_x = self.env.cols * self.cell_size + 20
        self._text("GridWorld", panel_x, 24)
        self._text(f"Episode: {episode}", panel_x, 78, self.small_font)
        self._text(f"Steps: {self.env.steps}", panel_x, 112, self.small_font)
        self._text(f"Reward: {reward:.2f}", panel_x, 146, self.small_font)
        action_name = ACTION_NAMES.get(last_action, "-")
        self._text(f"Action: {action_name}", panel_x, 180, self.small_font)
        self._text("PAUSED" if paused else "RUNNING", panel_x, 230,
                   self.small_font, (180, 90, 45) if paused else (50, 145, 85))
        self._text("Arrow keys / WASD: move", panel_x, 300, self.small_font)
        self._text("R: reset   ESC: quit", panel_x, 328, self.small_font)
        pygame.display.flip()

    def tick(self, fps=30):
        self.clock.tick(fps)

    def close(self):
        pygame.quit()
