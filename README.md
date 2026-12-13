# 智泽实验室软件组新生培训仓库

> 仓库地址：https://github.com/phdd1603419842-maker/zzeljh
> 最后更新：2026-11-29

## 一、个人简介

| 项目 | 内容 |
| --- | --- |
| 姓名 | 梁景皓 |
| 年级 / 专业 | 大二/自动化 |
| GitHub | [@phdd1603419842-maker](https://github.com/phdd1603419842-maker) |
| 研究方向意向 | 传统运控以及ROS系统相关的开发，想基于实验室麦轮车/机械臂作底层运动控制算法 |

## 二、仓库说明

本仓库用于完成智泽实验室软件组新生培训的 6 项必做任务。每项任务包含源码、运行截图和学习文档 `report.md`；选做任务统一放在 `Optional/`（暂未开始）。

- 操作系统：Windows 11
- 代码语言：Python
- 学习方式：结合《软件组新生培训任务书》与 AI 导学手册，分节推进

## 三、任务完成清单

| 编号 | 任务 | 状态 | 备注 |
| --- | --- | --- | --- |
| A.1 | 网络环境、AI 开发工具、Linux 与 Git 配置 | ✅ 已完成 | Ubuntu 22.04 虚拟机 + uv 虚拟环境；OpenCode 接入 DeepSeek；文件统计脚本与报告 |
| B.1 | OpenCV 基础图像处理与人脸模糊 | ✅ 已完成 | 读图/裁剪/亮度对比度/高斯模糊；Haar 人脸检测 + 局部马赛克；报告与对比图 |
| B.2 | 基于 YOLO 的目标检测全流程实战 | ✅ 已完成 | COCO128（103/25）；YOLOv8n 训练 30 epochs；mAP50 0.587；权重、曲线、推理图、报告 |
| C.1 | 手写数字识别：MLP 与 CNN 对比实验 | ✅ 已完成 | MLP 97.70%，CNN 98.93%；训练曲线、维度流转图、报告齐全 |
| D.1 | ROS 2 环境配置、通信机制与基础控制 | ✅ 已完成 | Ubuntu 22.04 + Humble 虚拟机；闭环正方形控制节点；rqt_graph 与轨迹截图齐全 |
| E.1 | 强化学习基础概念与系统框架认知 | ✅ 已完成 | 机器狗智能体—环境交互框图；核心概念表；3 道思考题与方向意向 |

图例：✅ 已完成　🟡 进行中　⬜ 未开始

## 四、目录结构

```text
zzeljh/
├── README.md
├── .gitignore
├── A1_Base_and_AI_Tool/   # 必做：基础环境与 AI 工具配置
│   ├── src/               # file_stats.py
│   ├── images/            # 运行截图
│   └── report.md
├── B1_OpenCV_Basics/      # 必做：OpenCV 基础图像处理与人脸模糊
│   ├── src/
│   ├── images/
│   └── report.md
├── B2_YOLO_Detection/     # 必做：YOLO 目标检测全流程
│   ├── src/               # 训练、推理脚本与 data.yaml
│   ├── weights/           # best.pt（大文件视情况提交）
│   ├── images/
│   └── report.md
├── C1_MNIST_Comparison/   # 必做：手写数字识别 MLP 与 CNN 对比
│   ├── src/
│   ├── images/
│   └── report.md
├── D1_ROS2_Basics/        # 必做：ROS 2 通信与控制
│   ├── ros2_ws/           # ROS 2 功能包源码
│   ├── images/
│   └── report.md
├── E1_RL_Overview/        # 必做：强化学习与具身智能导览
│   ├── images/
│   └── report.md
└── Optional/              # 选做任务
```

## 五、运行环境

| 项目 | 版本 / 说明 |
| --- | --- |
| 操作系统 | Windows 11 |
| Python | 3.10.10 |
| 虚拟环境 | `python -m venv .venv` |
| Linux | WSL2 + Ubuntu 24.04（部分完成） |
| 深度学习 | PyTorch（CPU 版，计划中） |
| 机器人 | ROS 2 Humble（计划中） |

## 六、学习计划

| 时间 | 目标 |
| --- | --- |
| 第 1 周 | A.1：WSL2 + Ubuntu + 终端代理 + conda/uv + Git 推送 |
| 第 2 周 | B.1：OpenCV 图像处理与人脸模糊；启动 C.1 |
| 第 3 周 | C.1：MLP / CNN 对比实验，补齐训练曲线 |
| 第 4 周 | B.2：数据标注 + YOLO 训练 + 推理 |
| 第 5 周 | D.1：ROS 2 + turtlesim 控制节点 |
| 第 6 周 | E.1：强化学习概念 + 交互框图；全仓库自查 |

## 七、提交规范

- `feat(模块): 新增功能或代码`
- `docs(模块): 文档、报告`
- `fix(模块): 修复问题`
- `chore: 仓库维护`

每个任务建议至少 3 次提交：① 代码；② 运行结果截图；③ 报告文档。
