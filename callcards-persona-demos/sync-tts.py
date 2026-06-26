#!/usr/bin/env python3
"""
sync-tts.py — section-aligned TTS for the persona-demo compositions (16:9, custom layouts).

These compositions are hand-timed to beat marks, but single-pass TTS doesn't respect section
boundaries, so audio drifts from the visuals. This helper:

  1. Parses the [MM:SS-MM:SS] sections from a project's voiceover-script.txt
  2. Generates TTS per section (via `hyperframes tts`) and measures each with ffprobe
  3. Concatenates them into assets/voiceover.mp3 (no padding between sections)
  4. Prints the CUMULATIVE start time of each section

Then paste those cumulative times into the GSAP timeline as the trigger time for each beat, so
each scene reveal lands exactly when its line starts. (This is README option (a), done robustly
without trying to auto-rewrite arbitrary HTML.)

Usage:
    python ../../sync-tts.py .                 # run inside a part folder (setup/ collect/ payoff/)
    python sync-tts.py callcards-persona-demos/exhibitor/collect

Windows note (from the edu playbook): kokoro-onnx lives in Python313 — put it first on PATH:
    export PATH="/c/Users/Harish-Ops/AppData/Local/Programs/Python/Python313:\
/c/Users/Harish-Ops/AppData/Local/Programs/Python/Python313/Scripts:$PATH"
"""
import os, re, sys, shutil, subprocess, tempfile

SECTION_RE = re.compile(r'^\[(\d+):(\d+)-\d+:\d+\]\s*(.+)$')

def which(name):
    return shutil.which(name) or shutil.which(name + ".cmd")

def ffprobe_dur(path):
    out = subprocess.check_output([
        which("ffprobe"), "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ], text=True).strip()
    return float(out)

def main():
    proj = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    script = os.path.join(proj, "voiceover-script.txt")
    assets = os.path.join(proj, "assets")
    os.makedirs(assets, exist_ok=True)
    if not os.path.exists(script):
        sys.exit(f"no voiceover-script.txt in {proj}")

    sections = []
    for line in open(script, encoding="utf-8"):
        m = SECTION_RE.match(line.strip())
        if m:
            sections.append(m.group(3).strip())
    if not sections:
        sys.exit("no [MM:SS-MM:SS] sections found in script")

    hf = which("hyperframes") or which("npx")
    if hf is None:
        sys.exit("hyperframes/npx not found on PATH")

    tmp = tempfile.mkdtemp(prefix="hf-tts-")
    parts, cum, times = [], 0.0, []
    for i, text in enumerate(sections):
        txt = os.path.join(tmp, f"s{i}.txt")
        mp3 = os.path.join(tmp, f"s{i}.mp3")
        open(txt, "w", encoding="utf-8").write(text)
        cmd = ([which("hyperframes")] if which("hyperframes")
               else [which("npx"), "hyperframes@0.7.6"]) + ["tts", txt, "--output", mp3]
        subprocess.run(cmd, check=True)
        d = ffprobe_dur(mp3)
        times.append((cum, cum + d, text))
        cum += d
        parts.append(mp3)

    # concat into assets/voiceover.mp3
    listf = os.path.join(tmp, "list.txt")
    open(listf, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = os.path.join(assets, "voiceover.mp3")
    subprocess.run([which("ffmpeg"), "-y", "-f", "concat", "-safe", "0",
                    "-i", listf, "-c", "copy", out], check=True)

    print(f"\nwrote {out}  (total {cum:.2f}s)\n")
    print("Paste these CUMULATIVE start times into the GSAP timeline beat triggers:")
    for start, end, text in times:
        print(f"  t={start:6.2f}s  ({end-start:4.2f}s)  {text[:70]}")

if __name__ == "__main__":
    main()
