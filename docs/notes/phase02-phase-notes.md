# Phase Notes — Phase 02: Engineering Mathematics for Robotics

- **Date started:** 2026-07-06
- **Date completed:** 2026-07-06
- **Estimated hours / actual hours:** ~20 / _fill in actual_

## Key Concepts Learned
- Coordinate frames (world/robot/sensor/camera) and why everything must be
  expressed in one shared frame before a robot can act.
- Geometry robotics needs: dot product (alignment), cross product (perpendicular
  axis / right-hand rule), distances, angles, lines/planes.
- Linear algebra: matrix multiply = chaining operations (non-commutative),
  rotation inverse = transpose, eigenvector-as-rotation-axis, SVD as
  rotate-scale-rotate (ICP/calibration).
- Rigid-body transforms: `SE(2)` (3×3) and `SE(3)` (4×4) homogeneous matrices;
  apply/invert/compose all reduce to matrix multiply.
- Orientation representations: Euler ↔ rotation matrix ↔ quaternion, gimbal lock
  at pitch = ±90°, and why ROS2/TF2 store quaternions.
- Probability: Gaussian belief (mean/covariance), Bayes update, 1D Kalman-style
  sensor fusion shrinks variance.

## Practical Work Done
- Built a reusable transform library
  [scripts/phase02_transforms.py](../../scripts/phase02_transforms.py) — self-tests
  pass (`ALL PASSED`) over 2000+ random rotations.
- Ran six narrated concept demos
  [scripts/phase02_demo.py](../../scripts/phase02_demo.py) (frames, geometry,
  linear algebra, transform chain, orientation + gimbal lock, Bayesian fusion).
- Built the arm-reach visualizer
  [scripts/phase02_arm_reach_visualizer.py](../../scripts/phase02_arm_reach_visualizer.py)
  and exported [assets/phase02_arm_reach.png](../../assets/phase02_arm_reach.png)
  (max reach 2.10 m, 15,625 sampled configs).
- Full write-up: [Phase02-Engineering-Mathematics.md](Phase02-Engineering-Mathematics.md),
  theory in [phase02-theory.md](phase02-theory.md), practical in
  [phase02-practical.md](phase02-practical.md).

## Diagrams Produced
- Coordinate-frames tree for a mobile robot (Mermaid) — in the phase deliverable.
- TF-style transform tree for a robot arm (Mermaid) — in the phase deliverable.
- Measurement-to-world sequence diagram (Mermaid) — in the phase deliverable.
- Arm reach & workspace scatter plot (matplotlib PNG) — in assets/.

## Mini Project
- **Repo/link:** [scripts/phase02_transforms.py](../../scripts/phase02_transforms.py) +
  [scripts/phase02_arm_reach_visualizer.py](../../scripts/phase02_arm_reach_visualizer.py)
- **What it does:** a reusable 2D/3D transform toolkit (build/apply/invert/compose,
  Euler↔matrix↔quaternion) plus a planar N-link forward-kinematics arm-reach
  visualizer.
- **Tradeoffs & decisions:** hand-rolled quaternion math (instead of scipy) to
  build intuition; radians-internal convention; rigid-inverse via transpose for
  numerical stability; matplotlib kept optional so core math has zero non-numpy deps.

## Assessment Results
- Knowledge: _self-score after answering the phase assessment questions_
- Practical: _self-score after completing the labs_
- Troubleshooting: _self-score after the troubleshooting Q&A_

## Open Questions / To Revisit
- When to switch from hand-rolled transforms to `scipy.spatial.transform.Rotation`
  or `pytransform3d` in production?
- How does covariance propagate through a chain of transforms (needed for EKF-SLAM)?

## Links
- Prompt used: [.github/prompts/phase02-engineering-mathematics.prompt.md](../../.github/prompts/phase02-engineering-mathematics.prompt.md)
- References that helped: see the References section of the Phase 02 deliverable
  and the Resources section of the phase prompt.
