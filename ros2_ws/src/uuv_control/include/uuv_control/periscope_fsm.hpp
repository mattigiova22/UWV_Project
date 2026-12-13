// Exercise C.1 - Deterministic periscope mast FSM with safety interlocks.
//
// Planned states: RETRACTED, EXTENDING, DEPLOYED, RETRACTING, FAULT_HOLD.
// Interlocks: no extension if V > V_max or z outside [z_peri_min, z_peri_max];
// automatic retraction / fault behaviour if limits are violated while deployed.
// (step 2, see DESIGN.md section C.1)
#pragma once

namespace uuv_control::periscope
{
}  // namespace uuv_control::periscope
