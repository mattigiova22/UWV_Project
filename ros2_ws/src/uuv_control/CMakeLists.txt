cmake_minimum_required(VERSION 3.16)
project(uuv_control LANGUAGES CXX)

# ---- Language / warnings ---------------------------------------------------
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(UUV_WARNINGS_AS_ERRORS "Treat compiler warnings as errors" ON)
add_compile_options(-Wall -Wextra -Wpedantic)
if(UUV_WARNINGS_AS_ERRORS)
  add_compile_options(-Werror)
endif()

# ---- Dependencies ----------------------------------------------------------
find_package(ament_cmake REQUIRED)
find_package(Eigen3 3.3 REQUIRED NO_MODULE)
find_package(rclcpp REQUIRED)
find_package(rclcpp_lifecycle REQUIRED)

# ---- Pure C++17 core library (no ROS) --------------------------------------
add_library(uuv_control_core
  src/lib/allocation.cpp
  src/lib/controller.cpp
  src/lib/periscope_fsm.cpp
  src/lib/trapezoid_traj.cpp
)
target_include_directories(uuv_control_core PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
)
target_link_libraries(uuv_control_core PUBLIC Eigen3::Eigen)
set_target_properties(uuv_control_core PROPERTIES POSITION_INDEPENDENT_CODE ON)

# ---- Thin ROS 2 nodes ------------------------------------------------------
add_executable(uuv_controller_node src/nodes/uuv_controller_node.cpp)
target_link_libraries(uuv_controller_node
  uuv_control_core
  rclcpp::rclcpp
  rclcpp_lifecycle::rclcpp_lifecycle
)

add_executable(periscope_node src/nodes/periscope_node.cpp)
target_link_libraries(periscope_node
  uuv_control_core
  rclcpp::rclcpp
  rclcpp_lifecycle::rclcpp_lifecycle
)

# ---- Install ---------------------------------------------------------------
install(DIRECTORY include/ DESTINATION include)
install(TARGETS uuv_control_core
  EXPORT export_uuv_control
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)
install(TARGETS uuv_controller_node periscope_node
  RUNTIME DESTINATION lib/${PROJECT_NAME}
)
install(DIRECTORY launch config worlds models
  DESTINATION share/${PROJECT_NAME}
)

# ---- Tests (pure library, no ROS runtime needed) ---------------------------
if(BUILD_TESTING)
  find_package(ament_cmake_gtest REQUIRED)
  ament_add_gtest(test_uuv_control_core
    test/test_allocation.cpp
    test/test_controller.cpp
    test/test_periscope_fsm.cpp
    test/test_trapezoid_traj.cpp
  )
  target_link_libraries(test_uuv_control_core uuv_control_core)
endif()

ament_environment_hooks("${CMAKE_CURRENT_SOURCE_DIR}/hooks/gz_resource_path.dsv.in")

ament_export_include_directories(include)
ament_export_targets(export_uuv_control HAS_LIBRARY_TARGET)
ament_export_dependencies(Eigen3)
ament_package()
