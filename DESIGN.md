# DESIGN — Proteo UUV Control Challenge (Exercises A + C)

> Status: **skeleton (step 1)**. Sections marked `TODO (Matteo)` contain the derivations
> and design choices that I write myself; implementation details follow once each
> section is settled.

## 0. Scope and assumptions

- Vehicle: over-actuated hovering UUV, BlueROV2 Heavy baseline (m = 8 thrusters > 6).
- Model: Fossen 6-DOF, body frame + NED, `M ν̇ + C(ν)ν + D(ν)ν + g(η) = τ`.
- Exercises: **A** (6-DOF stabilization + thruster allocation), **C** (periscope mast FSM,
  trapezoidal trajectory, IMU stabilization).
- Stack: ROS 2 Jazzy, Gazebo Harmonic (ros_gz), C++17, Eigen, gtest. Simulation only.
- PX4 is **not** in the running stack; §4 describes where a PX4 Offboard bridge would sit.

## 1. System architecture

### 1.1 ROS 2 node graph
TODO: diagram (sim ↔ bridge ↔ `uuv_controller` ↔ `periscope` ↔ GCS supervisor).

### 1.2 Topics, services, actions and QoS
TODO: table — name, type, producer → consumer, rate, QoS (`SensorDataQoS` for IMU/DVL/pressure,
reliable + transient-local for commands/state).

### 1.3 Frames and transformations
TODO: `world` (NED) / `base_link` (FRD) vs Gazebo/ROS ENU / FLU, REP-103/REP-105 conversion.

### 1.4 Control loop hierarchy
TODO: inner (attitude/depth/velocity) → allocation → thrusters; supervisory (FSM / interlocks).

## 2. Exercise A — 6-DOF stabilization and control allocation

### 2.1 Vehicle model (BlueROV2 Heavy parameters)
TODO (Matteo): M, D, g(η) parameters and sources.

### 2.2 Control law (A.1)
TODO (Matteo): cascaded PID with anti-windup or LQR; error definitions; g(η) feed-forward;
steady-state error target ±x°.

### 2.3 Thruster configuration matrix B (A.2)
TODO (Matteo): thruster positions r_i and directions d_i; column `b_i = [d_i; r_i × d_i]`.

**Raw data from the imported SDF** (`models/bluerov2_heavy/model.sdf`, Gazebo body frame
FLU: x forward, y left, z up, origin at `base_link`). The axis is the thruster joint axis
`(0,0,-1)` rotated by the link pose. All thrusters are **fixed** (no vectoring servos):
the "vectored" layout of the Heavy is only the fixed 45° mounting of thrusters 1-4.

| # | position r_i [m] (x, y, z) | joint axis in body frame | `thrust_coefficient` |
|---|----------------------------|--------------------------|----------------------|
| 1 | ( 0.140, -0.092, 0.000) | (-0.707, -0.707,  0) | +0.02 |
| 2 | ( 0.140,  0.092, 0.000) | (-0.707,  0.707,  0) | +0.02 |
| 3 | (-0.150, -0.092, 0.000) | ( 0.707, -0.707,  0) | -0.02 |
| 4 | (-0.150,  0.092, 0.000) | ( 0.707,  0.707,  0) | -0.02 |
| 5 | ( 0.118, -0.215, 0.064) | (0, 0, -1) | +0.02 |
| 6 | ( 0.118,  0.215, 0.064) | (0, 0, -1) | -0.02 |
| 7 | (-0.118, -0.215, 0.064) | (0, 0, -1) | -0.02 |
| 8 | (-0.118,  0.215, 0.064) | (0, 0, -1) | +0.02 |

Centre of mass: (0, 0, 0.011) m; centre of buoyancy: (0, 0, 0.06) m; mass 13 kg.
Open points before deriving B: (a) sign convention of a positive `cmd_thrust` along the
joint axis (to check in simulation, also against the coefficient sign), (b) whether r_i is
taken from `base_link` or from the CoM, (c) FLU → FRD conversion for the Fossen/NED model.

### 2.4 Allocation (A.3)
TODO (Matteo): `f = B† τ_d`; bounded case as QP
`min ½ fᵀWf + ρ‖s‖²  s.t.  Bf = τ_d + s,  f_min ≤ f ≤ f_max`; solver choice and fallback.

### 2.5 Stability, saturation and failsafe criteria
TODO.

## 3. Exercise C — Periscope mast, interlocks and IMU stabilization

### 3.1 FSM and interlocks (C.1)
TODO (Matteo): states RETRACTED / EXTENDING / DEPLOYED / RETRACTING / FAULT_HOLD, guards,
hysteresis on V and z, automatic retraction, fault latching and reset.

### 3.2 Trapezoidal trajectory (C.2)
TODO (Matteo): piecewise s(t), ṡ(t), s̈(t); triangular case when
`|Δs| < ṡ_max² / s̈_max`; tracking controller.

### 3.3 Optical / IMU stabilization (C.3)
TODO (Matteo): rate feed-forward from IMU gyro + attitude feedback on line-of-sight;
block diagram FSM → trajectory → actuator loop → stabilization loop.

## 4. Integration notes: PX4 Offboard and Nav2 (not implemented)
TODO: where `/fmu/in/*` and `/fmu/out/*` would replace the sim bridge, timing/determinism.

## 5. Verification plan
TODO: unit tests (gtest) per library, simulation scenarios, acceptance criteria.
