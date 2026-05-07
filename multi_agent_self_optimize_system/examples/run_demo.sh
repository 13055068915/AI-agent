#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
python -m masys.cli --config configs/video_coding_demo.yaml
