# agx_arm_wristcam

`agx_arm_wristcam` is the camera adapter package for Piper Studio. It is responsible for loading supported wrist cameras through one launch surface, normalizing them onto a stable ROS interface, and owning eye-in-hand calibration storage and selection.

## Design Goals

- Expose RealSense D435, Orbbec Astra U3, and OAK-D Max behind one package-owned interface.
- Standardize the wrist camera topic and TF contract so downstream packages do not depend on vendor-specific topics.
- Keep eye-in-hand calibration in-version and package-owned rather than hidden in user home directories.
- Support simulation, recorded-data replay, and real hardware with the same external interface.

## Planned Responsibilities

- Provide a common launch API for `camera_model`, `mount_name`, `namespace`, `parent_frame`, `calibration_profile`, `align_depth`, and `publish_pointcloud`.
- Publish or remap onto a standard interface rooted at `/wrist_camera/...`.
- Manage the TF chain from `gripper_base` through camera mount and camera optical frames.
- Store mount metadata and calibration profiles under `config/`.

## Implementation Instructions

1. Start with a driver-wrapper launch surface, not custom driver logic.
2. Define the standard camera interface first and keep it stable while adding vendors.
3. Add mount configuration files before adding camera-specific frame logic in code.
4. Keep calibration data as files under `config/`, selected explicitly at launch.
5. Add replay-friendly and simulation-friendly inputs before relying on live cameras.

## Interface Contract

- Default namespace root: `/wrist_camera`
- Intended default topics:
  - `/wrist_camera/color/image_raw`
  - `/wrist_camera/color/image_rect` (rectified, consumed by AprilTag detector)
  - `/wrist_camera/color/camera_info`
  - `/wrist_camera/depth/image_rect_raw`
  - `/wrist_camera/depth/camera_info`
  - `/wrist_camera/points`
- Intended TF chain:
  - `gripper_base -> camera_mount_link -> camera_link -> <optical frames>`
  - `gripper_base` is the real URDF link at the end of the standard AgileX
    gripper. Parenting off it keeps the chain valid in model-viz, Gazebo,
    MoveIt, and hardware bringup. Do not parent off `tcp_link`; that frame
    is only synthesized inside the MoveIt SRDF from `tcp_offset`.

## Package Layout

- `agx_arm_wristcam/`: package source and interface constants
- `launch/`: future camera bringup and calibration launch files
- `config/`: future mount and calibration metadata

## Validation Targets

- One-command launch for each supported camera model
- Explicit mount selection and calibration-profile selection
- Stable topics and TF across simulation, replay, and hardware