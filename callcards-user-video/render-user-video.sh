#!/usr/bin/env bash
# Render callcards-user-video (draft). Run from hyperframes/:
#   bash callcards-user-video/render-user-video.sh [main-60s|cut-30s|main-60s-b|cut-30s-b] [--hq]
# Needs: npx, python with kokoro-onnx + soundfile, ffmpeg/ffprobe on PATH.
# Each project is self-contained (gsap, QR, logo in assets/): HyperFrames
# snapshot/render only serve files inside the project folder.
FORMAT="callcards-user-video"
FLAGS="--quality draft"; SUFFIX=""
[ "$2" = "--hq" ] && { FLAGS=""; SUFFIX="-hq"; }
mkdir -p "renders/draft/$FORMAT"
for p in "$FORMAT"/*/; do
  p="${p%/}"; name=$(basename "$p")
  [ -n "$1" ] && [ "$1" != "$name" ] && continue
  [ -f "$p/index.html" ] || continue
  echo "[$name] TTS + timing..."
  python "$FORMAT/sync-tts.py" "$name" || { echo "  ERROR: TTS failed"; continue; }
  out="renders/draft/$FORMAT/$name$SUFFIX.mp4"
  echo "  Rendering -> $out"
  npx -y hyperframes@0.6.27 render "$p" --output "$out" $FLAGS && echo "  OK $out" || echo "  ERROR: render failed"
done
