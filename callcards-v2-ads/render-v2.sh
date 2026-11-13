#!/usr/bin/env bash
# Render callcards-v2-ads (draft). Adapted from ../render-edu.sh.
# Run from hyperframes/:  bash callcards-v2-ads/render-v2.sh [ad-filter]
# Needs: node/npx, python with kokoro-onnx + soundfile, ffmpeg/ffprobe on PATH.
FORMAT="callcards-v2-ads"
DRAFT_FLAGS="--quality draft"
FILTER="$1"

[ -f "$FORMAT/shared/music.mp3" ] || { echo "ERROR: missing $FORMAT/shared/music.mp3"; exit 1; }
mkdir -p "renders/draft/$FORMAT"

for ad in "$FORMAT"/ad-*/; do
  name=$(basename "$ad")
  [ -n "$FILTER" ] && [[ "$name" != *"$FILTER"* ]] && continue
  out="renders/draft/$FORMAT/$name.mp4"
  echo "[$name]"
  if [ ! -f "$ad/assets/voiceover.mp3" ]; then
    echo "  TTS (slot-aligned)..."
    python "$FORMAT/sync-v2-tts.py" "$name" || { echo "  ERROR: TTS failed"; continue; }
  fi
  echo "  Rendering..."
  npx -y hyperframes@0.6.27 render "$ad" --output "$out" $DRAFT_FLAGS && echo "  OK $out" || echo "  ERROR: render failed"
done
