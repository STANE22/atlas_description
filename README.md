# ATLAS Simulation (atlas_description)

A simulated ATLAS robot in Gazebo. It has the same connections as the real robot,
so SLAM, Nav2 and firmware testing can all be done without hardware.

## What you need
Ubuntu 24.04 with ROS 2 Jazzy, then:

    sudo apt install -y ros-jazzy-ros-gz ros-jazzy-xacro ros-jazzy-robot-state-publisher python3-colcon-common-extensions git

## Set up (only once)

    mkdir -p ~/atlas_ws/src && cd ~/atlas_ws/src
    git clone https://github.com/STANE22/atlas_description.git
    cd ~/atlas_ws
    colcon build --packages-select atlas_description
    echo "source ~/atlas_ws/install/setup.bash" >> ~/.bashrc

Close the terminal and open a new one.

## Run
Terminal 1 (leave it running):

    ros2 launch atlas_description sim.launch.py

Terminal 2 (drive it: i forward, comma back, j left, l right, q quit):

    python3 ~/atlas_ws/src/atlas_description/atlas_teleop.py

To stop: press q, then Ctrl+C in terminal 1.

## What the robot gives you
| Topic | Type | Direction |
|---|---|---|
| /cmd_vel | geometry_msgs/Twist | you send speed commands in |
| /odom | nav_msgs/Odometry | robot sends position out |
| /scan | sensor_msgs/LaserScan | robot sends lidar data out |
| /tf, /joint_states, /clock | | robot sends out |

Frames: odom -> base_link -> lidar_link (plus wheels and casters).
Lidar: 360 points, 10 Hz, range 0.15 to 12 m (like the RPLIDAR A1M8).

## Who uses what
- SLAM: uses /scan and /odom, builds a map.
- Nav2: uses /scan, /odom and the map, sends /cmd_vel.
- Firmware testing: the real ESP32 must do the same job: take /cmd_vel, give back /odom.

## Robot size (placeholders until the chassis kit arrives)
Body 0.26 x 0.18 x 0.05 m, wheel radius 0.0325 m, wheel gap 0.22 m,
lidar 0.10 m above the wheel axle. Edit urdf/atlas.urdf.xacro to change.
