# Part C — Payoff + CTA (exhibitor)  ·  ~10s  ·  green → navy

Dashboard payoff → CTA. Simplest part; persona-agnostic CTA is reusable. Complete, lint-clean stub.

## Kickoff prompt (paste into a fresh VS Code chat, repo = `hyperframes/`)
```
Build Part C — Payoff of the exhibitor demo (callcards-persona-demos/exhibitor/payoff/).

Read first:
1. callcards-persona-demos/README.md            (style, motion library, 0.7.x conventions)
2. callcards-persona-demos/personas/exhibitor-storyboard.md   (Part C section)
3. PRODUCT-TRUTH.md                              (accuracy guardrails)

Then, in payoff/index.html:
- pf-slot: replace with a real dashboard mockup — lead rows stream in tagged Badge / QR / Form,
  notes + favorite stars, an Export button, and a count-up of the lead total. Message: one place,
  same-day follow-up. GUARDRAIL: no "automatic follow-up" — CallCards organizes data, you follow up.
- pf-cta: keep "Any device. Offline. Yours." + the call.cards url bar; polish the green→navy pivot
  and headline stagger.
Start on a clean hold frame. Keep ids prefixed pf-.

Run `npm run check` and fix everything. Then render:
npx hyperframes@0.7.6 render callcards-persona-demos/exhibitor/payoff \
  --output renders/draft/persona-demos/exhibitor-payoff.mp4 --quality draft
```

## Voiceover
Edit `voiceover-script.txt`, then `npm run tts` (calls `../../sync-tts.py`) for section-aligned VO +
cumulative beat times.

## Assemble the full video
After all three parts render, from the repo root run `bash callcards-persona-demos/exhibitor/assemble.sh`
to concat them into `renders/draft/persona-demos/exhibitor-full.mp4`.
