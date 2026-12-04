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

## Architecture

The project separates environment rules, agent decisions, experiment execution, and visualization. The runner coordinates the interaction loop; the environment does not need to know which learning algorithm is controlling it.

```mermaid
flowchart TD
    User["User"] --> Runner["Example / Experiment Runner"]

    subgraph Core["Reinforcement Learning Loop"]
        Runner -->|"current state"| Agent["Agent"]
        Agent -->|"selected action"| Runner
        Runner -->|"step(action)"| Env["Environment"]
        Env -->|"next state, reward, done"| Runner
    end

    Runner -->|"state, action, reward, metrics"| Viz["Visualization"]
    Viz --> Screen["Pygame Window / Charts"]

    Tests["Automated Tests"] -.->|"verify environment rules"| Env
```

**Responsibilities**

- **Environment** — owns the world state and transition rules; receives an action and returns the next state, reward, and episode status.
- **Agent** — selects actions based on observations; learning agents will also update their policy from experience.
- **Runner** — coordinates episodes and the interaction loop, keeping the environment independent from a particular algorithm.
- **Visualization** — displays the environment, agent behavior, and training metrics without owning the learning logic.
- **Tests** — verify environment behavior and other components as they are introduced.

The diagram describes the intended project structure as it grows. The current first step focuses on GridWorld and a Random Agent.

## Quick start

We use [uv](https://docs.astral.sh/uv/) to manage Python versions, dependencies, and the virtual environment. Python 3.10 or newer is required.

Install uv by following the [official installation guide](https://docs.astral.sh/uv/getting-started/installation/).

Then run:

```bash
uv sync
```

This creates the project environment, installs dependencies, and creates or updates `uv.lock`.

Run the first demos:

```bash
uv run python -m examples.01_manual_control
uv run python -m examples.02_random_agent
```

Run tests:

```bash
uv run python -m pytest
```

We use Python's module execution mode (`-m`) consistently. This ensures the project root is on the module search path, so imports such as `environments.grid_world` work when running demos and tests.

If you want to activate the environment manually:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

## Controls

- Arrow keys or WASD: move the agent
- R: reset the episode
- Space: pause/resume the random agent demo
- Esc: quit

## Planned environments

We will keep a small set of environments and run multiple algorithms in each one:

1. **GridWorld** — discrete states and actions; learn Random Agent, Q-Learning, and SARSA.
2. **CliffWalking** — introduce risk and penalties; compare on-policy and off-policy learning.
3. **CartPole** — continuous observations; introduce neural networks and DQN.
4. **MountainCar (optional)** — a further challenge for exploration and delayed rewards.

The algorithms are not separate games. Reusing the same environment makes it easier to compare how different algorithms behave.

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
- Use uv for dependency and environment management.
