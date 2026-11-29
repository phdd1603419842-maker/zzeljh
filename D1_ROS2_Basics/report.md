# D.1 ROS 2 环境配置、通信机制与基础控制

> 状态：⬜ 未开始
> 代码：`ros2_ws/`（待补）
> 截图：`images/`（待补）

## 1. 学习目标

用自己的话写：ROS 2 解决什么问题？节点、话题、服务分别是什么？

## 2. 环境

- Ubuntu 版本：22.04 / 24.04
- ROS 2 发行版：Humble / Jazzy
- 安装方式：官方 apt 源 / 鱼香 ROS 一键安装
- 验证：`ros2 run demo_nodes_cpp talker`

## 3. 常用命令记录

```bash
ros2 node list
ros2 topic list
ros2 topic echo /turtle1/pose
ros2 service list
rqt_graph
```

## 4. 控制节点实现

- [ ] 创建功能包（`rclpy`）
- [ ] 发布 `/turtle1/cmd_vel`（`geometry_msgs/Twist`）
- [ ] 订阅 `/turtle1/pose`（`turtlesim/Pose`）
- [ ] 实现按几何轨迹巡航，或基于位姿反馈的闭环定点控制
- [ ] 记录运行效果

## 5. 运行结果

![turtlesim 运行效果](images/turtlesim.png)

![rqt_graph 通信拓扑](images/rqt_graph.png)

## 6. 节点通信结构

| 节点 | 话题 / 服务 | 消息类型 | 方向 |
| --- | --- | --- | --- |
| | | | |

## 7. 思考题

1. 相比将所有功能写在单一主程序循环中，机器人系统采用多节点松耦合通信架构有哪些工程优势？
   答：

2. 话题通信与服务通信在工作机制上有何差异？分别适用于机器人开发中的哪类场景？
   答：

## 8. 心得与问题

（自己写：环境安装踩坑、QoS、回调函数触发时机、开环与闭环控制的差异。）
