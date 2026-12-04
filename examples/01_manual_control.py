"""Play GridWorld manually with the keyboard."""

import pygame

from environments.grid_world import DOWN, LEFT, RIGHT, UP
from visualization.renderer import GridWorldRenderer

KEY_TO_ACTION = {
    pygame.K_UP: UP, pygame.K_w: UP,
    pygame.K_RIGHT: RIGHT, pygame.K_d: RIGHT,
    pygame.K_DOWN: DOWN, pygame.K_s: DOWN,
    pygame.K_LEFT: LEFT, pygame.K_a: LEFT,
}


def main():
    env = __import__("environments.grid_world", fromlist=["GridWorld"]).GridWorld()
    renderer = GridWorldRenderer(env)
    episode = 1
    total_reward = 0.0
    last_action = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    env.reset()
                    renderer.reset_path()
                    total_reward = 0.0
                    last_action = None
                    episode += 1
                elif event.key in KEY_TO_ACTION and not env.done:
                    last_action = KEY_TO_ACTION[event.key]
                    state, reward, terminated, info = env.step(last_action)
                    total_reward += reward
                    renderer.add_position(state)
                    if terminated or info["truncated"]:
                        print(f"Episode {episode}: reward={total_reward:.2f}, steps={env.steps}")
        renderer.draw(episode, total_reward, last_action)
        renderer.tick(30)

    renderer.close()


if __name__ == "__main__":
    main()
