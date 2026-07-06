---
mode: agent
description: 'Phase 12 · Computer Vision — deep theory of image formation, CNNs, detection/segmentation/tracking and depth, then a real-time YOLO+tracking ROS2 node. Docker + ONNX, CPU-friendly.'
---

# Phase 12 · Computer Vision for Robotics

**Stage:** C – Robotics Core · **Est. hours:** ~35 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** CPU works via ONNX Runtime; an NVIDIA GPU helps but is optional. Uses public datasets + your Phase-11 bags. Everything in Docker.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Computer Vision Engineer, Principal AI Engineer,
Principal Robotics Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain the theory from first principles — image
formation and the pinhole camera model, convolution, how CNNs learn features, the math of camera
calibration and depth from stereo, and how detectors/trackers work — then build real ROS2 nodes.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. Comfortable with ROS2 basics and simulation. ZERO deep CV background. Goal: Robotics
Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: Python, OpenCV, PyTorch, Ultralytics YOLO (v11+), ONNX Runtime, ROS2 Jazzy.
- Open-source first. CPU-friendly (ONNX Runtime); GPU/TensorRT optional. Everything in Docker.
- Deep theory FIRST, then practical: derive the pinhole model, convolution, and stereo-depth
  geometry; explain CNNs and detection heads with real intuition before the code.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 12: Computer Vision
1. Image fundamentals: pixels, colorspaces, filtering, edges, contours, morphology (OpenCV) — with
   the math of convolution.
2. Classical CV: feature detection/matching, homography, camera calibration (pinhole model,
   intrinsics/extrinsics, distortion) — derive it.
3. Deep learning for vision: CNN intuition (what convolution + pooling learn); using pretrained
   models responsibly.
4. Object detection with YOLO (v11+): the detection-head idea, inference, training on a custom
   dataset, metrics (IoU, precision/recall, mAP — derive them).
5. Segmentation (instance/semantic) and when to use it.
6. Object tracking (ByteTrack/DeepSORT-style) across frames — the association problem.
7. OCR for robots (reading labels/signs).
8. Depth estimation: stereo (disparity geometry), RGB-D, and monocular depth — link to Phase 07.
9. Vision-Language Models (VLMs): open-vocabulary detection, scene understanding, grounding language
   to pixels (concept + a practical demo).
10. ROS2 integration: subscribe to camera topics, run inference, publish detections/markers.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying math and visuals; genuinely derive the
   pinhole model, convolution, stereo depth, and the detection metrics.
3. Practical — OpenCV pipeline; YOLO inference; train on a small custom set; tracking; depth; a VLM demo.
4. Architecture — Mermaid: a perception node pipeline (camera -> preprocess -> model -> postprocess ->
   ROS2 topics); a training/inference lifecycle diagram.
5. Real World — how vision is used in AMRs, inspection, pick-and-place, and AVs; limitations/failure modes.
6. Code — complete: an OpenCV pipeline; a YOLO ROS2 node that consumes a camera topic and publishes
   detections + visualization markers; a tracking node; an ONNX export + inference example. Explain files.
7. Labs — multiple (calibrate a camera, detect objects on a dataset/bag, train a tiny detector, track,
   estimate depth, run open-vocabulary detection with a VLM).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., build a package-detection node for a warehouse robot).
10. Mini Project — a real-time object detection + tracking ROS2 node running on a camera topic (live
    or from a Phase-11 bag), publishing tracked detections. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "detections lag / low FPS").
12. References — docs, model zoos, datasets, papers, videos.
13. Best Practices — calibration, dataset quality, augmentation, evaluation, ONNX for portability.
14. Common Mistakes — training/serving skew, no calibration, ignoring FPS/latency, class imbalance.
15. Completion Checklist — what I must be able to do before Phase 13.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code, Docker + dataset instructions.
- CPU path required; mark GPU/TensorRT as optional. End with 3 reflection questions.
````

## Phase-specific notes

- Feed the node with **your Phase-11 recorded bag** or a webcam — no special hardware required.
- **Export to ONNX** now; Phase 17 (Edge AI) optimizes these models for deployment.
- Use small custom datasets (Roboflow) to practice training without huge compute.

## Completion checklist (tick before Phase 13)

**Knowledge**
- [ ] I understand pixels, colorspaces, filtering, contours, and the math of convolution.
- [ ] I can derive the pinhole camera model and camera calibration (intrinsics/extrinsics).
- [ ] I understand detection vs segmentation vs tracking, and can derive IoU/mAP.
- [ ] I understand depth estimation (stereo disparity/RGB-D/monocular).
- [ ] I understand what VLMs add for robotics perception.

**Practical**
- [ ] I built an OpenCV processing pipeline and calibrated a camera.
- [ ] I ran YOLO inference and trained on a small custom dataset.
- [ ] I tracked objects across frames and estimated depth on a dataset.
- [ ] I ran an open-vocabulary/VLM detection demo.
- [ ] I exported a model to ONNX and ran ONNX Runtime inference.

**Mini project**
- [ ] Real-time detection + tracking ROS2 node runs on a camera topic/bag and publishes results.

**Reflection**
- [ ] Answered the 3 reflection questions and logged FPS/latency observations.

## Resources

**Docs / libraries** — OpenCV (https://docs.opencv.org), Ultralytics YOLO (https://docs.ultralytics.com), PyTorch (https://pytorch.org), ONNX Runtime (https://onnxruntime.ai), ROS2 image_pipeline / cv_bridge / vision_msgs.

**Datasets / annotation** — COCO, Pascal VOC, Open Images, Roboflow Universe (see [../../DATASETS.md](../../DATASETS.md)).

**Courses / video** — Stanford CS231n, First Principles of Computer Vision, Ultralytics tutorials.

**VLMs** — Grounding DINO, OWL-ViT, SAM (segment anything). **Interview angle** — mAP, training/serving skew, hitting target FPS on edge.

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase12-Computer-Vision.md`
- Theory → `docs/notes/phase12-theory.md` · Practical → `docs/notes/phase12-practical.md`
- Fill `docs/notes/phase12-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Vision nodes/code → `scripts/` · exported models/diagrams → `assets/`
