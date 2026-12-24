#!/usr/bin/env python3
import sys, termios, tty, select, time
import rclpy
from geometry_msgs.msg import Twist

LIN, ANG, PULSE = 0.2, 0.6, 0.25   # m/s, rad/s, seconds per key press
KEYS = {'i': (LIN, 0.0), ',': (-LIN, 0.0), 'j': (0.0, ANG), 'l': (0.0, -ANG)}

def get_key(timeout):
    r, _, _ = select.select([sys.stdin], [], [], timeout)
    return sys.stdin.read(1) if r else ''

def main():
    rclpy.init()
    node = rclpy.create_node('atlas_teleop')
    pub = node.create_publisher(Twist, 'cmd_vel', 10)
    settings = termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin.fileno())
    print('i = forward, , = back, j = left, l = right, q = quit')
    try:
        while rclpy.ok():
            key = get_key(0.05)
            if key in KEYS:
                msg = Twist()
                msg.linear.x, msg.angular.z = KEYS[key]
                end = time.time() + PULSE
                while time.time() < end:
                    pub.publish(msg)
                    time.sleep(0.05)
                termios.tcflush(sys.stdin, termios.TCIFLUSH)  # drop queued key repeats
            elif key == 'q':
                break
            pub.publish(Twist())  # keep the robot stopped when idle
    finally:
        pub.publish(Twist())
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()

main()
