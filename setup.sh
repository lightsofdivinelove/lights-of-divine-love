#!/bin/bash
# Installs the voice generator and its model (about 350 MB) into this folder.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q kokoro-onnx soundfile numpy scipy pillow
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices.bin ] || curl -fsSL -o voices.bin $B/voices-v1.0.bin
[ -s kokoro.onnx ] || curl -fsSL -o kokoro.onnx $B/kokoro-v1.0.onnx
