
from setuptools import find_packages, setup
from glob import glob

package_name = 'autonomous_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
        (
            'share/' + package_name + '/description/urdf',
            glob('description/urdf/*'),
        ),
        (
            'share/' + package_name + '/description/meshes',
            glob('description/meshes/*'),
        ),
        (
            'share/' + package_name + '/launch',
            glob('launch/*'),
        ),
        (
            'share/' + package_name + '/config',
            glob('config/*'),
        ),
        (
            'share/' + package_name + '/worlds',
            glob('worlds/*'),
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='zohre',
    maintainer_email='zohre@todo.todo',
    description='Autonomous mobile robot simulation using ROS 2',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
