#!/usr/bin/env python3
"""
Phase 02 — Robot-arm reach visualizer (mini-project deliverable).

Uses the reusable transform library to compute forward kinematics of a
planar N-link arm, then renders:
  * the arm at a sample joint configuration, and
  * the reachable workspace (a cloud of end-effector positions) sampled
    across the joint limits.

Exports a PNG to assets/phase02_arm_reach.png. If matplotlib is missing,
the script still computes and prints the reach envelope (open-source-first:
no hard dependency on plotting).

Run:
    python scripts/phase02_arm_reach_visualizer.py
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Sequence, Tuple

import numpy as np

from phase02_transforms import apply3d, compose, deg2rad, euler_to_matrix, transform3d

REPO_ROOT = Path(__file__).resolve().parents[1]
CHART_OUT = REPO_ROOT / "assets" / "phase02_arm_reach.png"


def forward_kinematics(link_lengths: Sequence[float],
                       joint_angles: Sequence[float]) -> np.ndarray:
    """
    Compute the (x, y) position of every joint of a planar arm, including the
    base at the origin and the end-effector at the tip.

    Each joint contributes a rotation transform; each link contributes a
    translation transform. Composing them left-to-right walks from the base
    frame out to the gripper — this is exactly forward kinematics.
    """
    T = np.eye(4)
    points = [np.array([0.0, 0.0, 0.0])]
    for length, angle in zip(link_lengths, joint_angles):
        T = compose(T, transform3d(euler_to_matrix(0, 0, angle), [0, 0, 0]))
        T = compose(T, transform3d(np.eye(3), [length, 0, 0]))
        points.append(apply3d(T, np.array([0.0, 0.0, 0.0])))
    return np.array(points)[:, :2]


def sample_workspace(link_lengths: Sequence[float],
                     joint_limits: Sequence[Tuple[float, float]],
                     n_per_joint: int = 30) -> np.ndarray:
    """Sample end-effector positions across a grid of joint angles."""
    grids = [np.linspace(lo, hi, n_per_joint) for (lo, hi) in joint_limits]
    mesh = np.meshgrid(*grids)
    combos = np.stack([m.ravel() for m in mesh], axis=1)
    tips = np.array([forward_kinematics(link_lengths, angles)[-1] for angles in combos])
    return tips


def main() -> None:
    link_lengths = [1.0, 0.7, 0.4]
    joint_limits = [
        (deg2rad(-120), deg2rad(120)),
        (deg2rad(-120), deg2rad(120)),
        (deg2rad(-120), deg2rad(120)),
    ]
    sample_config = [deg2rad(35), deg2rad(-40), deg2rad(25)]

    joints = forward_kinematics(link_lengths, sample_config)
    tips = sample_workspace(link_lengths, joint_limits, n_per_joint=25)

    reach = float(np.linalg.norm(tips, axis=1).max())
    print(f"Arm links: {link_lengths} (max theoretical reach = {sum(link_lengths):.2f} m)")
    print(f"Sampled end-effector at config: {joints[-1].round(3)}")
    print(f"Max sampled reach: {reach:.3f} m over {len(tips)} configurations")

    try:
        import matplotlib

        matplotlib.use("Agg")  # headless-safe backend for CI / servers
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed — skipping PNG export (compute still ran).")
        return

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.scatter(tips[:, 0], tips[:, 1], s=2, alpha=0.25, color="#4c9be8",
               label="reachable workspace")
    ax.plot(joints[:, 0], joints[:, 1], "-o", color="#e8734c", linewidth=3,
            markersize=8, label="arm at sample config")
    ax.scatter([0], [0], color="black", s=80, zorder=5, label="base")
    ax.scatter(joints[-1, 0], joints[-1, 1], color="green", s=100, zorder=5,
               label="end-effector")
    ax.set_aspect("equal")
    ax.set_title("Phase 02 — Planar 3-Link Arm: Reach & Workspace")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(True, alpha=0.3)

    CHART_OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(CHART_OUT, dpi=120, bbox_inches="tight")
    print(f"Saved reach visualization to {CHART_OUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
