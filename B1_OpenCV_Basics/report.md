# B.1 OpenCV 基础图像处理与人脸模糊

> 状态：✅ 已完成
> 代码：`src/b1_opencv.py`
> 截图：`images/compare.png`

## 1. 学习目标

图像在计算机里本质上是一个按行存储的 NumPy 三维数组，`shape` 是 `(高, 宽, 通道数)`，OpenCV 默认通道顺序是 BGR，像素值范围 0–255。本节要掌握的操作包括：读取图像、用数组切片裁剪 ROI、调整亮度与对比度、高斯模糊、用 Haar 级联检测人脸，以及只对检测到的人脸区域做局部模糊。

## 2. 运行环境

- Python：3.10.10（Windows 11 + `.venv` 虚拟环境）
- OpenCV 版本：4.10.0
- 测试图片：`images/lena.jpg`（512 × 512）

## 3. 实现步骤

- [x] 读取图像并查看 `shape`、`dtype`
- [x] 裁剪感兴趣区域（ROI）
- [x] 调整亮度与对比度
- [x] 高斯模糊（全局）
- [x] Haar 级联人脸检测
- [x] 对检测到的人脸区域做局部模糊
- [x] 保存处理前后对比图

## 4. 核心代码说明

```python
img = cv2.imread(str(image_path))                  # 读成 (H, W, 3) 的 uint8 数组，通道顺序 BGR
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)       # 转灰度，Haar 检测只需要灰度图
faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(60, 60))  # 返回 [(x, y, w, h), ...]
x, y, w, h = faces[0]
roi = img[y:y+h, x:x+w]                            # 先行后列切片，取人脸区域
img[y:y+h, x:x+w] = cv2.GaussianBlur(roi, (31, 31), 0)  # 处理 ROI 后写回原数组
```

- **输入**：一张彩色图片的路径
- **处理**：读图 → 转灰度 → 检测人脸 → 将检测框向外扩展 25% → 切片取 ROI → 马赛克或高斯模糊 → 写回原图对应区域
- **输出**：六宫格对比图 `compare.png`（原图+框、人脸 ROI、亮度对比度、全局模糊、人脸马赛克、人脸高斯模糊）

## 5. 运行结果

![处理前后对比](images/compare.png)

运行输出：

```text
shape : (512, 512, 3)
dtype : uint8
faces : 1
  face 1: x=219, y=203, w=169, h=169
```

## 6. 思考题

1. OpenCV 读取的彩色图像在内存中本质上是什么数据结构？`shape` 属性的三个维度分别代表什么？
   答：本质上是 NumPy 的 `ndarray`，数据类型 `uint8`。`shape` 返回三个维度，依次是**高度（行数）**、**宽度（列数）**、**通道数**，即 `(H, W, 3)`；OpenCV 默认通道顺序是 **BGR**，不是 RGB，每个像素每个通道取值范围 0–255。

2. 图像裁剪与局部区域模糊，在底层数组层面分别对应什么操作？
   答：裁剪就是**数组切片**，`img[y:y+h, x:x+w]` 取出一块子数组（先行后列）。局部模糊是在同样的切片上取到 ROI，用 `cv2.GaussianBlur` 处理后，再**赋值回原数组的对应位置**，所以只有这一块被改变，其余像素不变。

## 7. 心得与问题

- 第一版检测框只框住了半张脸：Haar 对侧脸、戴帽子的图像容易把框检小，后来把检测框向四周扩展 25% 才覆盖完整人脸。
- 一开始装的是 OpenCV 5.1，发现 `cv2.data.haarcascades` 里没有 `haarcascade_frontalface_default.xml`，换回 4.10.0 才正常。
- `img[y:y+h, x:x+w]` 的顺序是**先行后列**：`y` 是行（高度方向），`x` 是列（宽度方向），写反了会裁到错误区域。
