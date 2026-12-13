# B.2 基于 YOLO 的目标检测全流程实战

> 状态：✅ 已完成
> 代码：`src/train.py`、`src/predict.py`、`src/visualize_labels.py`
> 权重：`weights/best.pt`
> 截图：`images/`（标注检查、训练曲线、推理结果）

## 1. 学习目标

图像分类只回答“这张图是什么”，输出一个类别；目标检测要回答“图里有什么、在哪里”，输出每个目标的类别和边界框。YOLO 的输入是一张图片（缩放到 416×416），输出是一组检测框，每个框包含中心点、宽高、置信度和类别。本节要跑通“数据准备 → 标注格式 → data.yaml → 训练 → 指标判读 → 推理”的完整闭环。

## 2. 数据集与标注

| 项目 | 内容 |
| --- | --- |
| 数据来源 | Ultralytics 公开数据集 COCO128 |
| 类别数 | 80（COCO 类别） |
| 图片数量 | 128 张 |
| 标注格式 | YOLO `.txt`（数据集自带，已逐张核对格式） |
| 训练集 / 验证集 | 103 / 25（约 8 : 2） |

标注文件与图片一一对应，例如 `images/train/000000000009.jpg` 对应 `labels/train/000000000009.txt`。用 `src/visualize_labels.py` 把 `.txt` 画回图片，检查框的位置是否正确（见 `images/annotations.png`）。

### 2.1 补充标注练习

除使用数据集自带标注外，另用 **MakeSense.ai** 对 5 张图（3 张长颈鹿、2 张狗）做了补充标注：

1. 上传 5 张图，创建 `giraffe`、`dog` 两个标签
2. 逐张画框，导出 YOLO 格式
3. 与官方标注对比

![MakeSense 标注界面](images/manual_annotation.png)

对比结果（以 `000000000025.jpg` 为例）：

| 框 | 补充标注 | 官方标注 |
| --- | --- | --- |
| 大长颈鹿 | `0 0.747 0.525 0.415 0.792` | `23 0.770 0.490 0.336 0.698` |
| 小长颈鹿 | `0 0.189 0.867 0.294 0.238` | `23 0.186 0.902 0.206 0.130` |

- 类别 id 不同：MakeSense 按标签创建顺序编号（giraffe=0、dog=1），COCO 里 giraffe=23、dog=16，对比时按类别名对应
- 中心点很接近，误差小于 0.03
- 手画的框偏大，尤其小目标，说明框还可以更贴边

导出的 5 个 `.txt` 保存在 `manual_annotation/exported/`。

## 3. 工程流程

- [x] 下载并筛选图片
- [x] 核对 YOLO 格式标注
- [x] 划分 train / val，检查 `images/` 与 `labels/` 一一对应
- [x] 编写 `data.yaml`
- [x] 使用 YOLOv8n 预训练权重微调
- [x] 分析 loss、Precision、Recall、mAP 曲线
- [x] 用 `best.pt` 对验证集推理
- [x] 记录漏检与误检样例

![工程流程图](images/pipeline.png)

## 4. 关键配置

```yaml
# data.yaml
path: D:/dsh_work/zzeljh/B2_YOLO_Detection/datasets/coco128
train: images/train
val: images/val
names:
  0: person
  1: bicycle
  # ... 共 80 类
```

训练命令：

```bash
yolo detect train data=data.yaml model=yolov8n.pt ^
  epochs=30 imgsz=416 batch=8 workers=0 ^
  project=runs name=coco128_30e
```

训练在 CPU 上完成，30 个 epoch 约 7.5 分钟。

## 5. 运行结果

![训练曲线](images/training_curves.png)

![验证集推理结果](images/predictions.png)

![标注检查](images/annotations.png)

最终在 25 张验证图、189 个目标上的指标：

| 指标 | 数值 |
| --- | --- |
| Precision | 0.762 |
| Recall | 0.497 |
| mAP50 | 0.587 |
| mAP50-95 | 0.460 |

**过拟合现象**：训练 loss（box/cls/dfl）持续下降，但验证 loss 从大约第 10 个 epoch 开始回升，mAP 也在早期达到峰值后回落。原因是训练集只有 103 张图、却要分 80 类，数据量严重不足。`best.pt` 是按验证集 fitness 选出的最佳权重，所以最终指标比最后一个 epoch 好。

**漏检/误检样例**：

- 漏检：`knife`、`spoon`、`truck` 这类样本极少（1–2 个实例）的类别，Recall 接近 0
- 误检：`person` 在遮挡或小目标时容易漏；背景纹理复杂时会把相似类别认错
- 置信度阈值提高后，误检减少但漏检增加

### 5.1 置信度阈值对比

同一张验证图，分别用 `conf=0.25` 和 `conf=0.5` 推理：

![conf 阈值对比](images/conf_compare.png)

- `conf=0.25`：多检出 `knife 0.36`、`pizza 0.46`、`glass 0.39` 等低置信度目标
- `conf=0.5`：这些框被过滤，只剩 `person`、`dining table`、`chair` 等把握较大的目标

阈值越低，召回越高但误检越多；阈值越高，误检越少但小目标、遮挡目标容易被漏掉。实际使用时要根据场景取舍：宁可漏检还是宁可误检。

## 6. 思考题

1. YOLO 格式 `.txt` 标注中，每一行的 5 个数值分别代表什么？坐标与宽高为什么要做归一化？
   答：一行对应一个目标，5 个数依次是**类别 id、边界框中心点 x、中心点 y、框宽 w、框高 h**。后四个数都除以图片的宽高，归一化到 0–1。这样做的好处是：标注与图片分辨率无关，同一份标签可以用在不同输入尺寸（320/416/640）上；训练时也便于统一缩放和做数据增强。

2. 训练生成的 Loss 曲线、Precision、Recall、mAP 分别反映模型什么特性？结合推理结果，模型在什么情况下容易漏检或误检？
   答：box/cls/dfl loss 反映模型拟合训练数据的程度，持续下降说明在记住训练集；如果验证 loss 回升，就是过拟合。Precision 表示“预测出来的框里有多少是真的”，Recall 表示“真实目标里有多少被找出来”，两者此消彼长。mAP50 是 IoU≥0.5 时各类 AP 的平均，mAP50-95 把 IoU 从 0.5 到 0.95 都算一遍，更严格。漏检常见于小目标、遮挡、样本少的类别；误检常见于背景与目标相似、置信度阈值过低、类别之间外观接近。

## 7. 心得与问题

- 一开始把 `val` 也指向训练集，mAP 虚高到 0.58 以上；改成 103/25 划分后指标才真实。**验证集必须和训练集分开**。
- CPU 训练没有想象中慢：416 分辨率、batch 8，一个 epoch 约 15 秒，30 个 epoch 几分钟就能跑完，适合小数据集练手。
- 小数据集 + 80 类，过拟合很明显。以后做真实任务要控制类别数、每类至少几十张图，或者用更强的数据增强。
- 推理时 `conf` 阈值很关键：0.25 能找到更多目标，但误检也多；调到 0.5 后框明显变少。
