"""Synthetic 2-D trajectories in arbitrary units. No real location data is used.

This mirrors the generator in the notebook, which keeps its own copy so that it
runs on its own in Google Colab. The notebook checks that both give equal data.
"""
import numpy as np
import pandas as pd

SEED = 42

MOVES = ["straight", "turning", "stop_and_go", "erratic"]

def make_dataset(n_traj=200, n_steps=60, noise_std=0.5, missing_rate=0.3, seed=SEED):
    rng = np.random.default_rng(seed)
    tables = []
    for tid in range(n_traj):
        move = MOVES[tid % len(MOVES)]
        speed = rng.uniform(0.5, 2.0)
        heading = rng.uniform(0, 2 * np.pi)
        turn = rng.choice([-1, 1]) * rng.uniform(0.05, 0.15)
        pos = rng.uniform(-50, 50, size=2)
        moving = True
        path = []
        for _ in range(n_steps):
            path.append(pos.copy())
            if move == "straight":
                heading += rng.normal(0, 0.02)
            elif move == "turning":
                heading += turn + rng.normal(0, 0.02)
            elif move == "stop_and_go":
                heading += rng.normal(0, 0.05)
                if rng.random() < 0.10:
                    moving = not moving
            else:
                heading += rng.normal(0, 0.6)
            step = speed if moving else 0.0
            pos = pos + step * np.array([np.cos(heading), np.sin(heading)])
        true = np.array(path)
        observed = true + rng.normal(0, noise_std, size=true.shape)
        available = rng.random(n_steps) >= missing_rate
        observed[~available] = np.nan
        tables.append(pd.DataFrame({
            "trajectory_id": tid, "movement_type": move, "time_step": np.arange(n_steps),
            "x": observed[:, 0], "y": observed[:, 1], "observation_available": available,
            "true_x": true[:, 0], "true_y": true[:, 1]}))
    return pd.concat(tables, ignore_index=True)
