#!/usr/bin/env python3
"""Extract candidate screenshots from a technical video with ffmpeg."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def parse_timestamps(raw: str) -> list[float]:
    values: list[float] = []
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" in item:
            parts = [float(part) for part in item.split(":")]
            seconds = 0.0
            for part in parts:
                seconds = seconds * 60 + part
            values.append(seconds)
        else:
            values.append(float(item))
    return values


def format_timestamp(seconds: float) -> str:
    total = int(round(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def run_ffmpeg(video: Path, output: Path, timestamp: float) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-ss",
        str(timestamp),
        "-i",
        str(video),
        "-frames:v",
        "1",
        "-q:v",
        "2",
        str(output),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="Input video path")
    parser.add_argument("--output", required=True, help="Output screenshot directory")
    parser.add_argument("--timestamps", help="Comma-separated timestamps, e.g. 12.5,01:20,02:03")
    parser.add_argument("--interval", type=float, help="Extract one frame every N seconds")
    parser.add_argument("--limit", type=int, default=40, help="Maximum frames for interval extraction")
    parser.add_argument("--prefix", default="frame", help="Output filename prefix")
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg was not found on PATH.")

    video = Path(args.video)
    if not video.exists():
        raise SystemExit(f"Video not found: {video}")

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.timestamps:
        timestamps = parse_timestamps(args.timestamps)
    elif args.interval:
        timestamps = [args.interval * i for i in range(args.limit)]
    else:
        raise SystemExit("Provide --timestamps or --interval.")

    visuals = []
    for index, timestamp in enumerate(timestamps, start=1):
        filename = f"{index:02d}_{args.prefix}-{int(round(timestamp)):05d}.png"
        path = output_dir / filename
        run_ffmpeg(video, path, timestamp)
        visuals.append(
            {
                "file": str(path.as_posix()),
                "type": "screenshot",
                "source": str(video),
                "timestamp": format_timestamp(timestamp),
                "purpose": "candidate screenshot; review before publishing",
                "alt_zh": "",
                "alt_en": "",
            }
        )

    manifest = output_dir / "frame-manifest.json"
    manifest.write_text(json.dumps({"visuals": visuals}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Extracted {len(visuals)} frame(s) to {output_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
