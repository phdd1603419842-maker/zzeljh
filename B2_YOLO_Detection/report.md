# B.2 基于 YOLO 的目标检测全流程实战

> 状态：⬜ 未开始
> 代码：`src/`（待补）
> 权重：`weights/best.pt`（训练后放入）
> 截图：`images/`（待补）

## 1. 学习目标

用自己的话写：分类与检测的区别？YOLO 的输入输出是什么？

## 2. 数据集与标注

| 项目 | 内容 |
| --- | --- |
| 数据来源 | Roboflow / Kaggle / 自采 |
| 类别数 | |
| 图片数量 | （100–300 张） |
| 标注平台 | Roboflow / MakeSense.ai |
| 训练集 / 验证集 | 约 8 : 2 |

## 3. 工程流程

- [ ] 下载并筛选图片
- [ ] 在线标注、导出 YOLO 格式
- [ ] 划分 train / val，检查 `images/` 与 `labels/` 一一对应
- [ ] 编写 `data.yaml`
- [ ] 使用 YOLOv8 / YOLO11 微调训练
- [ ] 分析 loss、Precision、Recall、mAP 曲线
- [ ] 用 `best.pt` 对测试图片/视频推理
- [ ] 记录漏检与误检样例

## 4. 关键配置

```yaml
# data.yaml
path: ./dataset
train: images/train
val: images/val

names:
  0: class_name
```

训练命令：

```bash
yolo detect train model=yolov8n.pt data=data.yaml epochs=50 imgsz=640
```

## 5. 运行结果

![训练曲线](images/results.png)

![推理结果](images/predict.png)

## 6. 思考题

1. YOLO 格式 `.txt` 标注中，每一行的 5 个数值分别代表什么？坐标与宽高为什么要做归一化？
   答：

2. 训练生成的 Loss 曲线、Precision、Recall、mAP 分别反映模型什么特性？结合推理结果，模型在什么情况下容易漏检或误检？
   答：

## 7. 心得与问题

（自己写：标注时最容易出错的地方、训练参数对结果的影响。）
