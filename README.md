# Kaplumbağayla Yıldız Çizme (yildiz_py)
`turtlesim` üzerinde kaplumbağayı `(3.0, 3.0)` konumuna ve `0°` yönüne götürüp `kenar` parametresine göre 5 köşeli yıldız çizen ROS 2 Python düğümüdür. 
Çizime başlamadan önce `/clear` servisi çağrılır.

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
