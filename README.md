# Kaplumbağayla Yıldız Çizme (yildiz_py)

## Derleme
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash

## Çalıştırma
Terminal 1:
ros2 run turtlesim turtlesim_node

Terminal 2:
source ~/ros2_ws/install/setup.bash
ros2 run yildiz_py yildiz_ciz
ros2 run yildiz_py yildiz_ciz

*İstediğimiz uzunlukta çizmesini istersek*
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=4.0
