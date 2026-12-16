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

### Gazebo GUI (X11)

Linux host:

```bash
xhost +local:docker                       # once per login, on the host
docker compose build                      # rebuild after pulling changes
docker compose run --rm dev
xeyes                                     # sanity check: a window must appear
colcon build && source install/setup.bash
gz sim -v 4 -r bluerov2_heavy_test.sdf
```

If the window is black or Gazebo crashes on the GUI side, use software rendering
(`LIBGL_ALWAYS_SOFTWARE=1 gz sim ...`) or pass the GPU with
`-f docker/compose.gpu.yml`. On Windows 11 with Docker Desktop, add
`-f docker/compose.wsl.yml` (WSLg). The VS Code Dev Container (`.devcontainer/`) uses the
same `dev` service.

The `dev` service (and the Dev Container) mounts the whole repo at
`/workspaces/uwv_project`; build from `/workspaces/uwv_project/ros2_ws`.

Inside the dev container:

```bash
colcon build --cmake-args -DCMAKE_BUILD_TYPE=Release
colcon test --packages-select uuv_control && colcon test-result --verbose
source install/setup.bash
ros2 launch uuv_control a.launch.py   # or c.launch.py / all.launch.py
```

Build policy: C++17, `-Wall -Wextra -Wpedantic -Werror` (disable `-Werror` with
`-DUUV_WARNINGS_AS_ERRORS=OFF`).

## Third-party assets

- `ros2_ws/src/uuv_control/models/bluerov2_heavy/`: BlueROV2 Heavy Gazebo model from
  [Rezenders/bluerov2_ignition](https://github.com/Rezenders/bluerov2_ignition) (MIT),
  meshes by Blue Robotics. ArduPilot plugin removed; details in the model's `SOURCE.md`.
  After `source install/setup.bash`, `GZ_SIM_RESOURCE_PATH` includes the package models and
  worlds, so `gz sim -v 3 -r bluerov2_heavy_test.sdf` loads the vehicle in a minimal water world.

## Results

TODO (step 4): plots for reference tracking, disturbance rejection, thruster saturation,
interlock/failsafe and recovery.

## Engineering log

| Date | Step | What was done | How it was verified |
|------|------|---------------|---------------------|
| 2026-12-14 | 2a | Allocation: B (6x8) derived by hand (cols 1, 6) and completed numerically, fixed in YAML; pseudo-inverse allocator; cross-check with JMSE paper | 12 gtest (hand columns, rank 6, decoupling via pure heave, B B+ = I, min-norm), zero warnings; gz Thruster.cc source read for thrust sign |
| 2026-12-14 | 1d | Dev service mounts the full repo at /workspaces/uwv_project (VS Code default), /dev/dri passed in devcontainer | `docker compose config` with each override |
| 2026-12-14 | 1c | Gazebo GUI from the container: X11 env/socket, XDG runtime dir, software-GL switch, GPU and WSLg compose overrides, VS Code devcontainer | `docker compose config` with each override; GUI to be confirmed on Matteo's host |
| 2026-12-14 | 1b | Imported BlueROV2 Heavy model (MIT), removed ArduPilot plugin, added GZ_SIM_RESOURCE_PATH env hook and minimal test world; thruster poses/axes tabulated in DESIGN.md §2.3 | SDF/world XML parse, `colcon build` zero warnings, env hook exports path |
| 2026-12-13 | 1 | Docker env, package skeleton, lifecycle node stubs, launch/config, DESIGN/README skeletons | `colcon build` with zero warnings, all gtest pass, `all.launch.py` starts both nodes; full `docker compose build` + `run test` verified on my machine |

## AI usage log

The challenge allows AI assistance but not AI-only work. Derivations and design choices
are mine; AI was used as a coding/review assistant. Every AI output was reviewed and
verified (build, unit tests, simulation) before being kept.

| # | Date | Tool | Prompt (summary) | Output used for | Verification |
|---|------|------|------------------|-----------------|--------------|
| 1 | 2026-12-13 | Claude (Claude Code) | Plan the repo structure and environment for exercises A + C (ROS 2 Jazzy, Gazebo Harmonic, Docker) | Repo layout (approved by me), scope decision: simulation only, PX4 described not integrated | Manual review against the test PDF requirements |
| 2 | 2026-12-13 | Claude (Claude Code) | Write Dockerfile, docker-compose, ament_cmake skeleton with pure library + gtest + lifecycle node stubs | Step 1 scaffold | Built in `osrf/ros:jazzy-desktop`: zero warnings, tests pass, launch starts nodes |
| 3 | 2026-12-14 | Claude (Claude Code) | Import the BlueROV2 Heavy model from bluerov2_ignition, adapt for the stack, list thruster poses and axes from the SDF | Model files, SOURCE.md, test world, raw thruster table (B matrix derived by me, not by AI) | XML parse, build, axes computed from SDF rpy with numpy; thrust sign convention still to verify in simulation |
| 4 | 2026-12-14 | Claude (Claude Code) | Draw the thruster layout (top/side/front views, angles, distances) from the SDF | `docs/thruster_layout.png` used as input for my own derivation of B | Checked view orientations and occlusions by hand against the SDF table |
| 5 | 2026-12-14 | Claude (Claude Code) | Check my hand-derived B columns 1 and 6 against the paper's 4x8 B; fill the remaining columns numerically; pseudo-inverse allocator + tests | Remaining 6 columns of B, sign/lever comparison with the paper, allocator code | My columns 1 and 6 reproduced exactly; paper relation B_paper = T·B·S checked numerically; gz Thruster source read to confirm thrust sign; gtest |
| 6 | 2026-12-15/16 | Claude (Claude Code) | Explain Fossen's model, write M, C, D, g for our SDF, guide the hover linearisation step by step; MATLAB symbolic script for the Jacobians | Explanations; `docs/matlab/linearize_fossen.m` | Kinematic rows linearised by me by hand; full A, B cross-checked with an independent SymPy script |
