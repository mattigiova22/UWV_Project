# BlueROV2 Heavy Gazebo model — source and license

- **Upstream:** https://github.com/Rezenders/bluerov2_ignition, `models/bluerov2_heavy`,
  commit `909f0914b5cd8a9470a0ae43ba0d83a9de1a3330` (2024-02-22).
- **License:** MIT (as declared in the upstream `package.xml`).
- **Model authors:** Evan Palmer (author), Clyde McQueen (maintainer).
- **Meshes:** Blue Robotics, via GrabCAD
  ([BlueROV2](https://grabcad.com/library/bluerov2-1),
  [T200 thruster](https://grabcad.com/library/bluerobotics-t200-thruster-1)).
- **Hydrodynamic parameters:** from
  [ROV-Simulator](https://github.com/ROV-Simulator/ROV-Simulator)
  ("An Open-Source Benchmark Simulator: Control of a BlueROV2 Underwater Robot").

## Changes made in this repository

1. Removed the `ArduPilotPlugin` block: this project runs no ArduSub/PX4 SITL; the
   allocation node publishes thrust (N) directly on
   `/model/bluerov2_heavy/joint/thrusterN_joint/cmd_thrust`.
2. Updated comments (IMU frame note, provenance header).

Geometry, inertia, hydrodynamics and thruster plugins are unchanged from upstream.
