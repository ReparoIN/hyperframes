# Part A — Setup (exhibitor)  ·  ~16s  ·  cream → green

Flow: **Get Started → onboarding → Start Booth** (no login). Persona-agnostic — reusable for
organizer/attendee with copy swaps. This folder is a complete, lint-clean stub with labeled screen
slots at each beat; fill the slots with real UI mockups and add motion.

## Kickoff prompt (paste into a fresh VS Code chat, repo = `hyperframes/`)
```
Build Part A — Setup of the exhibitor demo (callcards-persona-demos/exhibitor/setup/).

Read first:
1. callcards-persona-demos/README.md            (style, motion library, 0.7.x conventions)
2. callcards-persona-demos/personas/exhibitor-storyboard.md   (Part A section)
3. PRODUCT-TRUTH.md                              (accuracy guardrails)

Then, in setup/index.html, replace the labeled screen slots (su-browser, su-onboard, su-launch)
with real call.cards UI mockups and layer motion from the README's motion library:
- su-browser: browser chrome, cursor types "call.cards" in the URL bar, then Get Started.
- su-onboard: onboarding form — Name, Phone, Company, Title — fields fill in a stagger.
- su-launch: Start Booth button (top) → booth form page; figure turns laptop to viewer, leans back.
Keep the cream→green pivot on "you're live". Start/end on clean hold frames. Keep ids prefixed su-.

Run `npm run check` and fix everything. Then render:
npx hyperframes@0.7.6 render callcards-persona-demos/exhibitor/setup \
  --output renders/draft/persona-demos/exhibitor-setup.mp4 --quality draft
```

## Voiceover
Edit `voiceover-script.txt`, then from this folder run `npm run tts` (calls `../../sync-tts.py`) to
generate section-aligned VO and print the cumulative beat times to paste into the GSAP timeline.

## Guardrails
No login step. No app/hardware claims beyond truth. Don't show any feature not in PRODUCT-TRUTH.
