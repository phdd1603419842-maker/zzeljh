#!/usr/bin/env python3
"""文件类型统计脚本（A.1 任务）。

扫描指定目录，按扩展名统计文件数量与总大小，输出表格，并可选导出 CSV。
只使用 Python 标准库，方便在 Windows / Linux 任意环境运行。

用法：
    python file_stats.py <目录> [--top 15] [--csv stats.csv]

示例：
    python file_stats.py . --top 10 --csv stats.csv
"""

from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import defaultdict
from pathlib import Path

# 统计时跳过的目录：虚拟环境、缓存、数据集、训练输出等
SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    ".idea",
    ".vscode",
    "node_modules",
    "datasets",
    "runs",
    "outputs",
    "dist",
    "build",
}


def human_size(num_bytes: int) -> str:
    """把字节数转换成易读的 B / KB / MB / GB。"""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def collect_stats(root: Path) -> dict[str, list[int]]:
    """遍历目录，返回 {扩展名: [文件数, 总字节数]}。"""
    stats: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for dirpath, dirnames, filenames in os.walk(root):
        # 原地过滤，os.walk 就不会进入这些目录
        dirnames[:] = sorted(
            d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")
        )
        for name in filenames:
            path = Path(dirpath) / name
            try:
                size = path.stat().st_size
            except OSError:
                continue  # 无权限或文件被占用时跳过
            ext = path.suffix.lower() or "(no ext)"
            stats[ext][0] += 1
            stats[ext][1] += size
    return stats


def print_table(rows: list[tuple[str, list[int]]], total_files: int, total_size: int) -> None:
    """按总大小降序打印统计表。"""
    print(f"{'Type':<14}{'Count':>8}{'Size':>14}{'Share':>9}")
    print("-" * 45)
    for ext, (count, size) in rows:
        share = (size / total_size * 100) if total_size else 0.0
        print(f"{ext:<14}{count:>8}{human_size(size):>14}{share:>8.1f}%")
    print("-" * 45)
    print(f"{'TOTAL':<14}{total_files:>8}{human_size(total_size):>14}{100.0:>8.1f}%")


def write_csv(path: Path, rows: list[tuple[str, list[int]]], total_files: int, total_size: int) -> None:
    """导出 CSV；utf-8-sig 让 Excel 直接正确显示中文。"""
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["type", "count", "bytes", "size_human"])
        for ext, (count, size) in rows:
            writer.writerow([ext, count, size, human_size(size)])
        writer.writerow(["TOTAL", total_files, total_size, human_size(total_size)])


def main() -> int:
    parser = argparse.ArgumentParser(description="按扩展名统计目录中的文件数量与大小")
    parser.add_argument("path", nargs="?", default=".", help="要统计的目录，默认当前目录")
    parser.add_argument("--top", type=int, default=15, help="只显示前 N 类，默认 15")
    parser.add_argument("--csv", type=Path, help="把完整结果导出为 CSV 文件")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    if not root.is_dir():
        print(f"[ERROR] 目录不存在：{root}")
        return 1

    stats = collect_stats(root)
    rows = sorted(stats.items(), key=lambda item: item[1][1], reverse=True)

    total_files = sum(count for count, _ in stats.values())
    total_size = sum(size for _, size in stats.values())

    print(f"Root : {root}")
    print(f"Types: {len(rows)}    Files: {total_files}")
    print()
    print_table(rows[: max(args.top, 1)], total_files, total_size)

    if args.csv:
        csv_path = args.csv.expanduser().resolve()
        write_csv(csv_path, rows, total_files, total_size)
        print(f"\nCSV saved to: {csv_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
