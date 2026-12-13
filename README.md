# Proteo UUV Control Challenge — Exercises A + C

Over-actuated hovering UUV (BlueROV2 Heavy baseline) in ROS 2 Jazzy + Gazebo Harmonic:

- **Exercise A** — 6-DOF stabilization (depth, attitude) with surge/sway tracking and thruster allocation (`τ = B f`).
- **Exercise C** — periscope mast deterministic FSM with safety interlocks, trapezoidal trajectory, IMU stabilization.

Design and math: see [DESIGN.md](DESIGN.md).

## Repository layout

```
.
├── Dockerfile               # Ubuntu 24.04 + ROS 2 Jazzy + Gazebo Harmonic + Eigen/gtest
├── docker-compose.yml       # dev / test / sim services
├── DESIGN.md                # architecture and mathematics
├── README.md                # this file: setup, results, engineering + AI log
├── results/                 # bags, CSV and plots produced by the scenarios
└── ros2_ws/src/uuv_control/
    ├── include/uuv_control/ # pure C++17 library headers (no ROS)
    ├── src/lib/             # allocation, controller, periscope_fsm, trapezoid_traj
    ├── src/nodes/           # thin ROS 2 lifecycle nodes
    ├── test/                # gtest on the pure libraries
    ├── launch/              # a.launch.py, c.launch.py, all.launch.py
    ├── config/              # YAML: gains, limits, thruster geometry, thresholds
    └── worlds/, models/     # Gazebo world and BlueROV2 Heavy model
```

## Quick start

Requirements: Docker + Docker Compose v2 (Linux host recommended for the Gazebo GUI).

```bash
docker compose build              # build the environment image
docker compose run --rm test      # build the workspace and run all unit tests
docker compose run --rm dev       # interactive shell (source is bind-mounted)
xhost +local:docker && docker compose up sim   # full simulation (A + C)
```

Inside the dev container:

```bash
colcon build --cmake-args -DCMAKE_BUILD_TYPE=Release
colcon test --packages-select uuv_control && colcon test-result --verbose
source install/setup.bash
ros2 launch uuv_control a.launch.py   # or c.launch.py / all.launch.py
```

Build policy: C++17, `-Wall -Wextra -Wpedantic -Werror` (disable `-Werror` with
`-DUUV_WARNINGS_AS_ERRORS=OFF`).

## Results

TODO (step 4): plots for reference tracking, disturbance rejection, thruster saturation,
interlock/failsafe and recovery.

## Engineering log

| Date | Step | What was done | How it was verified |
|------|------|---------------|---------------------|
| 2026-12-13 | 1 | Docker env, package skeleton, lifecycle node stubs, launch/config, DESIGN/README skeletons | `colcon build` with zero warnings, all gtest pass, `all.launch.py` starts both nodes; full `docker compose build` + `run test` verified on my machine |

## AI usage log

The challenge allows AI assistance but not AI-only work. Derivations and design choices
are mine; AI was used as a coding/review assistant. Every AI output was reviewed and
verified (build, unit tests, simulation) before being kept.

| # | Date | Tool | Prompt (summary) | Output used for | Verification |
|---|------|------|------------------|-----------------|--------------|
| 1 | 2026-12-13 | Claude (Claude Code) | Plan the repo structure and environment for exercises A + C (ROS 2 Jazzy, Gazebo Harmonic, Docker) | Repo layout (approved by me), scope decision: simulation only, PX4 described not integrated | Manual review against the test PDF requirements |
| 2 | 2026-12-13 | Claude (Claude Code) | Write Dockerfile, docker-compose, ament_cmake skeleton with pure library + gtest + lifecycle node stubs | Step 1 scaffold | Built in `osrf/ros:jazzy-desktop`: zero warnings, tests pass, launch starts nodes |
