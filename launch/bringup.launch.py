from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument("camera_model", default_value="realsense_d435"),
            DeclareLaunchArgument("calibration_name", default_value="factory"),
            DeclareLaunchArgument("namespace", default_value="wrist_camera"),
            DeclareLaunchArgument("start_driver", default_value="true"),
            LogInfo(
                msg=[
                    "agx_arm_wristcam placeholder bringup: camera=",
                    LaunchConfiguration("camera_model"),
                    " calibration=",
                    LaunchConfiguration("calibration_name"),
                    " namespace=",
                    LaunchConfiguration("namespace"),
                    ". Driver implementation is pending.",
                ]
            ),
        ]
    )