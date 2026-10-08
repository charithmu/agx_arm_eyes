"""Shared contract constants for the agx_arm_wristcam package."""

SUPPORTED_CAMERAS = (
    "realsense_d435",
    "astra_u3",
    "oakd_max",
)

DEFAULT_CAMERA_NAMESPACE = "wrist_camera"

DEFAULT_CAMERA_TOPICS = {
    "color_image": "color/image_raw",
    "color_image_rect": "color/image_rect",
    "color_info": "color/camera_info",
    "depth_image": "depth/image_rect_raw",
    "depth_info": "depth/camera_info",
    "points": "points",
}

DEFAULT_TF_CHAIN = (
    "gripper_base",
    "camera_mount_link",
    "camera_link",
)
# `gripper_base` is the real URDF link at the end of the standard AgileX
# gripper (see agx_arm_description piper_with_gripper xacros). This is stable
# across MoveIt, model-viz, Gazebo, and hardware bringup paths. Avoid parenting
# off `tcp_link`: it is synthesized only inside the MoveIt SRDF from
# `tcp_offset` and is not present in plain URDF or model-viz launches.