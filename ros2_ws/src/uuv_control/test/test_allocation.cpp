// Tests for the BlueROV2 Heavy allocation matrix (DESIGN.md section 2.3) and the
// pseudo-inverse allocator.
#include <gtest/gtest.h>

#include <cstdlib>
#include <stdexcept>
#include <vector>

#include <Eigen/Dense>

#include "uuv_control/allocation.hpp"

namespace alloc = uuv_control::allocation;

namespace
{
// Same values as `allocation_matrix` in config/a_controller.yaml (row-major, rows X Y Z K M N).
const std::vector<double> kHeavyB = {
  -0.70711, -0.70711, 0.70711, 0.70711, 0.0, 0.0, 0.0, 0.0,
  -0.70711, 0.70711, -0.70711, 0.70711, 0.0, 0.0, 0.0, 0.0,
  0.0, 0.0, 0.0, 0.0, -1.0, -1.0, -1.0, -1.0,
  0.0, 0.0, 0.0, 0.0, 0.215, -0.215, 0.215, -0.215,
  0.0, 0.0, 0.0, 0.0, 0.118, 0.118, -0.118, -0.118,
  -0.16405, 0.16405, 0.17112, -0.17112, 0.0, 0.0, 0.0, 0.0};

alloc::ConfigMatrix heavyB() {return alloc::configurationMatrixFromRowMajor(kHeavyB);}

void expectVectorNear(const Eigen::VectorXd & a, const Eigen::VectorXd & b, double tol)
{
  ASSERT_EQ(a.size(), b.size());
  for (Eigen::Index i = 0; i < a.size(); ++i) {
    EXPECT_NEAR(a(i), b(i), tol) << "component " << i;
  }
}
}  // namespace

TEST(Allocation, RowMajorLayoutIsSixByEight)
{
  const alloc::ConfigMatrix B = heavyB();
  EXPECT_EQ(B.rows(), 6);
  EXPECT_EQ(B.cols(), 8);
  EXPECT_DOUBLE_EQ(B(5, 2), 0.17112);  // row N, thruster 3
}

// Hand derivation, thruster 1 (front-right horizontal): [-0.707 -0.707 0 0 0 -0.164]
TEST(Allocation, Column1MatchesHandDerivation)
{
  alloc::Vector6d expected;
  expected << -0.707, -0.707, 0.0, 0.0, 0.0, -0.164;
  expectVectorNear(heavyB().col(0), expected, 1e-3);
}

// Hand derivation, thruster 6 (front-left vertical): [0 0 -1 -0.215 +0.118 0]
TEST(Allocation, Column6MatchesHandDerivation)
{
  alloc::Vector6d expected;
  expected << 0.0, 0.0, -1.0, -0.215, 0.118, 0.0;
  expectVectorNear(heavyB().col(5), expected, 1e-12);
}

TEST(Allocation, HeavyMatrixHasFullRank)
{
  EXPECT_EQ(Eigen::FullPivLU<Eigen::MatrixXd>(heavyB()).rank(), 6);
}

TEST(Allocation, PureHeaveUsesOnlyVerticalThrustersEqually)
{
  const alloc::PseudoInverseAllocator allocator(heavyB());
  alloc::Vector6d tau = alloc::Vector6d::Zero();
  tau(2) = 20.0;  // +Z (up in FLU): verticals push along -z, so each f = -Z/4
  const Eigen::VectorXd f = allocator.allocate(tau);
  for (int i = 0; i < 4; ++i) {
    EXPECT_NEAR(f(i), 0.0, 1e-12);
  }
  for (int i = 4; i < 8; ++i) {
    EXPECT_NEAR(f(i), -5.0, 1e-12);
  }
}

TEST(Allocation, PseudoInverseReproducesAnyWrench)
{
  const alloc::PseudoInverseAllocator allocator(heavyB());
  std::srand(42);
  for (int k = 0; k < 50; ++k) {
    const alloc::Vector6d tau = 30.0 * alloc::Vector6d::Random();
    expectVectorNear(allocator.configurationMatrix() * allocator.allocate(tau), tau, 1e-9);
  }
}

// f = B^+ tau is the minimum-norm solution: orthogonal to null(B).
TEST(Allocation, SolutionIsOrthogonalToNullSpace)
{
  const alloc::PseudoInverseAllocator allocator(heavyB());
  const Eigen::MatrixXd N = Eigen::FullPivLU<Eigen::MatrixXd>(heavyB()).kernel();
  EXPECT_EQ(N.cols(), 2);  // 8 thrusters - 6 DOF
  alloc::Vector6d tau;
  tau << 10, -5, 8, 1, -2, 3;
  expectVectorNear(N.transpose() * allocator.allocate(tau), Eigen::VectorXd::Zero(2), 1e-9);
}

TEST(Allocation, RejectsRankDeficientMatrix)
{
  alloc::ConfigMatrix B = heavyB();
  B.rightCols(4).setZero();  // vertical thrusters lost: no Z, K, M authority
  EXPECT_THROW(alloc::PseudoInverseAllocator{B}, std::invalid_argument);
}

TEST(Allocation, RejectsWrongSize)
{
  EXPECT_THROW(alloc::configurationMatrixFromRowMajor({}), std::invalid_argument);
  EXPECT_THROW(
    alloc::configurationMatrixFromRowMajor(std::vector<double>(47, 0.0)),
    std::invalid_argument);
}
