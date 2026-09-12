# Instrucciones de ejecucion
## Docker
```bash
docker build -t <image_name> .
```
(tienes que estar en la misma ubicacion donde esta el dockerfile)
```bash
docker run -it --name <container_name> -v $PWD:/home/ros/ros2_ws -v /tmp/.X11-unix:/tmp/.X11-unix -e DISPLAY=$DISPLAY --network host <image_name>
```
**cuando te sales del contenedor, para volver a ejecutarlo haz estos pasos**
```bash
docker start <container_name>
```
```bash
docker exec -it <container_name> bash
```
## ROS2
```bash
colcon build --symlink-install
source install/setup.bash
ros2 launch seafox_pkg project.launch.py
```

### Comandos esenciales de ros2
```bash
ros2 topic list
ros2 topic echo <nombre_del_topico>
ros2 node list
ros topic info <nombre_del_topico> --verbose
```