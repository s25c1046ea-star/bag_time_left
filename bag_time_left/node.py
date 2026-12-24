# SPDX-FileCopyrightText: 2026 合志壮良
# SPDX-License-Identifier: MIT
import os

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int64

from .estimate import measure, seconds_left


class BagTimeLeft(Node):
    def __init__(self):
        super().__init__('bag_time_left')
        path = self.declare_parameter('path', '.').value
        self.path = os.path.abspath(os.path.expanduser(path))
        self.rate = self.declare_parameter('rate_mib_s', 10).value
        self.reserve = self.declare_parameter('reserve_gib', 1).value
        seconds_left(0, self.rate, self.reserve)
        self.pub = self.create_publisher(Int64, 'bag_time_left/seconds', 10)
        self.timer = self.create_timer(1.0, self.publish_time)
        self.get_logger().info(
            f'{self.path}: {self.rate} MiB/s, reserve {self.reserve} GiB')

    def publish_time(self):
        try:
            seconds = measure(self.path, self.rate, self.reserve)
        except OSError as error:
            self.get_logger().error(str(error), throttle_duration_sec=10.0)
            seconds = -1
        self.pub.publish(Int64(data=seconds))


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = BagTimeLeft()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()
