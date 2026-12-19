#!/bin/bash
set -eu
mkdir -p build
clang++ -std=c++17 -O3 -Wno-c++11-narrowing -ffast-math -fobjc-arc -framework Metal -framework Foundation src/main.mm -o build/voyage
