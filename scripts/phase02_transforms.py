#!/usr/bin/env python3
"""
Phase 02 — Reusable 2D/3D rigid-body transform library (NumPy only).

This is the mini-project core: a small, dependency-light `transforms`
toolkit that a robotics platform engineer can reuse for coordinate-frame
math. Everything here is what TF2 / robot arms / cameras rely on under the
hood, expressed in plain NumPy so you can see WHY it works.

Conventions (match ROS2 / REP-103 as closely as a teaching lib can):
  * Angles are in RADIANS everywhere internally. Helpers convert degrees.
  * A "pose" / transform is a homogeneous matrix:
        2D -> 3x3,  3D -> 4x4.
  * Rotation is applied first, then translation:  p_world = R @ p + t.
  * Quaternions are stored as (w, x, y, z), unit-normalized.
  * Right-handed frames, z up (REP-103).

Run this file directly to execute the built-in self-tests:
    python scripts/phase02_transforms.py
"""

from __future__ import annotations

import math
from typing import Tuple

import numpy as np

# ---------------------------------------------------------------------------
# Angle helpers — the #1 source of robotics bugs is degree/radian mixups.
# Keep ALL internal math in radians; only convert at the boundary.
# ---------------------------------------------------------------------------


def deg2rad(deg: float) -> float:
    """Convert degrees to radians (thin wrapper for readability)."""
    return math.radians(deg)


def rad2deg(rad: float) -> float:
    """Convert radians to degrees."""
    return math.degrees(rad)


def wrap_angle(theta: float) -> float:
    """Wrap an angle to the range (-pi, pi]. Prevents drift when composing."""
    return (theta + math.pi) % (2.0 * math.pi) - math.pi


# ===========================================================================
# 2D transforms (SE(2)) — the easiest place to build intuition.
# ===========================================================================


def rot2d(theta: float) -> np.ndarray:
    """2x2 rotation matrix for a counter-clockwise rotation of `theta` rad."""
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s],
                     [s,  c]])


def transform2d(x: float, y: float, theta: float) -> np.ndarray:
    """Build a 3x3 homogeneous SE(2) transform from (x, y, theta)."""
    T = np.eye(3)
    T[:2, :2] = rot2d(theta)
    T[:2, 2] = [x, y]
    return T


def apply2d(T: np.ndarray, point: np.ndarray) -> np.ndarray:
    """Apply a 3x3 SE(2) transform to a 2D point (or Nx2 array of points)."""
    point = np.asarray(point, dtype=float)
    if point.ndim == 1:
        homog = np.array([point[0], point[1], 1.0])
        return (T @ homog)[:2]
    homog = np.hstack([point, np.ones((point.shape[0], 1))])
    return (homog @ T.T)[:, :2]


def invert2d(T: np.ndarray) -> np.ndarray:
    """
    Invert an SE(2) transform WITHOUT a generic matrix inverse.

    For a rigid transform, T^-1 = [ R^T | -R^T t ]. This is faster and
    numerically cleaner than np.linalg.inv — a real robotics best practice.
    """
    R = T[:2, :2]
    t = T[:2, 2]
    Tinv = np.eye(3)
    Tinv[:2, :2] = R.T
    Tinv[:2, 2] = -R.T @ t
    return Tinv


# ===========================================================================
# 3D rotations (SO(3)) — the elementary building blocks.
# ===========================================================================


def rot_x(theta: float) -> np.ndarray:
    """3x3 rotation about the X axis (roll)."""
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[1, 0,  0],
                     [0, c, -s],
                     [0, s,  c]])


def rot_y(theta: float) -> np.ndarray:
    """3x3 rotation about the Y axis (pitch)."""
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[ c, 0, s],
                     [ 0, 1, 0],
                     [-s, 0, c]])


def rot_z(theta: float) -> np.ndarray:
    """3x3 rotation about the Z axis (yaw)."""
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s, 0],
                     [s,  c, 0],
                     [0,  0, 1]])


def euler_to_matrix(roll: float, pitch: float, yaw: float) -> np.ndarray:
    """
    Build a rotation matrix from ZYX intrinsic Euler angles (yaw-pitch-roll),
    which is the convention ROS2 uses. R = Rz(yaw) @ Ry(pitch) @ Rx(roll).

    ORDER MATTERS: rotations do not commute. Changing the order gives a
    different orientation — a classic source of "my robot faces the wrong
    way" bugs.
    """
    return rot_z(yaw) @ rot_y(pitch) @ rot_x(roll)


def matrix_to_euler(R: np.ndarray) -> Tuple[float, float, float]:
    """
    Recover (roll, pitch, yaw) from a rotation matrix (ZYX convention).
    Handles the gimbal-lock singularity at pitch = +/-90 degrees gracefully.
    """
    if abs(R[2, 0]) < 1.0 - 1e-9:
        pitch = -math.asin(R[2, 0])
        roll = math.atan2(R[2, 1], R[2, 2])
        yaw = math.atan2(R[1, 0], R[0, 0])
    else:
        # Gimbal lock: pitch = +/-90 deg, roll and yaw are coupled.
        yaw = 0.0
        if R[2, 0] <= -1.0 + 1e-9:
            pitch = math.pi / 2.0
            roll = math.atan2(R[0, 1], R[0, 2])
        else:
            pitch = -math.pi / 2.0
            roll = math.atan2(-R[0, 1], -R[0, 2])
    return roll, pitch, yaw


# ===========================================================================
# 3D homogeneous transforms (SE(3)).
# ===========================================================================


def transform3d(R: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Assemble a 4x4 homogeneous transform from rotation R and translation t."""
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = np.asarray(t, dtype=float)
    return T


def apply3d(T: np.ndarray, point: np.ndarray) -> np.ndarray:
    """Apply a 4x4 SE(3) transform to a 3D point (or Nx3 array of points)."""
    point = np.asarray(point, dtype=float)
    if point.ndim == 1:
        homog = np.array([point[0], point[1], point[2], 1.0])
        return (T @ homog)[:3]
    homog = np.hstack([point, np.ones((point.shape[0], 1))])
    return (homog @ T.T)[:, :3]


def invert3d(T: np.ndarray) -> np.ndarray:
    """Invert an SE(3) transform using the rigid-body shortcut (see invert2d)."""
    R = T[:3, :3]
    t = T[:3, 3]
    Tinv = np.eye(4)
    Tinv[:3, :3] = R.T
    Tinv[:3, 3] = -R.T @ t
    return Tinv


def compose(*transforms: np.ndarray) -> np.ndarray:
    """
    Chain transforms left-to-right: compose(A, B, C) == A @ B @ C.

    Reads naturally as "A relative to world, B relative to A, C relative to
    B" — exactly how a TF tree walks from base_link to a sensor frame.
    """
    result = np.eye(transforms[0].shape[0])
    for T in transforms:
        result = result @ T
    return result


# ===========================================================================
# Quaternions (w, x, y, z) — what ROS2 / TF2 actually store on the wire.
# Why: no gimbal lock, compact (4 numbers), smooth to interpolate (slerp),
# and cheap to renormalize.
# ===========================================================================


def quat_normalize(q: np.ndarray) -> np.ndarray:
    """Return a unit quaternion. Non-unit quaternions silently distort rotations."""
    q = np.asarray(q, dtype=float)
    n = np.linalg.norm(q)
    if n < 1e-12:
        raise ValueError("Zero-norm quaternion cannot be normalized.")
    return q / n


def matrix_to_quat(R: np.ndarray) -> np.ndarray:
    """Convert a 3x3 rotation matrix to a unit quaternion (w, x, y, z)."""
    m = R
    tr = np.trace(m)
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2.0
        w = 0.25 * s
        x = (m[2, 1] - m[1, 2]) / s
        y = (m[0, 2] - m[2, 0]) / s
        z = (m[1, 0] - m[0, 1]) / s
    elif (m[0, 0] > m[1, 1]) and (m[0, 0] > m[2, 2]):
        s = math.sqrt(1.0 + m[0, 0] - m[1, 1] - m[2, 2]) * 2.0
        w = (m[2, 1] - m[1, 2]) / s
        x = 0.25 * s
        y = (m[0, 1] + m[1, 0]) / s
        z = (m[0, 2] + m[2, 0]) / s
    elif m[1, 1] > m[2, 2]:
        s = math.sqrt(1.0 + m[1, 1] - m[0, 0] - m[2, 2]) * 2.0
        w = (m[0, 2] - m[2, 0]) / s
        x = (m[0, 1] + m[1, 0]) / s
        y = 0.25 * s
        z = (m[1, 2] + m[2, 1]) / s
    else:
        s = math.sqrt(1.0 + m[2, 2] - m[0, 0] - m[1, 1]) * 2.0
        w = (m[1, 0] - m[0, 1]) / s
        x = (m[0, 2] + m[2, 0]) / s
        y = (m[1, 2] + m[2, 1]) / s
        z = 0.25 * s
    return quat_normalize(np.array([w, x, y, z]))


def quat_to_matrix(q: np.ndarray) -> np.ndarray:
    """Convert a unit quaternion (w, x, y, z) to a 3x3 rotation matrix."""
    w, x, y, z = quat_normalize(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w),     2 * (x * z + y * w)],
        [2 * (x * y + z * w),     1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w),     2 * (y * z + x * w),     1 - 2 * (x * x + y * y)],
    ])


def quat_multiply(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    """Hamilton product q1 * q2 — composes two rotations (q1 then q2)."""
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ])


def euler_to_quat(roll: float, pitch: float, yaw: float) -> np.ndarray:
    """Convenience: ZYX Euler angles -> unit quaternion (w, x, y, z)."""
    return matrix_to_quat(euler_to_matrix(roll, pitch, yaw))


def quat_to_euler(q: np.ndarray) -> Tuple[float, float, float]:
    """Convenience: unit quaternion -> (roll, pitch, yaw)."""
    return matrix_to_euler(quat_to_matrix(q))


# ===========================================================================
# Self-tests — run when executed directly. These double as usage examples.
# ===========================================================================


def _self_test() -> None:
    rng = np.random.default_rng(42)
    tol = 1e-9

    # 2D: transform then invert should recover the original point.
    T = transform2d(2.0, -1.0, deg2rad(30))
    p = np.array([1.5, 0.5])
    p_world = apply2d(T, p)
    p_back = apply2d(invert2d(T), p_world)
    assert np.allclose(p, p_back, atol=tol), "2D invert failed"

    # 3D rotation matrices must be orthonormal (R R^T = I, det = +1).
    R = euler_to_matrix(deg2rad(10), deg2rad(20), deg2rad(30))
    assert np.allclose(R @ R.T, np.eye(3), atol=tol), "R not orthonormal"
    assert abs(np.linalg.det(R) - 1.0) < tol, "det(R) != 1"

    # Euler -> matrix -> Euler round trip.
    for _ in range(1000):
        roll = rng.uniform(-math.pi, math.pi)
        pitch = rng.uniform(-math.pi / 2 + 0.05, math.pi / 2 - 0.05)
        yaw = rng.uniform(-math.pi, math.pi)
        R = euler_to_matrix(roll, pitch, yaw)
        r2, p2, y2 = matrix_to_euler(R)
        assert np.allclose(euler_to_matrix(r2, p2, y2), R, atol=1e-8), "Euler round trip failed"

    # Matrix <-> quaternion round trip.
    for _ in range(1000):
        R = euler_to_matrix(
            rng.uniform(-math.pi, math.pi),
            rng.uniform(-math.pi / 2 + 0.05, math.pi / 2 - 0.05),
            rng.uniform(-math.pi, math.pi),
        )
        q = matrix_to_quat(R)
        assert abs(np.linalg.norm(q) - 1.0) < tol, "quaternion not unit"
        assert np.allclose(quat_to_matrix(q), R, atol=1e-8), "quat round trip failed"

    # Quaternion multiply == matrix multiply (compose two rotations).
    Ra = euler_to_matrix(deg2rad(15), deg2rad(0), deg2rad(0))
    Rb = euler_to_matrix(deg2rad(0), deg2rad(0), deg2rad(40))
    qa, qb = matrix_to_quat(Ra), matrix_to_quat(Rb)
    assert np.allclose(quat_to_matrix(quat_multiply(qa, qb)), Ra @ Rb, atol=1e-8), "quat compose failed"

    # SE(3) compose + invert round trip.
    T1 = transform3d(euler_to_matrix(0.1, 0.2, 0.3), [1, 2, 3])
    T2 = transform3d(euler_to_matrix(-0.2, 0.1, 0.5), [-1, 0, 2])
    chain = compose(T1, T2)
    assert np.allclose(compose(chain, invert3d(chain)), np.eye(4), atol=tol), "SE(3) invert failed"

    print("phase02_transforms self-tests: ALL PASSED")


if __name__ == "__main__":
    _self_test()
