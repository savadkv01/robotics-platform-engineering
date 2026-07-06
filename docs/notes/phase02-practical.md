# Phase 02 · Practical — Commands, Configs, Results

> Standalone copy of the **Practical** work for Phase 02. Reproducible steps,
> exact commands, and captured results from the runnable scripts.

---

## Environment setup

```powershell
# From the repo root
python -m pip install numpy matplotlib
cd scripts
```

- Python: 3.13
- Dependencies: `numpy` (core), `matplotlib` (optional, only for the plot export).
- No hardware, no ROS required.

---

## Task 1 — Transform library self-tests

**Command**
```powershell
python phase02_transforms.py
```

**Result**
```
phase02_transforms self-tests: ALL PASSED
```

What it verifies:
- `SE(2)` transform → invert round trip (< 1e-9 error).
- Rotation matrices are orthonormal (`R Rᵀ = I`, `det = 1`).
- Euler → matrix → Euler round trip over 1000 random rotations.
- Matrix ↔ quaternion round trip over 1000 random rotations (unit-norm).
- Quaternion multiply == matrix multiply (rotation composition).
- `SE(3)` compose + invert round trip.

---

## Task 2 — Narrated concept demos

**Command**
```powershell
python phase02_demo.py
```

**Captured results (abridged)**

```
1. FRAMES
Object in camera frame: [1. 0.]
Object in world frame:  [5.  3.3]
World -> camera round trip: [1. 0.]

2. GEOMETRY
dot(a, b)   = 1.000
cross(a, b) = [0. 0. 1.]
distance    = 1.000
angle       = 45.0 deg

3. LINEAR ALGEBRA
inverse == transpose: True
Rotation axis (eigenvector for eigenvalue 1): [1. 0. 0.]
SVD singular values: [3.257 1.842]

4. RIGID-BODY
Gripper position in base frame: [1.383 0.888 0.]

5. ORIENTATION
Euler(10,25,40) -> quat [0.9204 0.0062 0.2317 0.3149] -> Euler(10.0,25.0,40.0)
Gimbal lock at pitch=90: roll/yaw collapse into one axis.

6. PROBABILITY
Prior mu=10 var=4 ; Meas mu=12 var=1
Kalman gain k=0.800 ; Fused mu=11.600 var=0.800  (variance shrank)
```

**Interpretation**
- Frame chaining places a camera detection onto the world map, and the inverse
  recovers it exactly — the everyday TF2 operation.
- The gimbal-lock case confirms *why* orientation is stored as quaternions.
- The fused variance (0.8) is smaller than both inputs (4 and 1) — sensor fusion
  wins.

---

## Task 3 — Arm reach visualizer (mini project)

**Command**
```powershell
python phase02_arm_reach_visualizer.py
```

**Result**
```
Arm links: [1.0, 0.7, 0.4] (max theoretical reach = 2.10 m)
Sampled end-effector at config: [1.892 0.649]
Max sampled reach: 2.100 m over 15625 configurations
Saved reach visualization to assets\phase02_arm_reach.png
```

**Output artifact**

![Planar 3-link arm reach and workspace](../../assets/phase02_arm_reach.png)

- Orange chain: the arm at joint config `(35°, -40°, 25°)`.
- Blue cloud: end-effector positions sampled across joint limits (the reachable
  workspace / "reach envelope").
- The inner hole = configurations the arm can't fold into; outer radius = sum of
  link lengths (2.10 m), confirming the forward-kinematics math.

---

## Verification checklist

- [x] `phase02_transforms.py` → `ALL PASSED`
- [x] `phase02_demo.py` → all six sections print expected values
- [x] `phase02_arm_reach_visualizer.py` → PNG exported, max reach = 2.10 m
- [x] No errors, no external services, reproducible from a clean `pip install`

---

## Notes / troubleshooting encountered
- Initial run failed with `ModuleNotFoundError: numpy` — resolved by
  `python -m pip install numpy matplotlib`.
- Visualizer uses the headless `Agg` matplotlib backend so it works over SSH /
  in CI without a display.
