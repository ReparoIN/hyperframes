# CallCards Persona Demos — Production Guide

Per-persona product-demo videos built in **HyperFrames**, in the kinetic-typography +
product-screen-motion-mockup style. One video per persona. **One VS Code chat per video.**

Start every new video chat by reading **this file** + the relevant brief in `personas/`.

---

## Personas (current set)

| # | Persona | Brief | Build doc | Status |
|---|---------|-------|-----------|--------|
| 1 | Expo **Organizer** | `personas/organizer.md` | — | to build |
| 2 | **Exhibitor / Booth** | `personas/exhibitor.md` | `personas/exhibitor-storyboard.md` | modular (3 parts) — to build |
| 3 | Expo **Attendee** | `personas/attendee.md` | — | to build |

`persona-a-priya/` is the exhibitor **smoke test** (proves the pipeline + style). Reference for
structure/conventions only — the storyboard supersedes its script.

### Build videos in reusable parts
Each persona video is built as **standalone parts** (separate compositions) + a **master** that mounts
them via `data-composition-src`. Parts render alone and can be reused across personas. The exhibitor
video is split into **setup → collect → payoff**; `setup` and `payoff` are persona-agnostic (copy-swap)
and should be reused for organizer/attendee. See `personas/exhibitor-storyboard.md` for the pattern.
Namespace ids per part (`su-…`/`co-…`/`pf-…`) and give each composition a unique `data-composition-id`
so nothing collides in the master. Each part must start/end on a clean hold frame.

---

## The look (locked)

A two-state world: **problem = cream**, **solution = brand green**, **CTA = brand navy**.
Kinetic typography drives the narrative; simplified UI "cards" (never full dashboards) are the hero.

**Palette**
- Cream (problem bg): `#f5f4f0`
- Brand green (solution bg / accent): `#00a859`  · darker press state `#008f4c`
- Brand navy (ink / CTA bg): `#0d1f35`
- Muted text: `#64748b` · hairlines: `#e6e9ee` · light bars: `#e8eef5`
- Text on green: white / cream. Card surfaces: white with soft shadow.

**Type:** `Inter` (this family auto-resolves in HyperFrames 0.7.x — lead with it; do **not** use a
`-apple-system` system stack, it throws `font_family_without_font_face`). Weights 500/800. Tight
tracking on headlines (`-1` to `-2px`).

**Aspect:** 16:9, 1920×1080, 30fps. (Vertical 9:16 social ads live in the sibling `callcards-*-ads/`
folders — different format, don't mix.)

**Principles** (from the two reference SaaS demos):
1. One idea per 3-second beat. Generous negative space. Never crowd a frame.
2. Background state change is synced to the narrative turn (problem→solution). It's a subconscious cue.
3. Text lands slightly *after* the voice — the "anticipation" beat that holds retention.
4. Show a single feature card, dim/blur the rest. Don't show the whole UI at once.
5. Snappy easing (`power2`, near-linear) for product/cursor; smoother (`power3`) for typography.

---

## Motion library — go beyond the smoke test

The smoke test only used fades, slides, a scan line, a moving cursor, and a count swap. For the real
videos, pull from this list. Each maps to a HyperFrames skill (run the `/skill` before building that
technique — they encode framework-specific patterns).

| Technique | Use it for | Skill |
|---|---|---|
| **Masked text wipe** (`clip-path` reveal) | headline entrances with more energy than a fade | `/css-animations`, `/gsap` |
| **Word-by-word stagger** + slight overshoot | kinetic typography rhythm synced to VO | `/gsap` |
| **Camera push-in / pull-back** (scale the stage wrapper) | enter a screen, then reveal the whole floor | `/gsap` |
| **Depth / parallax layers** | scene transitions with dimensionality | `/gsap` |
| **3D device tilt** (`rotateY/X` perspective, or real 3D) | premium phone/tablet hero shots | CSS 3D, or `/three` |
| **Blur-to-focus on inactive UI** (`filter: blur/brightness`) | spotlight the active card, dim siblings (Video 2) | `/gsap`, `/css-animations` |
| **Animated number counter** (count up, not swap) | lead counts, ROI numbers ticking | `/gsap` (onUpdate) |
| **SVG line-draw "thread"** (`stroke-dashoffset`) | a connection igniting between two people/booths | `/gsap`, `/css-animations` |
| **Lottie accents** | checkmarks, success bursts, wifi, sync spinner — polished micro-moments | `/lottie` |
| **Cursor + click ripple** | realistic interaction feel | `/gsap` |
| **Marker highlight** | spotlight a specific UI element mid-screen | `/hyperframes` |
| **Beat-synced reveals** | card reveals hit on the music pulse | `/hyperframes` (audio-reactive) |
| **Shared-element / card-expand transition** | a card morphs into the next scene | `/gsap` |

The organizer film's **jade-thread motif** (see `../../demo video/organizer-video-preproduction.md`)
is worth echoing here as the SVG line-draw technique — a captured connection = a green thread that
stays lit. It's a strong cohesion device across all three videos.

---

## Build conventions (HyperFrames 0.7.x)

Mirror the structure of `persona-a-priya/`:

```
<persona>/
  index.html            main composition (root timeline)
  hyperframes.json      { composition, width:1920, height:1080, duration, fps:30 }
  meta.json             { id, name, createdAt }
  package.json          dev/check/render/tts scripts
  assets/               gsap.min.js, music.mp3, cc-light.png, voiceover.mp3 (root-relative!)
  voiceover-script.txt  timestamped, section-aligned (see format below)
  compositions/         optional sub-compositions for long timelines (see density rule)
```

Hard rules (all enforced by `hyperframes lint` on 0.7.x):
1. Every timed element: `class="clip"` + `data-start` + `data-duration` + `data-track-index`.
2. Timeline is **paused** and registered: `window.__timelines["<composition-id>"] = tl;`.
3. **Asset paths must be root-relative** (`assets/...`). The old `../shared/...` pattern from the
   edu/demo ads now throws `invalid_parent_traversal_in_asset_path`. Copy shared assets *into* the
   project's own `assets/`.
4. Give every timed element a **stable `id`** (Studio edit target). Avoids `studio_missing_editable_id`.
5. If a GSAP fade-out **ends exactly on a clip boundary**, add a hard kill: `tl.set('#el',{opacity:0}, T)`.
6. Never animate GSAP `y`/`x` on an element that also has a CSS `transform` — GSAP overwrites the whole
   transform. Use `tl.fromTo(...)` (exempt) or move the transform into GSAP.
7. Keep ≤3 timed elements per track index, or split scenes into `compositions/*.html` mounted via
   `data-composition-src` (avoids `timeline_track_too_dense`).
8. Always `npm run check` (lint + validate + inspect) and fix all errors before rendering.

---

## Render + voiceover (runs on the Windows machine, not in Cowork sandbox)

The Cowork Linux sandbox can author and **lint** but cannot render (no Chrome libs / no root).
Render locally:

```bash
cd hyperframes
# 1. generate the voiceover from the script (Kokoro TTS)
npx hyperframes@0.7.6 tts callcards-persona-demos/<persona>/voiceover-script.txt \
  --out callcards-persona-demos/<persona>/assets/voiceover.mp3
# 2. render
npx hyperframes@0.7.6 render callcards-persona-demos/<persona> \
  --output renders/draft/persona-demos/<persona>.mp4 --quality draft
```

**Version note:** latest is **0.7.6** (the 0.6→0.7 jump shipped 2026-06-22). These persona projects are
built for 0.7.x. The existing `callcards-edu-ads/` etc. are pinned to **0.6.27** and would need refactoring
(the `../shared/` asset pattern) to move to 0.7 — **do not blanket-upgrade them**.

**⚠ TTS sync caveat:** these compositions are hand-timed to beat marks. Kokoro VO will **not** land
exactly on those times, so audio drifts from the visuals. Two options per video:
- **(a)** Write a per-composition sync script (like `sync-edu-tts.py`): generate TTS per `[MM:SS]`
  section, measure real durations with `ffprobe`, then rewrite the `data-start`/`data-duration` and
  GSAP trigger times to match. Best for VO-led videos.
- **(b)** Treat on-screen captions as the primary message and add VO in post / hand-tune GSAP times to
  the measured VO. Fine because captions already carry the narrative.

A silent placeholder `voiceover.mp3` is committed so the project lints/renders before TTS exists.

### Voiceover script format (section-aligned)
```
Title line
Subtitle line
Duration: ~Ns | Format: 16:9 | Style: green kinetic typography
[0:00-0:04] Spoken line for this beat.
[0:04-0:09] Next beat...
[t-end] ...Start free at call dot cards.
```
Say **"call dot cards"** in the CTA (TTS reads the dot as a pause). Visual text still shows `call.cards`.

---

## Accuracy guardrails — do NOT claim (from PRODUCT-TRUTH.md)

- ❌ Badge scan does **not** auto-fill the lead form. **The visitor fills the form.**
- ❌ CallCards does **not** send automatic follow-ups / does nothing "automatically." It gives you
  organized data to follow up fast, yourself.
- ❌ No guaranteed **offline catalog** viewing — the catalog needs connectivity; only the card ID is
  saved for resync. (Offline applies to the *lead form / capture*, which is true and is a key angle.)
- One QR = card + catalog + form. Booth mode = multi-device + offline + one dashboard, no hardware.
- Read `hyperframes/PRODUCT-TRUTH.md` and `expo/landing-copy-draft.md` before writing any script.

---

## Starting a new video (per-chat checklist)

1. Read this README + `personas/<persona>.md`.
2. `cp -r persona-a-priya <persona>` as a scaffold (or build fresh from the structure above).
3. Update `hyperframes.json` / `meta.json` / `package.json` ids and `duration`.
4. Write `voiceover-script.txt` from the brief (respect accuracy guardrails).
5. Build `index.html`: lock the script/beats first, then layer motion from the library above.
6. `npm run check` → fix all errors/warnings.
7. Render locally (commands above); decide TTS sync option (a) or (b).
8. Output to `renders/draft/persona-demos/<persona>.mp4`.
