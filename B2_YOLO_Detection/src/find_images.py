#!/usr/bin/env python3
"""按类别名筛选 COCO128 中的图片，方便挑图做标注练习。

用法：
    python src/find_images.py --class person --max-objects 3 --limit 8
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data.yaml"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--class", dest="class_name", required=True, help="类别名，如 person/dog/car")
    parser.add_argument("--split", default="train", choices=["train", "val"])
    parser.add_argument("--max-objects", type=int, default=5, help="最多包含多少个目标")
    parser.add_argument("--limit", type=int, default=10, help="最多列出多少张")
    args = parser.parse_args()

    cfg = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    names = {str(v): int(k) for k, v in cfg["names"].items()}
    if args.class_name not in names:
        print(f"未知类别：{args.class_name}")
        print("可用类别示例：", ", ".join(list(names)[:20]))
        return 1

    class_id = names[args.class_name]
    img_dir = BASE / "datasets" / "coco128" / "images" / args.split
    lbl_dir = BASE / "datasets" / "coco128" / "labels" / args.split

    found = []
    for img in sorted(img_dir.glob("*.jpg")):
        label = lbl_dir / (img.stem + ".txt")
        if not label.exists():
            continue
        lines = [ln.split() for ln in label.read_text(encoding="utf-8").splitlines() if ln.strip()]
        ids = [int(parts[0]) for parts in lines if len(parts) == 5]
        if class_id in ids and len(ids) <= args.max_objects:
            found.append((img, ids))

    print(f"类别 {args.class_name}（id={class_id}），共找到 {len(found)} 张")
    for img, ids in found[: args.limit]:
        print(f"  {img}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
