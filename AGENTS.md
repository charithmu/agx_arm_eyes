# agx_arm_wristcam Agent Guide

- This package owns wrist camera integration and eye-in-hand calibration for Piper Studio.
- Keep the package camera-vendor-agnostic at its external boundary. Vendor-specific topics and parameters must be normalized here, not leaked downstream.
- Preserve a stable standard interface for topics and TF so `agx_arm_detect`, `agx_arm_graspgen`, and `agx_arm_manipulation` can depend on this package without vendor branches.
- Treat calibration as package-owned data. Store mount metadata and calibration profiles under `config/` with predictable naming.
- Prefer launch wrappers and configuration files over custom camera-driver logic. Reuse upstream camera drivers whenever practical.
- Maintain a sim-first story: replay or simulation inputs should exercise the same external interface before hardware-only paths are added.