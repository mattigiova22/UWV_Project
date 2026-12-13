// Exercise A.2 / A.3 - Thruster configuration matrix and force allocation.
//
// Planned API (to be filled in step 2, see DESIGN.md section A.2-A.3):
//   * Thruster geometry (position r_i, unit direction d_i, force bounds) from YAML.
//   * B in R^{6 x m}, column i = [ d_i ; r_i x d_i ]  so that  tau = B f.
//   * Unconstrained allocation  f = B^+ tau_d  (Moore-Penrose pseudo-inverse).
//   * Bounded allocation  f_min <= f_i <= f_max  (QP, see DESIGN.md).
#pragma once

namespace uuv_control::allocation
{
}  // namespace uuv_control::allocation
