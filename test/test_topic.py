# SPDX-FileCopyrightText: 2026 合志壮良
# SPDX-License-Identifier: MIT
import os
import signal
import subprocess
import time

import rclpy
from std_msgs.msg import Int64


def test_ros_run_and_receive(tmp_path):
    rclpy.init()
    listener = rclpy.create_node('recording_time_test')
    received = []
    topic = '/estimate_test_' + str(os.getpid())
    listener.create_subscription(Int64, topic, lambda msg: received.append(msg.data), 10)
    proc = subprocess.Popen([
        'ros2', 'run', 'bag_time_left', 'estimate', '--ros-args',
        '-p', f'path:={tmp_path}', '-p', 'reserve_gib:=1000000000',
        '-r', 'bag_time_left/seconds:=' + topic,
    ], start_new_session=True)
    try:
        deadline = time.monotonic() + 20
        while len(received) < 2 and time.monotonic() < deadline:
            assert proc.poll() is None, 'Publisher exited prematurely'
            rclpy.spin_once(listener, timeout_sec=0.25)
        assert received[:2] == [0, 0], received
    finally:
        if proc.poll() is None:
            os.killpg(proc.pid, signal.SIGINT)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
        listener.destroy_node()
        rclpy.try_shutdown()
