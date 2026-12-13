#!/usr/bin/env python3
"""把 YOLO .txt 标注画到图片上，生成标注检查图。"""

from pathlib import Path

import cv2
import numpy as np
import yaml

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data.yaml"
SRC = BASE / "datasets" / "coco128" / "images" / "train"
LABELS = BASE / "datasets" / "coco128" / "labels" / "train"
OUT = BASE / "images" / "annotations.png"


def draw_one(image_path: Path, names: dict[int, str]) -> np.ndarray:
    img = cv2.imread(str(image_path))
    h, w = img.shape[:2]
    label_path = LABELS / (image_path.stem + ".txt")

    if label_path.exists():
        for line in label_path.read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) != 5:
                continue
            cls_id = int(parts[0])
            cx, cy, bw, bh = map(float, parts[1:])
            x1 = int((cx - bw / 2) * w)
            y1 = int((cy - bh / 2) * h)
            x2 = int((cx + bw / 2) * w)
            y2 = int((cy + bh / 2) * h)
            color = (0, 200, 0)
            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
            name = names.get(cls_id, str(cls_id))
            cv2.putText(
                img, name, (x1 + 2, max(y1 - 6, 14)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1, cv2.LINE_AA,
            )

    return cv2.resize(img, (420, 420))


def main() -> int:
    cfg = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    names = {int(k): v for k, v in cfg["names"].items()}
    images = sorted(SRC.glob("*.jpg"))[:4]

    panels = [draw_one(p, names) for p in images]
    while len(panels) < 4:
        panels.append(np.zeros((420, 420, 3), dtype=np.uint8))

    top = np.hstack(panels[:2])
    bottom = np.hstack(panels[2:4])
    grid = np.vstack([top, bottom])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(OUT), grid)
    print(f"saved: {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
