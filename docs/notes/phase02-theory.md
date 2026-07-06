# Phase 02 · Theory — Engineering Mathematics for Robotics

> Standalone copy of the **Theory** section of
> [Phase02-Engineering-Mathematics.md](Phase02-Engineering-Mathematics.md).
> Intuition first → minimal formula → runnable Python. All snippets align with
> [`scripts/phase02_transforms.py`](../../scripts/phase02_transforms.py) and
> [`scripts/phase02_demo.py`](../../scripts/phase02_demo.py).

---

## 2.1 Coordinate systems and frames — why frames matter

**Intuition.** A robot never knows where things are absolutely. A camera says
"box is 1 m ahead of *me*"; wheels say "*I* moved 0.3 m". To act, everything must
be expressed in one shared frame (`world` or `base_link`). A **frame** is an
origin plus a set of axes. Converting between frames is the most-used operation
in robotics.

Typical chain: `world`/`map` → `base_link` → `sensor`/`camera` → `object`.
Each arrow is a **transform**.

**Formula.**

$$p_B = R\, p_A + t$$

```python
import numpy as np
R = np.array([[0, -1], [1, 0]])   # 90° rotation
t = np.array([5.0, 2.0])
p_A = np.array([1.0, 0.0])
p_B = R @ p_A + t                 # -> [5. 3.]
```

---

## 2.2 Geometry: points, vectors, dot/cross, distance, angle

**Intuition.**
- **Dot product** → alignment / projection / angle between vectors.
- **Cross product** (3D) → a vector perpendicular to both (right-hand rule);
  defines rotation axes and surface normals.
- **Norm** → length / distance.

**Formulas.** $a\cdot b = \|a\|\|b\|\cos\theta$ and
$\|a\times b\| = \|a\|\|b\|\sin\theta$.

```python
a, b = np.array([1.,0.,0.]), np.array([1.,1.,0.])
dot   = np.dot(a, b)                                   # 1.0
cross = np.cross(a, b)                                 # [0,0,1]
angle = np.degrees(np.arccos(dot/(np.linalg.norm(a)*np.linalg.norm(b))))  # 45°
dist  = np.linalg.norm(a - b)                          # 1.0
```

**Lines & planes.** A line: point + direction, `p(s) = p0 + s·d`. A plane: point +
normal `n`, satisfying `n·(p − p0) = 0`. Point-to-plane distance uses the dot
product with the unit normal — the basis of plane-fitting for floors/walls in
point clouds.

---

## 2.3 Matrices and linear algebra used in robotics

**Intuition.** A matrix is a function that reshapes space (rotate, scale,
project). Multiplying matrices chains those functions — same idea as chaining
pandas/Spark transforms.

- **Multiplication** composes operations; **not commutative** (order matters).
- **Inverse** undoes an operation. For a pure rotation, inverse = **transpose**
  ($R^{-1} = R^{\top}$).
- **Eigenvectors/eigenvalues**: directions left unchanged (only scaled). A 3D
  rotation's real eigenvector is its **axis of rotation**.
- **SVD** ($M = U\Sigma V^{\top}$): "rotate, scale, rotate". Used in ICP point-cloud
  alignment, calibration, and best-fit rotations.

```python
R = np.array([[0.866, -0.5], [0.5, 0.866]])   # 30°
np.allclose(np.linalg.inv(R), R.T)            # True
U, S, Vt = np.linalg.svd(np.array([[3.,1.],[0.,2.]]))  # S ~ [3.257, 1.842]
```

---

## 2.4 Rigid-body transformations (homogeneous transforms)

**Intuition.** Pack rotation `R` and translation `t` into one **homogeneous
matrix** (3×3 in 2D, 4×4 in 3D) so "apply" and "chain" both become matrix
multiply.

$$T = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix}, \qquad
\tilde p_B = T\, \tilde p_A$$

```python
def transform2d(x, y, th):
    c, s = np.cos(th), np.sin(th)
    return np.array([[c, -s, x], [s, c, y], [0, 0, 1]])

world_T_robot = transform2d(5, 2, np.pi/2)
robot_T_cam   = transform2d(0.3, 0, 0)
world_T_cam   = world_T_robot @ robot_T_cam
```

**Rigid inverse shortcut:** $T^{-1} = \begin{bmatrix} R^{\top} & -R^{\top}t \\ 0 & 1\end{bmatrix}$
— faster and cleaner than a generic inverse.

---

## 2.5 Orientation: Euler, rotation matrices, quaternions

**Intuition.**
- **Euler angles** (roll, pitch, yaw): human-readable, but **gimbal lock** at
  pitch = ±90° collapses two axes.
- **Rotation matrices**: unambiguous, 9 numbers / 6 constraints.
- **Quaternions** (`w,x,y,z`): no gimbal lock, compact, cheap to renormalize,
  smooth to interpolate (slerp). **Why ROS2/TF2 use them.**

$$R = R_z(\text{yaw})\,R_y(\text{pitch})\,R_x(\text{roll}) \quad (\text{ZYX, ROS})$$

```python
from scripts.phase02_transforms import euler_to_quat, quat_to_euler
q = euler_to_quat(*np.radians([10, 25, 40]))   # unit (w,x,y,z)
np.degrees(quat_to_euler(q))                    # ~[10, 25, 40]
```

**Gimbal lock:** at pitch = 90°, roll and yaw rotate about the same world axis, so
their individual values become ambiguous — the matrix is fine, the *Euler
decomposition* is not.

---

## 2.6 Probability essentials for robotics

**Intuition.** Sensors are noisy. Model belief as a **Gaussian**: mean (best
guess) + variance/covariance (uncertainty). **Bayes' rule** updates belief with a
new measurement; fusing two Gaussians *shrinks* variance — more certain than
either alone. This is the core of Kalman filters, EKF, and SLAM back-ends.

$$P(x\mid z) \;\propto\; P(z\mid x)\,P(x)$$

For two 1D Gaussians (prior + measurement), the fused estimate is:

$$k = \frac{\sigma_1^2}{\sigma_1^2 + \sigma_2^2}, \quad
\mu = \mu_1 + k(\mu_2 - \mu_1), \quad
\sigma^2 = (1-k)\,\sigma_1^2$$

```python
def fuse(mu1, var1, mu2, var2):
    k = var1 / (var1 + var2)          # Kalman gain
    return mu1 + k*(mu2 - mu1), (1-k)*var1
fuse(10.0, 4.0, 12.0, 1.0)            # -> (11.6, 0.8)
```

**Mean/covariance intuition:** the mean is *where*; the covariance is *how sure
and in which directions*. A wide covariance ellipse = uncertain; sensor fusion
tightens it.

---

## Reflection
- Which of these six topics maps most directly onto tabular/matrix thinking you
  already use in data engineering?
- Where would a wrong multiplication order or a degree/radian slip cause the most
  damage downstream in a robot system?
