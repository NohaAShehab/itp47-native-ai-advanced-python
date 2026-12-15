#!/usr/bin/env bash
# Run from this folder: bash run.sh
set -x
python demo.py
mypy --strict demo.py
