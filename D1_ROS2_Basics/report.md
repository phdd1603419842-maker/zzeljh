# D.1 ROS 2 环境配置、通信机制与基础控制

> 状态：🟡 进行中（环境、节点代码、正方形轨迹已完成；待补 rqt_graph 截图与思考题）
> 代码：`ros2_ws/src/turtle_ctrl/`
> 截图：`images/turtlesim.png`、`images/rqt_graph.png`

## 1. 学习目标

用自己的话写：ROS 2 解决什么问题？节点、话题、服务分别是什么？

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
   答：

2. 话题通信与服务通信在工作机制上有何差异？分别适用于机器人开发中的哪类场景？
   答：

## 8. 心得与问题

（自己写：环境安装踩坑、QoS、回调函数触发时机、开环与闭环控制的差异。）
