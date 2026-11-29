#!/usr/bin/env python3
"""B.1 OpenCV 基础图像处理与人脸模糊。

完成：
1. 读取图像，查看 shape / dtype
2. 裁剪感兴趣区域（ROI）
3. 调整亮度与对比度
4. 全局高斯模糊
5. Haar 级联检测人脸
6. 对检测到的人脸区域做局部马赛克 / 高斯模糊

输出一张 3x2 的对比图，便于写报告。

用法：
    python b1_opencv.py --image images/lena.jpg --output images/compare.png
"""

from __future__ import annotations

import argparse
from pathlib import Path

import cv2
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent


def adjust_brightness_contrast(img: np.ndarray, alpha: float = 1.2, beta: int = 30) -> np.ndarray:
    """y = alpha * x + beta；alpha 控制对比度，beta 控制亮度。"""
    return cv2.convertScaleAbs(img, alpha=alpha, beta=beta)


def mosaic_region(img: np.ndarray, x: int, y: int, w: int, h: int, blocks: int = 12) -> None:
    """把人脸区域缩小再放大，形成马赛克；原地修改。"""
    roi = img[y : y + h, x : x + w]
    if roi.size == 0:
        return
    small = cv2.resize(roi, (blocks, blocks), interpolation=cv2.INTER_LINEAR)
    img[y : y + h, x : x + w] = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)


def blur_region(img: np.ndarray, x: int, y: int, w: int, h: int, ksize: int = 31) -> None:
    """对人脸区域做高斯模糊；原地修改。"""
    roi = img[y : y + h, x : x + w]
    if roi.size == 0:
        return
    k = ksize if ksize % 2 == 1 else ksize + 1
    img[y : y + h, x : x + w] = cv2.GaussianBlur(roi, (k, k), 0)


def expand_box(
    x: int, y: int, w: int, h: int, shape: tuple[int, int], ratio: float = 0.25
) -> tuple[int, int, int, int]:
    """把检测框向四周扩展，避免只框住半张脸。"""
    img_h, img_w = shape
    pad_x, pad_y = int(w * ratio), int(h * ratio)
    x0 = max(x - pad_x, 0)
    y0 = max(y - pad_y, 0)
    x1 = min(x + w + pad_x, img_w)
    y1 = min(y + h + pad_y, img_h)
    return x0, y0, x1 - x0, y1 - y0


def add_label(img: np.ndarray, text: str) -> np.ndarray:
    """在图片顶部加一条黑底白字标签。"""
    out = img.copy()
    cv2.rectangle(out, (0, 0), (out.shape[1], 34), (0, 0, 0), -1)
    cv2.putText(
        out, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA
    )
    return out


def fit(img: np.ndarray, size: int = 320) -> np.ndarray:
    """等比例缩放到固定画布，不足补黑边。"""
    h, w = img.shape[:2]
    scale = min(size / w, size / h)
    resized = cv2.resize(img, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    canvas = np.zeros((size, size, 3), dtype=np.uint8)
    y0 = (size - resized.shape[0]) // 2
    x0 = (size - resized.shape[1]) // 2
    canvas[y0 : y0 + resized.shape[0], x0 : x0 + resized.shape[1]] = resized
    return canvas


def main() -> int:
    parser = argparse.ArgumentParser(description="OpenCV 基础处理 + 人脸局部模糊")
    parser.add_argument("--image", default="images/lena.jpg", help="输入图片路径（相对 B1 目录）")
    parser.add_argument("--output", default="images/compare.png", help="输出对比图路径")
    args = parser.parse_args()

    image_path = Path(args.image)
    if not image_path.is_absolute():
        image_path = BASE_DIR / image_path
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = BASE_DIR / output_path

    img = cv2.imread(str(image_path))
    if img is None:
        print(f"[ERROR] 读不到图片：{image_path}")
        return 1

    print(f"image : {image_path}")
    print(f"shape : {img.shape}   # (高, 宽, 通道)")
    print(f"dtype : {img.dtype}")

    # 1) 裁剪：先取图像中心 300x300 作为兜底 ROI
    h, w = img.shape[:2]
    cx, cy = w // 2, h // 2
    half = 150
    crop = img[max(cy - half, 0) : cy + half, max(cx - half, 0) : cx + half].copy()

    # 2) 亮度 + 对比度
    adjusted = adjust_brightness_contrast(img, alpha=1.2, beta=30)

    # 3) 全局高斯模糊
    global_blur = cv2.GaussianBlur(img, (31, 31), 0)

    # 4) 人脸检测
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
    print(f"faces : {len(faces)}")
    for i, (x, y, fw, fh) in enumerate(faces, 1):
        print(f"  face {i}: x={x}, y={y}, w={fw}, h={fh}")

    # Haar 检测框在侧脸/戴帽子时会偏小，向四周扩展 25% 覆盖完整人脸
    faces = [expand_box(x, y, fw, fh, img.shape[:2]) for x, y, fw, fh in faces]

    # 裁剪出第一张人脸的 ROI，直观展示 img[y:y+h, x:x+w]
    if faces:
        fx, fy, fw, fh = faces[0]
        crop = img[fy : fy + fh, fx : fx + fw].copy()

    # 5) 在原图副本上画框
    boxed = img.copy()
    for x, y, fw, fh in faces:
        cv2.rectangle(boxed, (x, y), (x + fw, y + fh), (0, 255, 0), 2)

    # 6) 局部马赛克 / 局部高斯模糊
    mosaic = img.copy()
    face_blur = img.copy()
    for x, y, fw, fh in faces:
        mosaic_region(mosaic, x, y, fw, fh, blocks=12)
        blur_region(face_blur, x, y, fw, fh, ksize=31)

    # 若没检测到人脸，就给整张图做局部处理，保证输出不为空
    if len(faces) == 0:
        print("[WARN] 未检测到人脸，改用图像中心区域演示局部模糊")
        x, y, fw, fh = cx - 100, cy - 100, 200, 200
        mosaic_region(mosaic, x, y, fw, fh)
        blur_region(face_blur, x, y, fw, fh)

    panels = [
        add_label(fit(boxed), "1 Original + face box"),
        add_label(fit(crop), "2 Crop face ROI"),
        add_label(fit(adjusted), "3 Brightness/Contrast"),
        add_label(fit(global_blur), "4 Global Gaussian blur"),
        add_label(fit(mosaic), "5 Face mosaic"),
        add_label(fit(face_blur), "6 Face Gaussian blur"),
    ]

    top = np.hstack(panels[:3])
    bottom = np.hstack(panels[3:])
    grid = np.vstack([top, bottom])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), grid)
    print(f"saved : {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
