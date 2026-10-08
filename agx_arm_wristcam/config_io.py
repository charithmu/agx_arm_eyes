"""Minimal camera setup resolver for the wrist camera package.

This keeps the workspace launch path importable during the package rename.
It intentionally supports only the default placeholder configuration until
the full camera contract is implemented.
"""

from __future__ import annotations

import os

from ament_index_python.packages import get_package_share_directory

from .contracts import DEFAULT_CAMERA_NAMESPACE, SUPPORTED_CAMERAS


DEFAULT_CAMERA_MODEL = "realsense_d435"
DEFAULT_CALIBRATION_NAME = "factory"


def resolve_camera_setup(
    camera_model: str,
    calibration_name: str,
    namespace: str,
) -> dict[str, str]:
    """Resolve the current placeholder wrist camera configuration.

    Until the full config schema lands, the workspace defaults to the nominal
    RealSense D435 camera description and factory extrinsics.
    """

    resolved_camera_model = camera_model or DEFAULT_CAMERA_MODEL
    resolved_calibration_name = calibration_name or DEFAULT_CALIBRATION_NAME
    resolved_namespace = namespace or DEFAULT_CAMERA_NAMESPACE

    if resolved_camera_model not in SUPPORTED_CAMERAS:
        supported = ", ".join(SUPPORTED_CAMERAS)
        raise ValueError(
            f"Unsupported camera_model '{resolved_camera_model}'. Supported values: {supported}."
        )

    if resolved_camera_model != DEFAULT_CAMERA_MODEL:
        raise ValueError(
            "Only the placeholder 'realsense_d435' configuration is available during the rename step."
        )

    if resolved_calibration_name != DEFAULT_CALIBRATION_NAME:
        raise ValueError(
            "Only the placeholder 'factory' calibration is available during the rename step."
        )

    share_dir = get_package_share_directory("agx_arm_wristcam")
    camera_config_file = os.path.join(share_dir, "config", "realsense_d435.yaml")
    extrinsic_file = os.path.join(
        share_dir,
        "config",
        "extrinsics",
        "realsense_d435__factory.yaml",
    )

    return {
        "camera_model": resolved_camera_model,
        "calibration_name": resolved_calibration_name,
        "namespace": resolved_namespace,
        "camera_config_file": camera_config_file,
        "extrinsic_file": extrinsic_file,
    }