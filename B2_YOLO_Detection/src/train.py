#!/usr/bin/env python3
"""B.2 YOLOv8 训练脚本。

在 B2_YOLO_Detection 目录下运行：
    python src/train.py --epochs 30 --imgsz 416
"""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description="Train YOLOv8n on COCO128 split")
    parser.add_argument("--model", default="yolov8n.pt")
    parser.add_argument("--data", default=str(BASE_DIR / "data.yaml"))
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--imgsz", type=int, default=416)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--name", default="coco128_30e")
    args = parser.parse_args()

    model = YOLO(args.model)
    model.train(
        data=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        workers=0,          # Windows 下避免多进程 DataLoader 问题
        project=str(BASE_DIR / "runs"),
        name=args.name,
        exist_ok=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
