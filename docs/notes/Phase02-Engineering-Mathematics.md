# Phase 02 · Engineering Mathematics for Robotics (Practical)

> **Stage A – Foundations · Phase 02 / 24 · Est. ~20 hours**
> Industry-focused, practical module. Only the mathematics robotics engineers
> actually use daily — with runnable NumPy for every concept.
> Instructors for this module: *Principal Robotics Engineer · Principal AI
> Engineer · Senior Technical Trainer.*

**Learner profile:** 8+ years Data Engineer (Azure, Databricks, SQL Server,
ADF), Python beginner→intermediate, basic Docker/Linux, zero robotics/hardware.

> **You already have an edge:** every SQL join, pandas DataFrame, and Spark
> partition you've touched is linear algebra in disguise. Frames, matrices, and
> transforms will click fast because you already think in tables and vectors.

---

## 1. Overview

### Objectives
By the end of this phase you can, in pure Python/NumPy:
- Reason about **coordinate frames** (world, robot, sensor, camera) and convert
  a point or pose from one frame to another.
- Use the **geometry** robotics needs: vectors, dot/cross products, distances,
  angles, lines, and planes.
- Apply the **linear algebra** robotics needs: matrix multiply, inverse (and the
  rigid-body shortcut), plus intuition for eigenvalues and SVD.
- Build and compose **rigid-body transforms** (2D `SE(2)` and 3D `SE(3)`).
- Convert between **orientation representations** — Euler angles, rotation
  matrices, quaternions — and explain gimbal lock and why ROS2/TF2 uses quaternions.
- Do a **Bayesian sensor-fusion update** (the correction step of a Kalman filter)
  and read mean/covariance intuitively.

### Prerequisites
- Python basics (functions, imports, `numpy` arrays).
- `pip install numpy matplotlib`. Nothing else, no hardware.
- High-school trig (sin/cos) — we re-derive the rest by intuition.

### Expected outcomes
- A reusable `transforms` library (the mini-project) you carry into later phases.
- An arm-reach visualizer showing forward kinematics from composed transforms.
- Confidence to read TF2 / URDF / SLAM code without the math being a wall.

### Estimated study hours (~20)
| Block | Hours |
|---|---|
| Theory + runnable examples (§2) | 6 |
| Practical NumPy tasks (§3) | 4 |
| Labs (§7) | 4 |
| Exercises + assignments (§8–9) | 3 |
| Mini project (§10) | 3 |

---

## 2. Theory

> Full standalone copy: [phase02-theory.md](phase02-theory.md). Every snippet
> below is runnable and mirrors [`scripts/phase02_transforms.py`](../../scripts/phase02_transforms.py)
> and [`scripts/phase02_demo.py`](../../scripts/phase02_demo.py).

### 2.1 Coordinate systems and frames — *why frames matter*

**Intuition.** A robot never knows "where things are" in absolute terms. A camera
says "the box is 1 m in front of *me*". The wheels say "*I* moved 0.3 m". To act,
the robot must express everything in one shared frame — usually `world` or
`base_link`. A **frame** is just an origin + a set of axes. Converting between
frames is the single most-used operation in robotics.

Typical frames: `world`/`map` → `base_link` (robot body) → `sensor`/`camera` →
`object`. Each arrow is a **transform**.

**Minimal formula.** A point in frame `A` becomes a point in frame `B` via a
rotation `R` and translation `t`:

$$p_B = R \, p_A + t$$

```python
import numpy as np
R = np.array([[0, -1], [1, 0]])   # 90° rotation
t = np.array([5.0, 2.0])          # frame origin offset
p_A = np.array([1.0, 0.0])
p_B = R @ p_A + t                 # -> [5. 3.]
```

### 2.2 Geometry: points, vectors, dot/cross, distance, angle

**Intuition.**
- **Dot product** measures *alignment* — how much two vectors point the same way
  (also gives projection and the angle between them).
- **Cross product** (3D) gives a vector *perpendicular* to both, following the
  right-hand rule — it defines rotation axes and surface normals.
- **Norm** is length/distance.

**Formulas.** $a\cdot b = \|a\|\|b\|\cos\theta$, and $\|a\times b\| = \|a\|\|b\|\sin\theta$.

```python
a, b = np.array([1.,0.,0.]), np.array([1.,1.,0.])
dot   = np.dot(a, b)                 # 1.0  -> alignment
cross = np.cross(a, b)               # [0,0,1] -> axis ⟂ both
angle = np.degrees(np.arccos(dot/(np.linalg.norm(a)*np.linalg.norm(b))))  # 45°
```

### 2.3 Matrices and linear algebra used in robotics

**Intuition.** A matrix is a *function that reshapes space* — rotate, scale,
project. Multiplying matrices = *chaining* those functions. This is the same
mental model as chaining pandas transforms.

- **Multiplication** composes operations (order matters — not commutative).
- **Inverse** undoes an operation. For a pure rotation, the inverse is just the
  **transpose** ($R^{-1}=R^{\top}$) — faster and numerically safer.
- **Eigenvectors/eigenvalues**: directions a matrix leaves unchanged (only
  scaled). A 3D rotation's real eigenvector *is its axis of rotation*.
- **SVD** ($M = U\Sigma V^{\top}$): "rotate, scale, rotate". Robotics uses it for
  point-cloud alignment (ICP), calibration, and best-fit rotations.

```python
R = np.array([[0.866, -0.5], [0.5, 0.866]])   # 30° rotation
np.allclose(np.linalg.inv(R), R.T)            # True: inverse == transpose
U, S, Vt = np.linalg.svd(np.array([[3.,1.],[0.,2.]]))  # S = stretch factors
```

### 2.4 Rigid-body transformations (homogeneous transforms)

**Intuition.** We want *one object* that carries both rotation and translation so
we can chain them cleanly. Trick: add a row/column and pack `R` and `t` into a
single **homogeneous matrix** — 3×3 in 2D, 4×4 in 3D. Then "apply a transform"
and "chain transforms" both become plain matrix multiply.

$$T = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix}, \qquad
\tilde p_B = T \, \tilde p_A$$

```python
def transform2d(x, y, th):
    c, s = np.cos(th), np.sin(th)
    return np.array([[c, -s, x], [s, c, y], [0, 0, 1]])

world_T_robot = transform2d(5, 2, np.pi/2)
robot_T_cam   = transform2d(0.3, 0, 0)
world_T_cam   = world_T_robot @ robot_T_cam   # compose == chain frames
```

### 2.5 Orientation: Euler, rotation matrices, quaternions

**Intuition.**
- **Euler angles** (roll, pitch, yaw) are human-readable but suffer **gimbal
  lock**: at pitch = ±90°, two axes align and you lose a degree of freedom.
- **Rotation matrices** (3×3) are unambiguous but use 9 numbers with 6 constraints.
- **Quaternions** (4 numbers, `w,x,y,z`) have *no gimbal lock*, are compact, cheap
  to renormalize, and interpolate smoothly (slerp). **This is why ROS2/TF2 store
  orientation as quaternions.**

$$R = R_z(\text{yaw})\,R_y(\text{pitch})\,R_x(\text{roll}) \quad\text{(ZYX, ROS convention)}$$

```python
from scripts.phase02_transforms import euler_to_quat, quat_to_euler
q = euler_to_quat(*np.radians([10, 25, 40]))   # (w,x,y,z), unit-norm
np.degrees(quat_to_euler(q))                    # ~[10, 25, 40] round trip
```

> **Gimbal lock demo:** feed `pitch = 90°` and watch roll/yaw collapse into one
> axis — see §5 output in [`phase02_demo.py`](../../scripts/phase02_demo.py).

### 2.6 Probability essentials for robotics

**Intuition.** Every sensor lies a little. We model belief as a **Gaussian**:
a mean (best guess) and a variance/covariance (how unsure). **Bayes' rule**
tells us how to update belief when a new measurement arrives; fusing two
Gaussians *shrinks* the variance — you're more certain than with either alone.
This is the heart of Kalman filters and SLAM.

$$\underbrace{P(x\mid z)}_{\text{posterior}} \propto \underbrace{P(z\mid x)}_{\text{sensor}}\;\underbrace{P(x)}_{\text{prior}}$$

```python
def fuse(mu1, var1, mu2, var2):
    k = var1 / (var1 + var2)          # Kalman gain
    return mu1 + k*(mu2 - mu1), (1-k)*var1
fuse(10.0, 4.0, 12.0, 1.0)            # -> (11.6, 0.8): variance shrank
```

---

## 3. Practical (hands-on NumPy)

> Full write-up with commands and results:
> [phase02-practical.md](phase02-practical.md). Run everything with:
>
> ```bash
> pip install numpy matplotlib
> cd scripts
> python phase02_transforms.py            # self-tests: ALL PASSED
> python phase02_demo.py                  # narrated demos 1–6
> python phase02_arm_reach_visualizer.py  # exports assets/phase02_arm_reach.png
> ```

Core practical tasks (all implemented and verified in the scripts):
1. **Transform a point between frames** — camera detection → world (§demo 1).
2. **Compose a transform chain** — `world ← robot ← camera` (`compose(...)`).
3. **Invert a transform** the rigid-body way (transpose, not `inv`).
4. **Euler ↔ matrix ↔ quaternion** round trips over 1000 random rotations.
5. **Forward kinematics** of a planar arm by composing joint/link transforms.
6. **1D Bayesian update** fusing a prior with a lidar measurement.

---

## 4. Architecture (Mermaid)

### Coordinate frames on a mobile robot
```mermaid
flowchart TD
    world([world / map]) --> base[base_link]
    base --> lidar[lidar_frame]
    base --> camera[camera_frame]
    base --> imu[imu_frame]
    camera --> object[detected_object]
    lidar --> obstacle[obstacle_point]
```

### TF-style transform tree (a robot arm)
```mermaid
flowchart LR
    base[base_link] -->|T1: joint1 + link1| shoulder[shoulder]
    shoulder -->|T2: joint2 + link2| elbow[elbow]
    elbow -->|T3: joint3 + link3| wrist[wrist]
    wrist -->|T4: tool offset| gripper[gripper / TCP]
```
> The gripper pose in `base_link` is just `compose(T1, T2, T3, T4)` — this is
> exactly what the arm-reach visualizer computes.

### How a measurement flows into the world frame
```mermaid
sequenceDiagram
    participant Cam as Camera
    participant TF as TF tree
    participant World as World frame
    Cam->>TF: object at [1, 0] in camera_frame
    TF->>TF: world_T_cam = world_T_robot @ robot_T_cam
    TF->>World: object at [5, 3.3] in world
```

---

## 5. Real World — where this math actually shows up

- **TF2 (ROS2):** the whole library is a live tree of `SE(3)` transforms with
  quaternion rotations, letting any node ask "where is frame A relative to B *at
  time t*?" You just built a miniature TF2.
- **Robot arms:** forward kinematics = composing joint/link transforms
  (§demo 4). Inverse kinematics solves the reverse.
- **Cameras:** projecting a 3D world point to a pixel uses an extrinsic transform
  (`world → camera`, exactly this math) plus an intrinsic matrix.
- **SLAM & odometry:** poses are `SE(2)`/`SE(3)`; loop closure composes and
  inverts long transform chains; covariance tracks uncertainty.
- **Sensor fusion (Kalman/EKF):** the Gaussian update in §2.6 is the correction
  step fusing IMU + wheel odometry + GPS.

---

## 6. Code — files and what they do

| File | Purpose |
|---|---|
| [`scripts/phase02_transforms.py`](../../scripts/phase02_transforms.py) | Reusable 2D/3D transform library: `SE(2)`/`SE(3)` build/apply/invert/compose, Euler↔matrix↔quaternion, angle helpers. Self-tests on run. |
| [`scripts/phase02_demo.py`](../../scripts/phase02_demo.py) | Six narrated demos: frames, geometry, linear algebra, transform chain, orientation + gimbal lock, Bayesian fusion. |
| [`scripts/phase02_arm_reach_visualizer.py`](../../scripts/phase02_arm_reach_visualizer.py) | Mini-project: planar N-link forward kinematics + reachable-workspace plot → [`assets/phase02_arm_reach.png`](../../assets/phase02_arm_reach.png). |

Design choices worth noting (the *why*):
- **Radians internally, convert only at the boundary** (`deg2rad`/`rad2deg`).
- **Rigid inverse via transpose** instead of `np.linalg.inv` — faster, no drift.
- **Quaternions stored `(w,x,y,z)`, always normalized** — matches ROS wire order.
- **`matrix_to_euler` handles gimbal lock** explicitly instead of crashing.

### Arm reach visualizer output
![Planar 3-link arm reach and workspace](../../assets/phase02_arm_reach.png)

---

## 7. Labs

### Lab 1 — 2D transform chain
1. Place a robot at `(3, 4, 90°)` in the world; mount a sensor at `(0.5, 0, 0)`.
2. A detection is at `(2, 0)` in the sensor frame. Compute it in world coords
   using `compose` + `apply2d`.
3. Verify by inverting the chain and recovering the original point.
- **Acceptance:** round-trip error < 1e-9.

### Lab 2 — 3D pose composition
1. Build two `SE(3)` transforms with `euler_to_matrix` + `transform3d`.
2. Compose them; confirm the result is a valid rigid transform
   (`R Rᵀ = I`, `det R = 1`).
3. Invert the chain and check `compose(chain, invert3d(chain)) ≈ I`.

### Lab 3 — quaternion vs Euler demo
1. Sweep pitch from 0° → 90°; convert Euler→quaternion→Euler each step.
2. Show the round trip stays exact away from 90° but degenerates *at* 90°
   (gimbal lock) for Euler while the quaternion stays well-defined.
3. Compose two rotations both ways (matrix vs `quat_multiply`) and confirm
   they agree.

---

## 8. Exercises

**Easy**
1. Write `rot_z(theta)` from memory and verify `rot_z(0) == I`.
2. Compute the angle between `[2,0,0]` and `[0,3,0]` (expect 90°).
3. Convert `roll=0, pitch=0, yaw=180°` to a quaternion; predict `w` before running.

**Medium**
4. Given `world_T_a` and `world_T_b`, compute `a_T_b` (relative transform).
5. Prove numerically that `invert3d(T)` equals `np.linalg.inv(T)` for a rigid `T`.
6. Show that changing Euler order (ZYX vs XYZ) changes the resulting matrix.

**Hard**
7. Implement `slerp(q0, q1, t)` (quaternion interpolation) and sanity-check the
   endpoints and the midpoint.
8. Given three noisy 1D measurements, fuse them sequentially and show the final
   variance is smaller than each input.
9. Recover the rotation axis and angle from a rotation matrix using eigen-analysis.

---

## 9. Assignments (real-world style)

**A1 — Gripper localization.** Given base→shoulder, shoulder→elbow,
elbow→gripper transforms (rotation + link length each), compute the gripper
position and orientation in the base frame. Compare against
`phase02_arm_reach_visualizer.forward_kinematics`.

**A2 — Camera-to-world mapping.** A camera on a mobile robot detects an object at
a known `(x,y)` in the camera frame. Given the robot's pose in the world and the
camera's mount pose on the robot, output the object's world coordinates and the
transform you used. Verify with the inverse.

**A3 — Odometry fusion.** Fuse a wheel-odometry position estimate with a GPS
reading (both Gaussian, different variances) using the 1D update. Report fused
mean, variance, and Kalman gain, and explain which sensor dominated and why.

---

## 10. Mini Project — reusable transform library + arm reach visualizer

**Deliverables (built and verified):**
- [`scripts/phase02_transforms.py`](../../scripts/phase02_transforms.py) — the
  reusable `transforms` toolkit (carry it into later phases).
- [`scripts/phase02_arm_reach_visualizer.py`](../../scripts/phase02_arm_reach_visualizer.py)
  — forward kinematics + workspace plot.
- [`assets/phase02_arm_reach.png`](../../assets/phase02_arm_reach.png) — export.

**Acceptance criteria**
- [x] `python phase02_transforms.py` prints `ALL PASSED` (round-trip tests over
  2000 random rotations, `SE(2)`/`SE(3)` invert, quaternion compose).
- [x] Visualizer computes correct max reach (`2.10 m` for links `1.0/0.7/0.4`).
- [x] Visualizer exports a PNG showing arm pose + reachable workspace.
- [x] No dependency beyond `numpy` (+ optional `matplotlib` for the plot).

**Stretch goals**
- Add `slerp` and animate a rotation as a GIF.
- Extend forward kinematics to 3D with out-of-plane joints.
- Add joint limits + collision-free reach shading.
- Package the library as an installable `pip` module with `pytest` tests.

---

## 11. Assessment

**Knowledge**
- *Q: Why does robotics prefer quaternions over Euler angles?*
  A: No gimbal lock, compact (4 numbers), cheap to renormalize, smooth
  interpolation (slerp). Euler angles lose a DOF at pitch = ±90°.
- *Q: What does composing two transforms `A @ B` mean physically?*
  A: "B expressed relative to A's frame, then A relative to world" — walking a
  frame tree from the leaf outward.
- *Q: For a rotation matrix, what is the inverse and why?*
  A: The transpose, because rotations are orthonormal (`R Rᵀ = I`).

**Practical**
- *Q: Transform `[1,0]` in a sensor frame to world, given robot at `(5,2,90°)`
  and sensor at `(0.3,0,0)`.* A: `[5.0, 3.3]` (see demo 1).
- *Q: Compute forward kinematics of links `1.0, 0.7` at `45°, -30°`.*
  A: gripper ≈ `[1.383, 0.888]` (see demo 4).

**Troubleshooting**
- *Symptom: robot faces the wrong way after a rotation.* Likely a **degree/radian
  mixup** or **wrong multiplication order**. Check `deg2rad` at boundaries and the
  ZYX order.
- *Symptom: orientations drift or "explode" over time.* Likely a **non-normalized
  quaternion**. Renormalize after every composition (`quat_normalize`).
- *Symptom: `matrix_to_euler` gives weird roll/yaw near vertical.* That's
  **gimbal lock** at pitch = ±90° — expected; use quaternions instead.

---

## 12. References (free-first)

- **Books:** *Modern Robotics* (Lynch & Park) — free PDF + Coursera; *Robotics,
  Vision and Control* (Corke); *Planning Algorithms* (LaValle, free online).
- **Docs:** ROS2 TF2 tutorials; REP-103 (coordinate conventions); NumPy linalg docs.
- **Videos:** 3Blue1Brown *Essence of Linear Algebra* (intuition gold); Corke's
  Robot Academy transforms series.
- **Code:** `numpy`, `scipy.spatial.transform.Rotation`, `transforms3d`, `pytransform3d`.
- **Datasets (later phases):** TUM RGB-D, KITTI odometry (poses as `SE(3)`).

---

## 13. Best Practices

- **Radians internally**, convert only at UI/log boundaries.
- **Name frames explicitly** using `parent_T_child` (e.g. `world_T_cam`) so the
  chain reads left-to-right and mistakes are obvious.
- **Invert rigid transforms with the transpose shortcut**, not `np.linalg.inv`.
- **Normalize quaternions** after every operation.
- **Check orthonormality** (`R Rᵀ = I`, `det = 1`) when a rotation comes from data.
- **Prefer quaternions/matrices for storage**, Euler only for human display.

---

## 14. Common Mistakes

- **Degree/radian mixups** — passing degrees to `sin`/`cos`. Always `deg2rad`.
- **Wrong multiplication order** — `A @ B ≠ B @ A`; frame order matters.
- **Non-normalized quaternions** — silently distort rotations and scale.
- **Using `inv` on a huge transform chain** — accumulates numerical error; use
  the rigid-inverse shortcut.
- **Ignoring gimbal lock** — trusting Euler angles near pitch = ±90°.
- **Confusing active vs passive** rotations (rotating the point vs the frame).

---

## 15. Completion Checklist (before Phase 03)

- [ ] I can explain what a frame is and convert a point between two frames.
- [ ] I can build, apply, invert, and compose `SE(2)` and `SE(3)` transforms.
- [ ] I can convert Euler ↔ matrix ↔ quaternion and explain gimbal lock.
- [ ] I can state why ROS2/TF2 uses quaternions.
- [ ] I can compute forward kinematics of a planar arm by composing transforms.
- [ ] I can do a 1D Bayesian/Kalman update and read mean/variance.
- [ ] My transform library self-tests pass and the arm visualizer runs.

---

## Reflection questions
1. Where in *your* Azure/Databricks data pipelines have you already been doing
   linear algebra without calling it that — and how does that intuition transfer
   to transform composition?
2. If you had to debug a robot that "reaches 10 cm short" every time, which of the
   common mistakes in §14 would you check first, and how would you isolate it?
3. Sensor fusion shrinks uncertainty by combining noisy sources. What's the
   data-engineering analogue (e.g., reconciling two imperfect source systems),
   and does the Gaussian-fusion intuition hold there?

---

*Optional/commercial notes:* everything here is 100% open-source (Python, NumPy,
matplotlib). `scipy.spatial.transform.Rotation` is a batteries-included
alternative to the hand-rolled quaternion code — worth adopting in production, but
implementing it yourself once (as we did) builds the intuition.
