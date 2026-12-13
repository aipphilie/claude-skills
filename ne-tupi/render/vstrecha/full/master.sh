#!/usr/bin/env bash
set -eu
export CHANNEL=1
python3 sync.py
python3 mix.py
node render.cjs
bash hd.sh
