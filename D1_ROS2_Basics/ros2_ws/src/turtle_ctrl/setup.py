from setuptools import setup

package_name = 'turtle_ctrl'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='phdd1603419842-maker',
    maintainer_email='phdd1603419842-maker@users.noreply.github.com',
    description='Closed-loop square trajectory control for turtlesim',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'square_mover = turtle_ctrl.square_mover:main',
        ],
    },
)
