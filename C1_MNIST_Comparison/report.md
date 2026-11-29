# C.1 手写数字识别：MLP 与 CNN 对比实验

> 状态：⬜ 未开始
> 代码：`src/`（待补）
> 截图：`images/`（待补）

## 1. 学习目标

用自己的话写：MLP 与 CNN 的结构差异？为什么 CNN 更适合图像？

## 2. 运行环境

- Python：
- PyTorch 版本：
- 设备：CPU / CUDA
- 数据集：`torchvision.datasets.MNIST`（自动下载）

## 3. 模型结构

### MLP

```text
28×28 → Flatten(784) → Linear(512) → ReLU → Linear(10)
```

### CNN

```text
28×28×1 → Conv(1→32,3×3) → ReLU → MaxPool(2×2)
        → Conv(32→64,3×3) → ReLU → MaxPool(2×2)
        → Flatten → Linear(64×7×7→10)
```

## 4. 训练与评估

- [ ] 数据加载与归一化
- [ ] 定义 MLP、CNN
- [ ] 训练循环：前向传播 → 损失 → 反向传播 → 参数更新
- [ ] 记录每个 epoch 的 train loss 与 test accuracy
- [ ] 绘制 Loss / Accuracy 对比曲线
- [ ] 验收指标：MLP > 95%，CNN > 98%

## 5. 运行结果

![训练曲线](images/curves.png)

| 模型 | 测试集准确率 |
| --- | --- |
| MLP | |
| CNN | |

## 6. 维度流转图

（画单张 28×28 图像经过 MLP 与 CNN 时每一层的张量形状，需与实际代码一致。）

## 7. 思考题

1. PyTorch 训练循环中，前向传播、损失计算、反向传播 `backward`、参数更新 `step` 四个步骤各自起什么作用？
   答：

2. 在图像识别任务中，为什么保留二维空间结构的 CNN 通常优于将像素展平为一维向量的 MLP？
   答：

## 8. 心得与问题

（自己写：过拟合现象、batch size / 学习率的影响、维度写错时的报错。）
