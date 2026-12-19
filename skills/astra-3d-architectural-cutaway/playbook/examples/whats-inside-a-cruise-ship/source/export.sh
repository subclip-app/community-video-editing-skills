#!/bin/bash
set -euo pipefail
mkdir -p build scene
clang++ -std=c++17 -O3 -Wno-c++11-narrowing -fobjc-arc -framework Metal -framework Foundation src/export.mm -o build/export
build/export | python3 src/pack.py
