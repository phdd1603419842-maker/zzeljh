#!/usr/bin/env python3
"""B.2 YOLOv8 推理脚本。

对验证集图片做推理并保存可视化结果：
    python src/predict.py --weights runs/coco128_30e/weights/best.pt
"""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description="Predict with trained YOLOv8 weights")
    parser.add_argument("--weights", default=str(BASE_DIR / "runs/coco128_30e/weights/best.pt"))
    parser.add_argument("--source", default=str(BASE_DIR / "datasets/coco128/images/val"))
    parser.add_argument("--conf", type=float, default=0.25)
    parser.add_argument("--name", default="predict_val")
    args = parser.parse_args()

    model = YOLO(args.weights)
    model.predict(
        source=args.source,
        conf=args.conf,
        save=True,
        project=str(BASE_DIR / "runs"),
        name=args.name,
        exist_ok=True,
    )
    print(f"predictions saved to {BASE_DIR / 'runs' / args.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
