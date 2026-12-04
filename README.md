# RL-Demo

A hands-on reinforcement learning demo, built step by step with Python first and C++ later.

## Learning roadmap

| Stage | Topic | What you will see |
|---|---|---|
| 0 | GridWorld | A small environment, actions, rewards and episodes |
| 1 | Random Agent | Exploration without learning |
| 2 | Q-Learning | A learned policy and Q-values |
| 3 | SARSA | On-policy vs off-policy learning |
| 4 | DQN | Neural networks, replay buffer and target network |
| 5 | CartPole | Apply the ideas to a classic control task |
| 6 | C++ | Reimplement the environment and compare performance |

## Quick start

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the first demos:

```bash
python examples/01_manual_control.py
python examples/02_random_agent.py
```

Run tests:

```bash
python -m pytest
```

## Controls

- Arrow keys or WASD: move the agent
- R: reset the episode
- Space: pause/resume the random agent demo
- Esc: quit

## Project structure

```text
environments/   Environment rules and state transitions
agents/         Policies and learning algorithms
visualization/  Pygame rendering and charts
experiments/    Training entry points and configuration
examples/       Small runnable demos
tests/          Automated tests
```

## Design principles

- Keep environment, agent and visualization independent.
- Prefer readable code and small runnable steps over premature abstraction.
- Make each learning stage observable and reproducible.
- Start with Python; introduce C++ only after the concepts are clear.
