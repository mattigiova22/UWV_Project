#include "uuv_control/allocation.hpp"

#include <stdexcept>
#include <string>
#include <utility>

namespace uuv_control::allocation
{

namespace
{
constexpr int kDof = 6;
}  // namespace

ConfigMatrix configurationMatrixFromRowMajor(const std::vector<double> & values)
{
  if (values.empty() || values.size() % kDof != 0) {
    throw std::invalid_argument(
            "allocation matrix must have 6*m values (got " + std::to_string(values.size()) + ")");
  }
  const auto m = static_cast<Eigen::Index>(values.size() / kDof);
  ConfigMatrix B(kDof, m);
  for (Eigen::Index r = 0; r < kDof; ++r) {
    for (Eigen::Index c = 0; c < m; ++c) {
      B(r, c) = values[static_cast<std::size_t>(r * m + c)];
    }
  }
  return B;
}

PseudoInverseAllocator::PseudoInverseAllocator(ConfigMatrix B)
: B_(std::move(B))
{
  const Eigen::CompleteOrthogonalDecomposition<Eigen::MatrixXd> cod(B_);
  if (cod.rank() < kDof) {
    throw std::invalid_argument(
            "configuration matrix has rank " + std::to_string(cod.rank()) +
            " < 6: the vehicle is not fully actuated");
  }
  B_pinv_ = cod.pseudoInverse();
}

Eigen::VectorXd PseudoInverseAllocator::allocate(const Vector6d & tau_desired) const
{
  return B_pinv_ * tau_desired;
}

}  // namespace uuv_control::allocation
