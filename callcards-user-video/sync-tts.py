#!/usr/bin/env python3
"""
sync-tts.py - slot-aligned TTS for callcards-user-video.

Adapted from ../callcards-v2-ads/sync-v2-tts.py, made generic:
  * any number of [MM:SS-MM:SS] sections in voiceover-script.txt
  * clip timing comes from attributes in index.html instead of a CLIPS table:
      data-from="s3" data-to="s5" [data-extra="0.5"]
    -> data-start = T.s3, data-duration = T.s5 + extra - T.s3
    ("end" is the composition end)

Steps:
  1. TTS per section (Kokoro via hyperframes tts), cached in assets/lines/.
  2. Each line is placed at its slot start (+LEAD); an overrunning line pushes
     the next one back (prev end + GAP).
  3. Mixes assets/voiceover.mp3 and a faded assets/music-bed.mp3.
  4. Writes assets/timing.json and, if index.html exists, rewrites its
     `const T = {...}; /*TIMING*/` line, every data-from clip, and the
     composition / hyperframes.json duration.

T keys: s1..sN = scene starts, v1..vN = VO line starts, e1..eN = VO line ends, end.

Usage (from hyperframes/):
  python callcards-user-video/sync-tts.py main-60s [--fresh]
"""
import os, re, json, subprocess, tempfile, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HF_VERSION = "hyperframes@0.6.27"
VOICE = os.environ.get("CC_TTS_VOICE", "")  # empty = hyperframes default (af_heart)
LEAD = 0.25
FIRST_LEAD = 0.5
LAST_LEAD = 0.6
GAP = 0.2
TAIL = 2.0
MUSIC_FADE = 2.5
MUSIC_VOL = 0.12
NPX = shutil.which("npx") or "npx"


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


def retime_clips(html, T, total):
    def fix(m):
        tag = m.group(0)
        a = re.search(r'data-from="([^"]+)"', tag).group(1)
        b = re.search(r'data-to="([^"]+)"', tag)
        b = b.group(1) if b else "end"
        ex = re.search(r'data-extra="([^"]+)"', tag)
        extra = float(ex.group(1)) if ex else 0.0
        start = T[a]
        dur = min(T[b] + extra, total) - start
        tag = re.sub(r'data-start="[^"]*"', f'data-start="{fmt(start)}"', tag)
        tag = re.sub(r'data-duration="[^"]*"', f'data-duration="{fmt(dur)}"', tag)
        return tag
    return re.sub(r"<[^>]*data-from=\"[^\"]+\"[^>]*>", fix, html)


def process(ad_dir, fresh):
    sections = parse_sections(os.path.join(ad_dir, "voiceover-script.txt"))
    n = len(sections)
    nominal = sections[-1][1]
    assets = os.path.join(ad_dir, "assets")
    cache = os.path.join(assets, "lines")
    os.makedirs(cache, exist_ok=True)
    meta_path = os.path.join(cache, "lines.json")
    meta = json.load(open(meta_path, encoding="utf-8")) if os.path.exists(meta_path) and not fresh else {}

    files, starts, ends, scene = [], [], [], []
    prev_end = 0.0
    for i, (slot, _e, text) in enumerate(sections):
        mp3 = os.path.join(cache, f"l{i+1:02d}.mp3")
        if meta.get(str(i)) != text or not os.path.exists(mp3):
            print(f"    TTS [{i+1}/{n}] {text[:60]}")
            if not tts(text, mp3):
                return False
            meta[str(i)] = text
        d = duration(mp3)
        lead = FIRST_LEAD if i == 0 else (LAST_LEAD if i == n - 1 else LEAD)
        st = max(slot + lead, prev_end + GAP if i else 0)
        scene.append(max(float(slot), st - lead))
        starts.append(st)
        files.append(mp3)
        prev_end = st + d
        ends.append(prev_end)
        flag = "" if st - lead <= slot + 0.01 else f"  PUSHED +{st - lead - slot:.2f}s"
        print(f"    [{i+1:2d}] slot {slot:5.1f}s  speech {st:6.2f}-{prev_end:6.2f}  ({d:.2f}s){flag}")
    json.dump(meta, open(meta_path, "w", encoding="utf-8"), indent=1)

    total = round(max(nominal, prev_end + TAIL), 2)
    if total > nominal + 3:
        print(f"  WARN: runs {total}s, {total - nominal:.1f}s over the {nominal}s target")

    out = os.path.join(assets, "voiceover.mp3")
    cmd = ["ffmpeg", "-y"]
    for f in files:
        cmd += ["-i", f]
    chains = [f"[{i}:a]aresample=24000,adelay={int(s*1000)}:all=1[a{i}]" for i, s in enumerate(starts)]
    chains.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad[out]")
    cmd += ["-filter_complex", ";".join(chains), "-map", "[out]", "-t", str(total), "-ac", "1", out]
    ok, _, err = run(cmd)
    if not ok:
        print(f"  ffmpeg error: {err[-400:]}")
        return False
    mbed = os.path.join(assets, "music-bed.mp3")
    ok, _, err = run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", os.path.join(HERE, "shared", "music.mp3"), "-t", str(total),
                      "-af", f"afade=t=out:st={total - MUSIC_FADE}:d={MUSIC_FADE}", mbed])
    if not ok:
        print(f"  ffmpeg music error: {err[-300:]}")
        return False

    T = {}
    T.update({f"s{i+1}": round(s, 2) for i, s in enumerate(scene)})
    T.update({f"v{i+1}": round(s, 2) for i, s in enumerate(starts)})
    T.update({f"e{i+1}": round(s, 2) for i, s in enumerate(ends)})
    T["end"] = total
    json.dump(T, open(os.path.join(assets, "timing.json"), "w"), indent=1)
    print(f"  Audio {total}s -> {out}")

    html_path = os.path.join(ad_dir, "index.html")
    if os.path.exists(html_path):
        html = open(html_path, encoding="utf-8").read()
        html = re.sub(r"const T = \{[^}]*\}; /\*TIMING\*/", f"const T = {json.dumps(T, separators=(',', ':'))}; /*TIMING*/", html)
        html = retime_clips(html, T, total)
        html = re.sub(r'(data-composition-id="[^"]+"[^>]*?data-duration=")[^"]*"', rf'\g<1>{fmt(total)}"', html)
        open(html_path, "w", encoding="utf-8").write(html)
        hj = os.path.join(ad_dir, "hyperframes.json")
        if os.path.exists(hj):
            cfg = json.load(open(hj))
            cfg["duration"] = total
            json.dump(cfg, open(hj, "w"), indent=2)
        print("  index.html retimed")
    return True


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fresh = "--fresh" in sys.argv
    for name in sorted(os.listdir(HERE)):
        d = os.path.join(HERE, name)
        if os.path.isfile(os.path.join(d, "voiceover-script.txt")) and (not args or args[0] in name):
            print(f"\n[{name}]")
            if not process(d, fresh):
                sys.exit(1)
