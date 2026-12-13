#!/usr/bin/env python3
"""C.1 手写数字识别：MLP 与 CNN 对比实验。

- 数据集：MNIST（torchvision 自动下载）
- 模型：MLP（全连接）与 CNN（两层卷积 + 池化）
- 记录每个 epoch 的训练 loss 与测试准确率，画对比曲线

用法：
    python c1_mnist.py --epochs 3
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
IMAGE_DIR = BASE_DIR / "images"


class MLP(nn.Module):
    """28x28 展平为 784 维，经过一个隐藏层输出 10 类。"""

    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Flatten(),
            nn.Linear(28 * 28, 512),
            nn.ReLU(),
            nn.Linear(512, 10),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class CNN(nn.Module):
    """保留二维结构：卷积 -> ReLU -> 池化，重复两次，再展平分类。"""

    def __init__(self) -> None:
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 5 * 5, 128),
            nn.ReLU(),
            nn.Linear(128, 10),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.features(x)
        return self.classifier(x)


def build_loaders(batch_size: int) -> tuple[DataLoader, DataLoader]:
    transform = transforms.Compose(
        [transforms.ToTensor(), transforms.Normalize((0.1307,), (0.3081,))]
    )
    train_set = datasets.MNIST(DATA_DIR, train=True, download=True, transform=transform)
    test_set = datasets.MNIST(DATA_DIR, train=False, download=True, transform=transform)
    train_loader = DataLoader(train_set, batch_size=batch_size, shuffle=True)
    test_loader = DataLoader(test_set, batch_size=256, shuffle=False)
    return train_loader, test_loader


def evaluate(model: nn.Module, loader: DataLoader) -> float:
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in loader:
            outputs = model(images)
            predicted = outputs.argmax(dim=1)
            correct += (predicted == labels).sum().item()
            total += labels.size(0)
    return correct / total


def train_one(
    model: nn.Module,
    train_loader: DataLoader,
    test_loader: DataLoader,
    epochs: int,
    lr: float = 1e-3,
) -> tuple[list[float], list[float]]:
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    losses: list[float] = []
    accuracies: list[float] = []

    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        start = time.time()

        for images, labels in train_loader:
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * images.size(0)

        avg_loss = running_loss / len(train_loader.dataset)
        accuracy = evaluate(model, test_loader)
        losses.append(avg_loss)
        accuracies.append(accuracy)

        print(
            f"  epoch {epoch}/{epochs}  loss={avg_loss:.4f}  "
            f"test_acc={accuracy * 100:.2f}%  ({time.time() - start:.1f}s)",
            flush=True,
        )

    return losses, accuracies


def plot_curves(
    mlp_loss: list[float],
    mlp_acc: list[float],
    cnn_loss: list[float],
    cnn_acc: list[float],
    out_path: Path,
) -> None:
    epochs = range(1, len(mlp_loss) + 1)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))

    axes[0].plot(epochs, mlp_loss, "o-", label="MLP")
    axes[0].plot(epochs, cnn_loss, "s-", label="CNN")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("Train loss")
    axes[0].set_title("Training loss")
    axes[0].grid(alpha=0.3)
    axes[0].legend()

    axes[1].plot(epochs, [a * 100 for a in mlp_acc], "o-", label="MLP")
    axes[1].plot(epochs, [a * 100 for a in cnn_acc], "s-", label="CNN")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Test accuracy (%)")
    axes[1].set_title("Test accuracy")
    axes[1].set_ylim(90, 100)
    axes[1].grid(alpha=0.3)
    axes[1].legend()

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    print(f"saved: {out_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="MNIST: MLP vs CNN")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=64)
    args = parser.parse_args()

    torch.manual_seed(42)
    train_loader, test_loader = build_loaders(args.batch_size)
    print(f"train={len(train_loader.dataset)}  test={len(test_loader.dataset)}")

    print("\n[MLP]")
    mlp = MLP()
    mlp_loss, mlp_acc = train_one(mlp, train_loader, test_loader, args.epochs)

    print("\n[CNN]")
    cnn = CNN()
    cnn_loss, cnn_acc = train_one(cnn, train_loader, test_loader, args.epochs)

    print("\n===== summary =====")
    print(f"MLP final: {mlp_acc[-1] * 100:.2f}%")
    print(f"CNN final: {cnn_acc[-1] * 100:.2f}%")

    plot_curves(mlp_loss, mlp_acc, cnn_loss, cnn_acc, IMAGE_DIR / "curves.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
