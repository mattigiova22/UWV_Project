// Exercise A.2 / A.3 - Thruster force allocation.
//
//   tau = B f,   tau = [X Y Z K M N]^T (body frame FLU, moments about base_link),
//   f in R^m = thrust of each thruster [N] (positive along the thruster joint axis).
//
// B (6 x 8 for the BlueROV2 Heavy) is derived by hand in DESIGN.md section 2.3 and given
// as a fixed matrix in config/a_controller.yaml; this library only uses it.
#pragma once

#include <vector>

#include <Eigen/Dense>

namespace uuv_control::allocation
{

using Vector6d = Eigen::Matrix<double, 6, 1>;
using ConfigMatrix = Eigen::Matrix<double, 6, Eigen::Dynamic>;

/// Build B from a row-major list of 6*m values (rows X, Y, Z, K, M, N), the layout of the
/// `allocation_matrix` ROS parameter. Throws std::invalid_argument if the size is not 6*m, m >= 1.
ConfigMatrix configurationMatrixFromRowMajor(const std::vector<double> & values);

/// Unconstrained minimum-norm allocation f = B^+ tau_d (Moore-Penrose pseudo-inverse).
/// B^+ is computed once at construction; requires rank(B) = 6 (full 6-DOF authority).
class PseudoInverseAllocator
{
public:
  /// Throws std::invalid_argument if rank(B) < 6.
  explicit PseudoInverseAllocator(ConfigMatrix B);

  /// f = B^+ tau_d (size m). No saturation: bounded allocation (QP) is handled separately.
  Eigen::VectorXd allocate(const Vector6d & tau_desired) const;

  const ConfigMatrix & configurationMatrix() const noexcept {return B_;}
  const Eigen::MatrixXd & pseudoInverse() const noexcept {return B_pinv_;}
  Eigen::Index numThrusters() const noexcept {return B_.cols();}

private:
  ConfigMatrix B_;
  Eigen::MatrixXd B_pinv_;
};

}  // namespace uuv_control::allocation
