#!/usr/bin/env python3
"""
sync-v2-tts.py - section-aligned TTS for callcards-v2-ads.

Adapted from ../sync-edu-tts.py. The edu script assumes a hook/reasons/CTA
layout; v2 ads follow a shot table with fixed time slots, so this version:

  1. Generates TTS per [MM:SS-MM:SS] section (Kokoro via hyperframes tts).
  2. Places each section at its scripted slot start (+LEAD). If the previous
     line runs past that, the section is pushed back (prev end + GAP).
  3. Mixes all sections into assets/voiceover.mp3 (ffmpeg adelay + amix).
  4. Rewrites index.html: the `const T = {...}; /*TIMING*/` line and the
     data-start / data-duration of every clip listed in CLIPS below.

Usage (from hyperframes/):
  python callcards-v2-ads/sync-v2-tts.py ad-01
"""
import os, re, json, subprocess, tempfile, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HF_VERSION = "hyperframes@0.6.27"
VOICE = os.environ.get("CC_TTS_VOICE", "")  # empty = hyperframes default (af_heart)
LEAD = 0.25      # seconds of picture before each line starts
FIRST_LEAD = 0.45  # first line lands on the card-pile impact
LAST_LEAD = 0.7  # end card starts building before the final line
GAP = 0.2        # minimum silence between lines when a line overruns
TAIL = 2.0       # hold after the last line (>= 1.5s)
MIN_TOTAL = 30.0
MAX_TOTAL = 32.0
MUSIC_FADE = 2.5  # music fades out over the last N seconds
OVERLAP = 0.5    # scene layers stay up this long under the next scene's fade-in

NPX = shutil.which("npx") or "npx"

# clip id -> (start key, end key, extra seconds on end). Keys index into T.
CLIPS = {
    "desk": ("s1", "s5", OVERLAP),
    "t1": ("s1", "s2", 0), "t2": ("s2", "s3", 0), "t3": ("s3", "s4", 0),
    "flip": ("s4", "s5", OVERLAP), "t4": ("s4", "s5", 0),
    "sc5": ("s5", "s6", OVERLAP), "t5": ("s5", "s6", 0),
    "sc6": ("s6", "s7", OVERLAP), "t6": ("s6", "s7", 0),
    "sc7": ("s7", "end", 0),
    "stage": ("s1", "end", 0), "vo": ("s1", "end", 0), "music": ("s1", "end", 0),
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, r.stdout.strip(), r.stderr.strip()


def parse_sections(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\[(\d+):(\d+)-(\d+):(\d+)\]\s+(.+)", line.strip())
            if m:
                a, b, c, d, text = m.groups()
                out.append((int(a) * 60 + int(b), int(c) * 60 + int(d), text.strip()))
    return out


def duration(path):
    ok, out, _ = run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out) if ok and out else 0.0


def tts(text, out_mp3):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(text)
        tmp = f.name
    try:
        cmd = [NPX, "-y", HF_VERSION, "tts", tmp, "--output", out_mp3]
        if VOICE:
            cmd += ["--voice", VOICE]
        ok, _, err = run(cmd)
        if not ok or not os.path.exists(out_mp3):
            print(f"      tts error: {err[-300:]}")
            return False
        return True
    finally:
        os.unlink(tmp)


def fmt(x):
    return f"{round(x, 2):.2f}".rstrip("0").rstrip(".")


def set_attr(content, el_id, attr, val):
    ident = f'id="{el_id}"'
    idx = content.find(ident)
    if idx == -1:
        print(f"  WARN: #{el_id} not found in HTML")
        return content
    s = content.rfind("<", 0, idx)
    e = content.find(">", idx) + 1
    tag = re.sub(rf'{attr}="[^"]*"', f'{attr}="{val}"', content[s:e])
    return content[:s] + tag + content[e:]


def process(ad_dir):
    sections = parse_sections(os.path.join(ad_dir, "voiceover-script.txt"))
    if len(sections) != 7:
        print(f"  expected 7 sections, got {len(sections)}")
        return False
    os.makedirs(os.path.join(ad_dir, "assets"), exist_ok=True)
    tmpdir = tempfile.mkdtemp()
    try:
        files, starts, scene = [], [], []
        prev_end = 0.0
        for i, (slot, _slot_end, text) in enumerate(sections):
            mp3 = os.path.join(tmpdir, f"s{i}.mp3")
            print(f"    [{i+1}/7] {text[:60]}")
            if not tts(text, mp3):
                return False
            d = duration(mp3)
            lead = FIRST_LEAD if i == 0 else (LAST_LEAD if i == len(sections) - 1 else LEAD)
            st = max(slot + lead, prev_end + GAP if i else 0)
            scene.append(max(float(slot), st - lead))
            starts.append(st)
            files.append(mp3)
            prev_end = st + d
            print(f"      {d:.2f}s  speech {st:.2f}-{prev_end:.2f}  (slot {slot}s)")
        total = round(max(MIN_TOTAL, prev_end + TAIL), 2)
        if total > MAX_TOTAL:
            print(f"  WARN: needs {total}s, over the {MAX_TOTAL}s cap")

        out = os.path.join(ad_dir, "assets", "voiceover.mp3")
        cmd = ["ffmpeg", "-y"]
        for f in files:
            cmd += ["-i", f]
        chains = [f"[{i}:a]aresample=24000,adelay={int(s*1000)}:all=1[a{i}]" for i, s in enumerate(starts)]
        mix = "".join(f"[a{i}]" for i in range(len(files)))
        chains.append(f"{mix}amix=inputs={len(files)}:normalize=0,apad[out]")
        cmd += ["-filter_complex", ";".join(chains), "-map", "[out]", "-t", str(total), "-ac", "1", out]
        ok, _, err = run(cmd)
        if not ok:
            print(f"  ffmpeg error: {err[-400:]}")
            return False
        print(f"  Audio: {duration(out):.2f}s -> {out}")

        mbed = os.path.join(ad_dir, "assets", "music-bed.mp3")
        ok, _, err = run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", os.path.join(HERE, "shared", "music.mp3"), "-t", str(total),
                          "-af", f"afade=t=out:st={total - MUSIC_FADE}:d={MUSIC_FADE}", mbed])
        if not ok:
            print(f"  ffmpeg music error: {err[-300:]}")
            return False
        T = {"vo7": round(starts[-1], 2)}
        T.update({f"s{i+1}": round(s, 2) for i, s in enumerate(scene)})
        T["end"] = total
        html_path = os.path.join(ad_dir, "index.html")
        with open(html_path, encoding="utf-8") as f:
            html = f.read()
        html = re.sub(r"const T = \{[^}]*\}; /\*TIMING\*/", f"const T = {json.dumps(T, separators=(',', ':'))}; /*TIMING*/", html)
        for el, (a, b, extra) in CLIPS.items():
            start = T[a]
            dur = min(T[b] + extra, total) - start
            html = set_attr(html, el, "data-start", fmt(start))
            html = set_attr(html, el, "data-duration", fmt(dur))
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  HTML timing: {T}")
        return True
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    flt = sys.argv[1] if len(sys.argv) > 1 else None
    for name in sorted(os.listdir(HERE)):
        d = os.path.join(HERE, name)
        if os.path.isdir(d) and name.startswith("ad-") and (not flt or flt in name):
            print(f"\n[{name}]")
            if not process(d):
                sys.exit(1)
