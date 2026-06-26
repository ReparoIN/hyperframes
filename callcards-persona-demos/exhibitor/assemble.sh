#!/usr/bin/env bash
# Render the three exhibitor parts and concatenate them into one MP4.
# Parts stay independent/reusable; this just stitches their rendered outputs.
# Run from the hyperframes/ repo root on the machine with Chrome + TTS set up.
set -e
HF="npx hyperframes@0.7.6"
BASE="callcards-persona-demos/exhibitor"
OUT="renders/draft/persona-demos"
mkdir -p "$OUT"

for p in setup collect payoff; do
  echo "== rendering $p =="
  $HF render "$BASE/$p" --output "$OUT/exhibitor-$p.mp4" --quality draft
done

echo "== concatenating =="
printf "file '%s/exhibitor-setup.mp4'\nfile '%s/exhibitor-collect.mp4'\nfile '%s/exhibitor-payoff.mp4'\n" "$OUT" "$OUT" "$OUT" > "$OUT/exhibitor-concat.txt"
ffmpeg -y -f concat -safe 0 -i "$OUT/exhibitor-concat.txt" -c copy "$OUT/exhibitor-full.mp4"
echo "done -> $OUT/exhibitor-full.mp4"
# For seamless crossfades instead of hard cuts, use ffmpeg xfade between parts.
