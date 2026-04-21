from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


DEFAULT_FILES = [
    "技术架构图.drawio",
    "部署架构图.drawio",
    "业务流程图.drawio",
]


def find_drawio_executable(drawio_home: Path) -> Path:
    candidates = [
        drawio_home / "draw.io.exe",
        drawio_home / "Draw.io.exe",
        drawio_home / "drawio.exe",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"未在 {drawio_home} 找到 draw.io 可执行文件")


def export_file(executable: Path, source: Path, target: Path):
    target.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(executable),
        "--export",
        "--format",
        target.suffix.lstrip("."),
        "--output",
        str(target),
        str(source),
    ]
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description="Export draw.io diagrams to image assets.")
    parser.add_argument("--drawio-dir", required=True, help="Directory containing drawio source files.")
    parser.add_argument("--output-dir", required=True, help="Directory for exported images.")
    parser.add_argument(
        "--drawio-home",
        default=r"D:\Program Files\draw.io",
        help="Installation directory of draw.io.",
    )
    parser.add_argument(
        "--format",
        default="png",
        choices=["png", "svg", "pdf"],
        help="Export format.",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        default=DEFAULT_FILES,
        help="Specific drawio files to export.",
    )
    args = parser.parse_args()

    drawio_dir = Path(args.drawio_dir).resolve()
    output_dir = Path(args.output_dir).resolve()
    drawio_home = Path(args.drawio_home).resolve()

    executable = find_drawio_executable(drawio_home)

    exported = []
    for name in args.files:
        source = drawio_dir / name
        if not source.exists():
            print(f"SKIP {source}")
            continue
        target = output_dir / f"{source.stem}.{args.format}"
        export_file(executable, source, target)
        exported.append(target)
        print(target)

    if not exported:
        raise SystemExit("未导出任何图表，请检查输入目录和文件名。")


if __name__ == "__main__":
    main()
