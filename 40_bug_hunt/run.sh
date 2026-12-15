#!/usr/bin/env bash
# Run from this folder: bash run.sh
set -x
mypy count_en.py
python -X dev count_en.py
