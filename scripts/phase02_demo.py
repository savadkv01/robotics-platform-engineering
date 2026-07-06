#!/usr/bin/env python3
"""
Phase 02 — Guided demos for engineering mathematics in robotics.

Runnable, narrated examples for every core concept in the phase:
  1. Frames: transform a point between world / robot / sensor frames.
  2. Geometry: dot & cross product, distance, angle between vectors.
  3. Linear algebra: matrix multiply, inverse vs rigid-inverse, eigen/SVD idea.
  4. Rigid-body: compose a transform chain (base -> shoulder -> gripper).
  5. Orientation: Euler vs quaternion, and a gimbal-lock demonstration.
  6. Probability: a 1D Bayesian sensor-fusion update (mini Kalman step).

Run:
    python scripts/phase02_demo.py
"""

from __future__ import annotations

import math

import numpy as np

from phase02_transforms import (
    apply2d,
    apply3d,
    compose,
    deg2rad,
    euler_to_matrix,
    euler_to_quat,
    invert2d,
    matrix_to_euler,
    quat_multiply,
    quat_to_euler,
    rad2deg,
    transform2d,
    transform3d,
)


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# 1. Frames — where is a detected object in the world?
# ---------------------------------------------------------------------------


def demo_frames() -> None:
    section("1. FRAMES — transform a sensor detection into the world frame")

    # Robot sits at (5, 2) in the world, rotated 90 deg (facing +Y).
    world_T_robot = transform2d(5.0, 2.0, deg2rad(90))
    # A camera is mounted 0.3 m forward on the robot, no extra rotation.
    robot_T_cam = transform2d(0.3, 0.0, 0.0)

    # The camera detects an object 1.0 m straight ahead of it.
    obj_in_cam = np.array([1.0, 0.0])

    world_T_cam = compose(world_T_robot, robot_T_cam)
    obj_in_world = apply2d(world_T_cam, obj_in_cam)

    print(f"Object in camera frame: {obj_in_cam}")
    print(f"Object in world frame:  {obj_in_world.round(3)}")
    print("Why: chaining world<-robot<-cam places the detection on the map.")

    # Going back the other way uses the inverse transform.
    back = apply2d(invert2d(world_T_cam), obj_in_world)
    print(f"World -> camera round trip: {back.round(3)} (matches original)")


# ---------------------------------------------------------------------------
# 2. Geometry — dot / cross / distance / angle.
# ---------------------------------------------------------------------------


def demo_geometry() -> None:
    section("2. GEOMETRY — vectors, dot, cross, distance, angle")

    a = np.array([1.0, 0.0, 0.0])
    b = np.array([1.0, 1.0, 0.0])

    dot = np.dot(a, b)
    cross = np.cross(a, b)
    dist = np.linalg.norm(a - b)
    angle = math.acos(dot / (np.linalg.norm(a) * np.linalg.norm(b)))

    print(f"a = {a}, b = {b}")
    print(f"dot(a, b)   = {dot:.3f}  -> alignment / projection")
    print(f"cross(a, b) = {cross}  -> axis perpendicular to both (right-hand rule)")
    print(f"distance    = {dist:.3f}")
    print(f"angle       = {rad2deg(angle):.1f} deg")


# ---------------------------------------------------------------------------
# 3. Linear algebra — inverse, and the eigen / SVD idea.
# ---------------------------------------------------------------------------


def demo_linear_algebra() -> None:
    section("3. LINEAR ALGEBRA — inverse, eigen-intuition, SVD idea")

    R = euler_to_matrix(0.0, 0.0, deg2rad(30))
    print("Rotation matrix R (30 deg yaw):")
    print(R.round(3))
    print("For a rotation, inverse == transpose (R^-1 == R^T):")
    print(np.allclose(np.linalg.inv(R), R.T))

    # Eigen-intuition: a rotation's real eigenvector is its axis of rotation.
    vals, vecs = np.linalg.eig(euler_to_matrix(deg2rad(20), deg2rad(0), deg2rad(0)))
    axis = np.real(vecs[:, np.isclose(vals, 1.0)][:, 0])
    print(f"Rotation axis (eigenvector for eigenvalue 1): {axis.round(3)} (~X axis)")

    # SVD idea: any matrix = rotate * scale * rotate. Used in point-cloud
    # alignment (ICP), calibration, and finding 'best-fit' rotations.
    M = np.array([[3.0, 1.0], [0.0, 2.0]])
    U, S, Vt = np.linalg.svd(M)
    print(f"SVD singular values of M: {S.round(3)}  -> how much M stretches space")


# ---------------------------------------------------------------------------
# 4. Rigid-body — a 3-link planar arm forward kinematics via transforms.
# ---------------------------------------------------------------------------


def demo_transform_chain() -> None:
    section("4. RIGID-BODY — compose base -> shoulder -> elbow -> gripper")

    # Two links of length 1.0 and 0.7, joint angles 45 and -30 degrees.
    base = transform3d(np.eye(3), [0, 0, 0])
    j1 = transform3d(euler_to_matrix(0, 0, deg2rad(45)), [0, 0, 0])
    link1 = transform3d(np.eye(3), [1.0, 0, 0])
    j2 = transform3d(euler_to_matrix(0, 0, deg2rad(-30)), [0, 0, 0])
    link2 = transform3d(np.eye(3), [0.7, 0, 0])

    base_T_gripper = compose(base, j1, link1, j2, link2)
    gripper = apply3d(base_T_gripper, np.array([0, 0, 0]))
    print(f"Gripper position in base frame: {gripper.round(3)}")
    print("Why: each joint/link is one transform; the chain IS forward kinematics.")


# ---------------------------------------------------------------------------
# 5. Orientation — Euler vs quaternion, and gimbal lock.
# ---------------------------------------------------------------------------


def demo_orientation() -> None:
    section("5. ORIENTATION — Euler <-> quaternion, gimbal lock")

    roll, pitch, yaw = deg2rad(10), deg2rad(25), deg2rad(40)
    q = euler_to_quat(roll, pitch, yaw)
    print(f"Euler (deg): roll=10, pitch=25, yaw=40")
    print(f"Quaternion (w,x,y,z): {q.round(4)}")
    r2, p2, y2 = quat_to_euler(q)
    print(f"Back to Euler (deg): roll={rad2deg(r2):.1f}, pitch={rad2deg(p2):.1f}, yaw={rad2deg(y2):.1f}")

    # Composing rotations with quaternions == matrix multiply, no gimbal lock.
    qa = euler_to_quat(0, 0, deg2rad(90))
    qb = euler_to_quat(deg2rad(90), 0, 0)
    print(f"Composed quaternion (yaw then roll): {quat_multiply(qa, qb).round(4)}")

    # Gimbal lock: at pitch = 90 deg, roll and yaw become indistinguishable.
    R = euler_to_matrix(deg2rad(30), deg2rad(90), deg2rad(0))
    r3, p3, y3 = matrix_to_euler(R)
    print("\nGimbal lock at pitch = 90 deg:")
    print(f"  input  roll=30, pitch=90, yaw=0")
    print(f"  output roll={rad2deg(r3):.1f}, pitch={rad2deg(p3):.1f}, yaw={rad2deg(y3):.1f}")
    print("  Roll and yaw collapsed into one axis -> why ROS2/TF uses quaternions.")


# ---------------------------------------------------------------------------
# 6. Probability — 1D Bayesian sensor fusion (a single Kalman-style update).
# ---------------------------------------------------------------------------


def gaussian_update(mu1: float, var1: float, mu2: float, var2: float):
    """
    Fuse two Gaussian estimates of the same quantity (product of Gaussians).
    This IS the correction step of a 1D Kalman filter: combine a prior belief
    with a noisy measurement, weighting each by its certainty (1/variance).
    """
    k = var1 / (var1 + var2)          # Kalman gain
    mu = mu1 + k * (mu2 - mu1)
    var = (1 - k) * var1
    return mu, var, k


def demo_bayes() -> None:
    section("6. PROBABILITY — Bayesian sensor fusion (1D Kalman update)")

    # Prior: we think the robot is at 10.0 m, but we're unsure (var = 4).
    # Measurement: a lidar reads 12.0 m, fairly precise (var = 1).
    mu_prior, var_prior = 10.0, 4.0
    mu_meas, var_meas = 12.0, 1.0

    mu, var, k = gaussian_update(mu_prior, var_prior, mu_meas, var_meas)
    print(f"Prior:       mu={mu_prior}, var={var_prior}")
    print(f"Measurement: mu={mu_meas}, var={var_meas}")
    print(f"Kalman gain: k={k:.3f}  (how much we trust the measurement)")
    print(f"Fused:       mu={mu:.3f}, var={var:.3f}")
    print("Why: variance SHRANK — combining two noisy sources beats either alone.")


def main() -> None:
    demo_frames()
    demo_geometry()
    demo_linear_algebra()
    demo_transform_chain()
    demo_orientation()
    demo_bayes()
    print("\nAll Phase 02 demos completed.\n")


if __name__ == "__main__":
    main()
