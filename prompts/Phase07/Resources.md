# Phase 07 – Resources

## Datasets (for sensors you don't own)
- KITTI — LiDAR + stereo + camera (autonomous driving)
- TUM RGB-D — depth camera + ground truth
- EuRoC MAV — IMU + stereo
- See [../../DATASETS.md](../../DATASETS.md) for more.

## Docs / Drivers
- ROS2 sensor_msgs — message types for cameras, IMU, LaserScan, PointCloud2
- `image_pipeline`, `camera_calibration` (ROS2)
- RPLIDAR ROS2 driver, RealSense ROS2 wrapper (optional hardware)
- MPU6050 / HC-SR04 datasheets

## Video
- Articulated Robotics — sensors on a ROS2 robot
- First Principles of Computer Vision (YouTube) — camera/depth fundamentals

## Hardware (Kit 3 in BOM)
- MPU6050, HC-SR04, Pi Camera / USB webcam, level shifter. See [../../BOM.md](../../BOM.md).

## Interview Angle
- Given a use case + budget, justify a sensor suite and explain fusion/calibration needs.
