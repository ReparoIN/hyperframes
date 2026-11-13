# callcards-v2-ads

Ads built from `../AD-SCRIPTS-V2-2026-11.md`. Same pipeline as `callcards-edu-ads/`
(HyperFrames HTML + GSAP, local Kokoro TTS, ffmpeg), but with its own scripts so the shared ones stay untouched.

| File | What it is |
|---|---|
| `shared/` | `music.mp3` + `cc-light.png`, copied from `callcards-edu-ads/shared/` |
| `sync-v2-tts.py` | Copy of `../sync-edu-tts.py`, adapted for 7 shot-table sections. Each line is placed at its scripted slot (+0.25s); a line that overruns pushes the next one back. Rewrites the `const T = {...}; /*TIMING*/` line and clip timings in `index.html` |
| `render-v2.sh` | Copy of `../render-edu.sh` for this folder |

## ad-01-monday-pile: draft rendered (2026-11-11)

Output: `renders/draft/callcards-v2-ads/ad-01-monday-pile.mp4` (1080x1920, 30.9s, draft quality, VO + music).

**Revision 2026-11-12:** at the user's request, the end card is now "Make your free QR" / "2 minutes · no app to install" / call.cards URL bar, built in 3 beats. The build starts 0.7s before the VO, holds 2s after it, and the music fades out over the last 2.5s. The sync script now writes the faded bed to `assets/music-bed.mp3`. The new VO line is "Make your free QR in 2 minutes. Call dot cards." Both nits below are fixed: the mug moved away from the watermark, and the S5 phone screens now hard-switch instead of crossfading.

All seven VO lines fit their shot-table slots, so scene cuts land on the scripted 0/3/7/11/14/21/25s marks. The ad runs 30.9s because of the end-card hold (cap 32s).

Re-run, from `hyperframes/`:

```bash
# visuals only (keeps the existing voiceover)
npx -y hyperframes@0.6.27 render callcards-v2-ads/ad-01-monday-pile --output renders/draft/callcards-v2-ads/ad-01-monday-pile.mp4 --quality draft
# regenerate VO + timing, then render
rm callcards-v2-ads/ad-01-monday-pile/assets/voiceover.mp3 && bash callcards-v2-ads/render-v2.sh ad-01
```

Full quality: drop `--quality draft`.

### Guesses made (review these)

- **All motion graphics, no real footage.** The optional top-down hand-drop shot is an illustrated card pile falling onto a desk. No hand is shown.
- **End card** sub-line "2 minutes · no app to install" is the user's copy (2-minute setup confirmed by the user).
- **Voice** is the HyperFrames default Kokoro voice (`af_heart`), the same as the edu ads. To try another voice, set `CC_TTS_VOICE=am_michael` before the sync script.
- **On-screen text vs VO differ at 0:11** ("Paper only takes. It gives nothing back." on screen, "It's not you. Paper only takes." spoken). Both are used exactly as the script has them.
- **Made-up UI copy inside the phone mocks** (not in the script): business name "Shree Packaging", form title "Get this catalog", field labels Name/Number, button "Send", list header "Leads / Today", lead "Ravi Kumar 98765 43210", tag "Quote". The phones are generic mocks, not real CallCards screens. Swap in screen recordings for a final cut.
- The QR pattern is decorative and does not scan.
- The star is amber (`#f5a623`). It's the only colour that isn't from the brand palette.
- Music: the same track as the edu ads (`nastelbom-upbeat-501716`) at 0.12 volume.
- ~~Known nits~~ (fixed 2026-11-12): the mug overlapping the watermark, and the double screens in the S5 crossfade.

### Environment change

`kokoro-onnx` and `soundfile` were missing, so `hyperframes tts` failed. I installed them with `python -m pip install --user kokoro-onnx soundfile` (Python 3.13). The model downloaded to `~/.cache/hyperframes/tts/`.

### Revision 2026-11-13 (founder-approved lines)
- S2 (0:03): VO and on-screen text are now "Every day you wait, they remember you less."
- S4 (0:11): VO is "It's not you. Paper makes you wait." On screen it's the same line, split "It's not you. / Paper makes you wait." (guess: the old on-screen "It gives nothing back." was dropped).
- S5 (0:14): VO is "One QR on your table. They scan it. Their name and number are on your phone. Instantly." On screen it's "Their number. / On your phone. / Instantly." in 3 beats. The phone sequence moves about 1s earlier so the owner's phone lands on "on your phone".
- `AD-SCRIPTS-V2-2026-11.md` was not edited here; another agent owns it.
