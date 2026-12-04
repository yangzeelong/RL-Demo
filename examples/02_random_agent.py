"""Watch a random agent explore GridWorld."""

import pygame

from agents.random_agent import RandomAgent
from environments.grid_world import GridWorld
from visualization.renderer import GridWorldRenderer


def main():
    env = GridWorld()
    agent = RandomAgent(seed=7)
    renderer = GridWorldRenderer(env)
    episode = 1
    total_reward = 0.0
    paused = False
    last_action = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    env.reset()
                    renderer.reset_path()
                    total_reward = 0.0
                    last_action = None

        if not paused and not env.done:
            last_action = agent.select_action(env.get_state())
            state, reward, terminated, info = env.step(last_action)
            total_reward += reward
            renderer.add_position(state)
            if terminated or info["truncated"]:
                print(f"Episode {episode}: reward={total_reward:.2f}, steps={env.steps}")
                episode += 1
                env.reset()
                renderer.reset_path()
                total_reward = 0.0
                last_action = None

        renderer.draw(episode, total_reward, last_action, paused)
        renderer.tick(5 if not paused else 30)

    renderer.close()


if __name__ == "__main__":
    main()
