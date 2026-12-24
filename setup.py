# SPDX-FileCopyrightText: 2026 合志壮良
# SPDX-License-Identifier: MIT
from setuptools import setup

name = 'bag_time_left'
setup(
    name=name,
    version='0.1.0',
    packages=[name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + name]),
        ('share/' + name, ['package.xml', 'LICENSE', 'README.md']),
    ],
    install_requires=['setuptools'],
    zip_safe=False,
    maintainer='合志壮良',
    maintainer_email='s25c1046ea-star@users.noreply.github.com',
    description='Estimate remaining rosbag recording time from disk space.',
    license='MIT',
    entry_points={'console_scripts': [
        'estimate = bag_time_left.node:main',
    ]},
)
