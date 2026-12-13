#include <gtest/gtest.h>

#include <Eigen/Dense>

#include "uuv_control/allocation.hpp"

// Smoke test: proves the gtest + Eigen toolchain is wired. Real tests in step 2.
TEST(Allocation, ToolchainSmoke)
{
  const Eigen::Matrix<double, 6, 8> B = Eigen::Matrix<double, 6, 8>::Identity();
  const Eigen::MatrixXd B_pinv = B.completeOrthogonalDecomposition().pseudoInverse();
  EXPECT_TRUE((B * B_pinv).isApprox(Eigen::Matrix<double, 6, 6>::Identity()));
}
