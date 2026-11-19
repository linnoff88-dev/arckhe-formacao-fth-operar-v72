#!/bin/bash
# Carrega o ROS 2 Humble e as mensagens da Unitree e roda o comando pedido.
source /opt/ros/humble/setup.bash
source /unitree/unitree_ros2/cyclonedds_ws/install/setup.bash
exec "$@"
