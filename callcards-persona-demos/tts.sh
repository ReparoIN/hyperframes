#!/usr/bin/env bash
# TTS wrapper for the persona-demo parts (setup / collect / payoff).
#
# Why this exists: `npm run tts` shells out to bare `python`, which on this machine
# resolves to a broken miniconda install (Failed to import encodings). It also needs
# Python313 — where kokoro-onnx lives — first on PATH so the inner `hyperframes tts`
# subprocess finds the model. This wrapper fixes both, matching render-edu.sh /
# render-demo.sh, then runs the section-aligned helper.
#
# Usage (from a part dir, via `npm run tts`):  bash ../../tts.sh .
set -e
export PATH="/c/Users/Harish-Ops/AppData/Local/Programs/Python/Python313:/c/Users/Harish-Ops/AppData/Local/Programs/Python/Python313/Scripts:$PATH"
exec python "$(dirname "$0")/sync-tts.py" "${1:-.}"
