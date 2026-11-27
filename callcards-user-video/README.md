# callcards-user-video

The exhibitor video "One QR across your booth", built from `../USER-VIDEO-SCRIPT-2026-11.md`.
Faceless, 9:16, TTS voiceover, all motion graphics rebuilt from the `expo` landing page
(branch `feat/landing-e`: `LandingHero`, `ArtTentCard`, `ArtStandee`, `LandingInsight`, `LandingGiveCollect`).

| File | What it is |
|---|---|
| `main-60s/` | 60 s version A (13 VO lines, 13 scenes) |
| `main-60s-c/` | **60 s version C, the winner (2026-11-27).** Same as A except 0:12-0:20: the scan shot's phone frame fades, the card, catalog and form move into the split view together, then each zooms with a jade outline as the VO names it |
| `main-60s-b/` | 60 s version B (kept for reference): the phone shrinks to the left in place of the QR and the parts fly out of it one by one |
| `cut-30s/`, `cut-30s-b/`, `cut-30s-c/` | 30 s cuts, **generated** from the matching 60 s file by `make-cut-30s.py` (`-b`, `-c`). Don't edit them by hand |
| `sync-tts.py` | Slot-aligned Kokoro TTS per `[MM:SS-MM:SS]` line, cached in `assets/lines/`. Writes `voiceover.mp3`, `music-bed.mp3`, `timing.json`, and retimes every `data-from`/`data-to` clip in `index.html` |
| `make-cut-30s.py` | Rebuilds `cut-30s/index.html` from the 60 s file |
| `render-user-video.sh` | TTS + render. `bash callcards-user-video/render-user-video.sh [main-60s\|cut-30s] [--hq]` |
| `shared/` | `music.mp3`, `qr-callcards.svg` (a real QR for https://call.cards, made with the landing page's `qrcode` lib) |

Each project folder is self-contained (`assets/gsap.min.js`, QR, logo): HyperFrames `snapshot` and `render` don't serve files outside the project folder.

Outputs: `renders/draft/callcards-user-video/main-60s[-b|-c].mp4` (62.2 s) and `cut-30s[-b|-c].mp4` (31.4 s). Use the `-c` files.

## Re-run (from `hyperframes/`)

```bash
bash callcards-user-video/render-user-video.sh main-60s       # after editing main-60s
python callcards-user-video/make-cut-30s.py -c                 # then regenerate the cut (no flag = A, -b = B)
bash callcards-user-video/render-user-video.sh cut-30s
```
Add `--hq` for full quality. To check frames without rendering:
`npx -y hyperframes@0.6.27 snapshot callcards-user-video/main-60s --at 3.5,21`.

## Changes from the script (founder review, 2026-11-27)

- Opening: no fast morph cycle. A single QR on "One QR.", then it lands on the banner and the whole booth appears with the same QR on every surface.
- 0:20 "save your contact in one tap" is now "And your card stays in their CallCards list, to find after the expo." No "any time": for a visitor who isn't signed in, the list is probably on that phone only.
- Payoff line: "Follow up the same day, while they still remember you." (30 s: "so you can follow up the same day"). The owner is always the one who follows up.
- End card: "Leads ready instantly." / "Make your **free** QR" / `https://call.cards`. No Free chip.

## Made-up details (review)

- Every app screen is a mock-up, not the real UI: the visitor page, "Saved cards", "Quick Add", "Visitor forms", the booth form and the lead list.
- Extra sample names: Daniel Kim and Lucia Rossi (paper form rows); Nordic Yarns, Bianchi Tessuti and Kumar Dyes (visitor's saved cards); "Hall 1 → Hall 6".
- The 40-stall grid stands in for the stock aisle shot (ST row at 0:23).
- Voice is the HyperFrames default Kokoro voice (`af_heart`). Founder VO is still open.

## Still needed to replace the mock-ups (record on dev, signed in, 9:16)

Sample data: exhibitor Loomcraft / Alex Carter. Visitors: Maria Santos (card), James Okafor (badge with a vCard QR), Priya Nair (paper form), Tom Becker (booth form).

1. Visitor phone camera scanning a printed tent card, then the card page opening (0:08).
2. Visitor page scroll: card with links, catalog, form (0:12).
3. Visitor's saved-cards list in CallCards after the scan (0:20).
4. Business card photo into Quick Add, then Save (0:35).
5. Badge with a vCard QR, scanned and saved (0:39).
6. Printed CallCards visitor form, Digitise, rows, Save (0:42).
7. Booth form on a tablet signed in to the same account, a visitor typing (0:46).
8. The owner's lead list with all four new leads, newest on top (0:50).
9. Optional stock: a visitor walking a busy expo aisle (0:23).
