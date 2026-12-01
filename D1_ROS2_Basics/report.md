# D.1 ROS 2 环境配置、通信机制与基础控制

> 状态：✅ 已完成（环境、节点代码、轨迹截图、通信拓扑图、思考题）
> 代码：`ros2_ws/src/turtle_ctrl/`
> 截图：`images/turtlesim.png`、`images/rqt_graph.png`

## 1. 学习目标

ROS 2 主要给机器人系统提供一套分布式通信框架和配套工具。它把整个系统拆成多个节点，每个节点是一个独立运行的小程序，负责一块具体功能，节点之间通过话题或服务交换数据。话题是发布/订阅模式：节点持续向外发布消息，不等待回应，适合高频、连续的数据流，而且可以有多个节点同时发布或订阅同一个话题。服务是请求/响应模式：客户端发出请求后要等服务器处理并返回结果，通常是一对一，频率较低。理解节点、话题、服务，是后面用 ROS 2 组织机器人系统的基础。

## 2. 环境

- Ubuntu 版本：22.04.5 LTS（VMware Workstation 虚拟机）
- ROS 2 发行版：Humble
- 安装方式：中科大镜像源 apt 安装
- 验证：`ros2 pkg list | grep turtlesim` 有输出，`curl -I https://github.com` 返回 HTTP/2 200

## 3. 常用命令记录

```bash
ros2 node list
ros2 topic list
ros2 topic echo /turtle1/pose
ros2 service list
rqt_graph
```

## 4. 控制节点实现

- [x] 创建功能包（`rclpy`）
- [x] 发布 `/turtle1/cmd_vel`（`geometry_msgs/Twist`）
- [x] 订阅 `/turtle1/pose`（`turtlesim/Pose`）
- [x] 实现按几何轨迹巡航，或基于位姿反馈的闭环定点控制
- [x] 记录运行效果

控制逻辑：`square_mover` 节点以 10 Hz 定时器运行，先读取 `/turtle1/pose` 获得当前位置与朝向，再依次前往以起点为基准的 4 个正方形顶点；每个顶点先原地转向目标方向（`phase='turn'`），对准后前进（`phase='drive'`），到达阈值 0.08 后切换到下一个顶点。

## 5. 运行结果

![turtlesim 运行效果](images/turtlesim.png)

![rqt_graph 通信拓扑](images/rqt_graph.png)

## 6. 节点通信结构

| 节点 | 话题 / 服务 | 消息类型 | 方向 |
| --- | --- | --- | --- |
| `/square_mover` | `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | 发布 |
| `/turtlesim` | `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | 订阅 |
| `/turtlesim` | `/turtle1/pose` | `turtlesim/msg/Pose` | 发布 |
| `/square_mover` | `/turtle1/pose` | `turtlesim/msg/Pose` | 订阅 |

> 注：`rqt_graph` 中还显示了 `/turtle1/color_sensor` 与 `/turtle1/rotate_absolute`，它们是 turtlesim 自带的话题/动作，本节点未使用。

## 7. 思考题

1. 相比将所有功能写在单一主程序循环中，机器人系统采用多节点松耦合通信架构有哪些工程优势？
   答：以这次实验为例，turtlesim 是现成的 C++ 仿真节点，负责生成背景和海龟，并持续发布 `/turtle1/pose` 给出位置和朝向；`square_mover` 是我自己用 Python 写的控制节点，只负责根据位姿计算速度并发布 `/turtle1/cmd_vel`。两个节点各自独立运行，改控制逻辑不用动仿真器，换仿真器也不影响控制节点。多节点还便于排查：可以用 `ros2 topic echo` 单独看一条话题的数据，用 `rqt_graph` 看清节点和话题的连接，出问题能定位到具体节点。某个节点崩了，其他节点还在运行，不会像单进程程序那样整个系统一起挂掉。以后做真实机器人，也可以把视觉、规划、控制分到不同机器上协作。

2. 话题通信与服务通信在工作机制上有何差异？分别适用于机器人开发中的哪类场景？
   答：话题是异步的发布/订阅：发布者按自己的节奏持续发消息，不关心有没有人接收，也不等待回应，一个话题可以有多个发布者和多个订阅者，适合高频、连续的数据流，比如激光雷达点云、相机图像、关节状态，以及这次的速度指令和位姿反馈。服务是同步的请求/响应：客户端发出请求后要等服务器返回结果，一般是一对一，频率较低，但要求有明确结果，适合“做一件事并返回结果”的场景，比如拍照并返回图像、切换地图、查询参数、触发一次标定。简单说：持续传数据用话题，一次调用要结果用服务。

## 8. 心得与问题

第一版是开环控制，靠“前进 2 秒、转 1 秒”估算轨迹，画出来是一个歪掉的四边形——定时器受系统调度影响，每次的误差会累积。后来改成订阅 `/turtle1/pose` 的闭环控制，先转向、再前进，到点再切换下一个顶点，正方形才闭合。过程中还发现提高控制频率能让轨迹更平滑；把 turtlesim、控制节点、`rqt_graph` 分在不同终端里运行，节点关系更清楚，也方便单独排查。
