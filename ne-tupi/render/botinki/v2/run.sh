#!/usr/bin/env bash
set -eu
node render.cjs A B
node render.cjs
bash hd.sh
