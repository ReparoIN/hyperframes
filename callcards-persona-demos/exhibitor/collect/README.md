# Part B — Collect (exhibitor)  ·  ~24s  ·  green

The **heart** of the video: three capture methods matched to attendee intent. Build this part first —
it sets the motion bar. Complete, lint-clean stub with labeled slots + guardrails at each beat.

## Kickoff prompt (paste into a fresh VS Code chat, repo = `hyperframes/`)
```
Build Part B — Collect of the exhibitor demo (callcards-persona-demos/exhibitor/collect/).

Read first:
1. callcards-persona-demos/README.md            (style, motion library, 0.7.x conventions)
2. callcards-persona-demos/personas/exhibitor-storyboard.md   (Part B section)
3. PRODUCT-TRUTH.md                              (accuracy guardrails)

Then, in collect/index.html, replace the labeled slots (co-slot1/2/3) with real call.cards UI mockups
and layer richer motion (threads, blur-to-focus, count-up, 3D card flip, tap ripple):
- co-slot1 (rusher): phone in-app QR scanner locks on a badge / CallCards QR; a NOTE is typed; "Saved".
  GUARDRAIL: scan + note ONLY — do NOT show the attendee's full lead auto-filling.
- co-slot2 (intentional): attendee phone scans the booth QR; card + catalog drop into their phone
  (thread inbound); lead form fills; return visit = one-tap "Share my card".
  GUARDRAIL: card+catalog save, but catalog viewing needs connectivity — no offline-catalog claim.
- co-slot3 (bad WiFi): attendee types into the laptop booth form; WiFi drops → "Saved offline";
  returns → "Synced". Offline applies to the capture form (accurate, core feature).
Stay green throughout. Name the situation each beat ("In a hurry?" / "Interested?" / "WiFi dead?").
Start/end on clean hold frames. Keep ids prefixed co-.

Run `npm run check` and fix everything. Then render:
npx hyperframes@0.7.6 render callcards-persona-demos/exhibitor/collect \
  --output renders/draft/persona-demos/exhibitor-collect.mp4 --quality draft
```

## Voiceover
Edit `voiceover-script.txt`, then `npm run tts` (calls `../../sync-tts.py`) for section-aligned VO +
cumulative beat times to paste into the GSAP timeline.

## Highlight
Badge = speed · QR = two-way value · offline form = reliability. This trio is the differentiator.
