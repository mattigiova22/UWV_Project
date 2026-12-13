// Exercise A.1 - 6-DOF stabilization (depth z, attitude phi/theta/psi) and
// surge/sway velocity tracking, with hydrostatic restoring-force compensation g(eta).
//
// Planned API (step 2, see DESIGN.md section A.1): cascaded PID with anti-windup,
// output = desired generalized force tau_d in R^6, consumed by the allocator.
#pragma once

namespace uuv_control::controller
{
}  // namespace uuv_control::controller
