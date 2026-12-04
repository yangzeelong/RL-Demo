import pytest

from environments.grid_world import DOWN, LEFT, RIGHT, UP, GridWorld


def test_reset_returns_start():
    env = GridWorld()
    assert env.reset() == (0, 0)
    assert env.get_state() == (0, 0)
    assert env.steps == 0


def test_valid_move_changes_position():
    env = GridWorld()
    state, reward, terminated, info = env.step(RIGHT)
    assert state == (0, 1)
    assert reward == pytest.approx(-0.01)
    assert not terminated
    assert not info["hit_wall"]


def test_wall_blocks_movement():
    env = GridWorld()
    env.step(DOWN)
    state, reward, terminated, info = env.step(RIGHT)
    assert state == (1, 0)
    assert reward == pytest.approx(-0.05)
    assert info["hit_wall"]
    assert not terminated


def test_boundary_blocks_movement():
    env = GridWorld()
    state, reward, _, info = env.step(UP)
    assert state == (0, 0)
    assert reward == pytest.approx(-0.05)
    assert info["hit_wall"]


def test_reaching_goal_terminates_episode():
    env = GridWorld(rows=2, cols=2, start=(0, 0), goal=(1, 1), walls=[])
    env.step(RIGHT)
    state, reward, terminated, info = env.step(DOWN)
    assert state == (1, 1)
    assert reward == pytest.approx(1.0)
    assert terminated
    assert not info["truncated"]


def test_step_after_episode_end_raises():
    env = GridWorld(rows=2, cols=2, start=(0, 0), goal=(0, 1), walls=[])
    env.step(RIGHT)
    with pytest.raises(RuntimeError):
        env.step(DOWN)


def test_invalid_action_raises():
    env = GridWorld()
    with pytest.raises(ValueError):
        env.step(99)


def test_max_steps_truncates_episode():
    env = GridWorld(max_steps=1)
    _, _, terminated, info = env.step(RIGHT)
    assert not terminated
    assert info["truncated"]


def test_left_and_down_actions():
    env = GridWorld(rows=3, cols=3, start=(1, 1), goal=(2, 2), walls=[])
    assert env.step(LEFT)[0] == (1, 0)
    assert env.step(DOWN)[0] == (2, 0)
