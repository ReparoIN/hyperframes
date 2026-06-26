# Exhibitor Demo — Refined Storyboard (modular, build-ready)

> Companion to `exhibitor.md`. Read `../README.md` (style, motion, conventions) + `../../PRODUCT-TRUTH.md`
> (guardrails) first. Built in **three reusable parts** + a master that stitches them. 16:9, ~50s combined.

## The spine (one idea)
**However an attendee comes to your booth — rushing, curious, or in a WiFi dead zone — CallCards
captures them. Set up in under a minute, on the laptop you already have.**

---

## Architecture — three standalone parts + a concat assembly

Each part is its **own standalone HyperFrames project** (own timeline, assets, short arc) so it renders
alone AND is reusable. Final video = render the three, then **ffmpeg-concat** them (`assemble.sh`).
(We don't use a `data-composition-src` master: HyperFrames 0.7.x flags cross-folder `../` mounts as a
path error, and concat keeps the parts truly independent.)

```
callcards-persona-demos/exhibitor/
  setup/        index.html + assets/ + config   -> "Part A — Setup"      (~16s)
  collect/      index.html + assets/ + config   -> "Part B — Collect"    (~24s)
  payoff/       index.html + assets/ + config   -> "Part C — Payoff/CTA" (~10s)
  assemble.sh   renders all three + ffmpeg concat -> exhibitor-full.mp4   (~50s)
```

Scaffold is built and lint-clean (0/0 on 0.7.6): each part has a placeholder headline + labeled
**screen slots** at the storyboard beats — fill the slots with real UI mockups and add motion polish.
A reusable `../sync-tts.py` generates section-aligned VO and prints the cumulative beat times to paste
into each timeline.

**Reuse:** `setup/` and `payoff/` are persona-agnostic enough to drop into the organizer/attendee
videos with copy swaps. `collect/` is exhibitor-specific. For seamless part-to-part transitions instead
of hard cuts, swap the concat for ffmpeg `xfade`.

**Rules for clean reuse (important):**
- Each part starts and ends on a **clean hold frame** (no mid-motion in/out) so parts can be sequenced
  or used alone without a jarring cut.
- Each part owns its **background-state in/out**: Setup ends on green; Collect lives in green; Payoff
  takes green→navy. (If a part is reused standalone, it still reads correctly.)
- **Namespace every id** with a part prefix (`su-…`, `co-…`, `pf-…`) and give each composition a unique
  `data-composition-id` so ids don't collide when all three mount into the master.
- Assets are root-relative inside each part's own `assets/` (per README 0.7.x rule).
- The master sequences parts with cumulative `data-start` offsets; verify nesting via `hyperframes docs
  compositions` and the `/hyperframes` skill before wiring it.

---

## PART A — SETUP  (~16s) · cream → ends green
Message: *no app, no hardware — live in under a minute.* **Login removed.**
Flow: **Get Started → onboarding → Start Booth.**

| t | On screen (mock) | VO / caption | Highlight | Motion |
|---|---|---|---|---|
| 0:00–0:04 | Stylized exhibitor walks to an **empty booth**, sits, opens laptop | "Expo day. Your booth. Just you and a laptop." | calm-before, about to come alive | slow push-in; cream bg |
| 0:04–0:09 | Browser frame; cursor types **`call.cards`** in URL bar → landing → **Get Started** | "Open any browser. Type call dot cards. Get started." | the **URL bar** — no app, no install | cursor + type-on; key clicks; button ripple |
| 0:09–0:13 | **Onboarding form**: Name, Phone, Company, Title (fields fill) | "A few details about you." | speed — fields fill fast | staggered field fill |
| 0:13–0:16 | **Start Booth** button (top) → **booth form page** opens; figure **turns laptop to attendee**, leans back | "Tap Start Booth — you're live." | the lean-back = "ready" | **bg pivot cream→green** on "live"; laptop rotates to viewer |

End frame: green, booth form facing viewer, figure relaxed. (Clean hold for hand-off.)

## PART B — COLLECT  (~24s) · green
Intro (0:00–0:03): "Capture every lead — **three ways, matched to the moment.**" (3 icons preview)

**B1 — Badge scan · the rusher (0:03–0:10)**
- Mock: exhibitor **phone**, in-app **QR scanner**; scans an attendee **badge** (or their CallCards QR);
  a **note** is typed, "Saved". Small **~2 sec** tag.
- VO: "In a hurry? Scan their badge, add a note. Two seconds — the queue keeps moving."
- Highlight: **speed** + note. Motion: reticle lock, note slides up, ✓.
- ⚠ Guardrail: show **scan + note saved**, NOT the attendee's full contact auto-filling. (Raw badge → full
  details come from the organizer DB after the show; a scanned *CallCards* QR saves to the Cards tab.)

**B2 — Attendee scans your QR · the intentional (0:10–0:18)**
- Mock: **attendee phone** scans the **booth QR**. (a) your **card + catalog drop into their phone**
  (thread inbound); (b) a **lead form** appears — first-timer **fills it**, returning visitor gets
  **one-tap "Share my card"**.
- VO: "Genuinely interested? They scan your QR — your card and catalog land on their phone, and they
  share their details back. Next time, one tap."
- Highlight: the **two-way exchange**. Motion: green threads both directions; card flips into a wallet;
  form fill; tap ripple for the return-visit tap.
- ⚠ Guardrail: card + catalog **save**; catalog **viewing needs connectivity** — don't promise offline catalog.

**B3 — Offline booth form · bad WiFi (0:18–0:24)**
- Mock: attendee types into the **booth form on the laptop**; **WiFi drops** → "**Saved offline**"; WiFi
  returns → "**Synced ✓**".
- VO: "WiFi dead zone? The booth form works offline — and syncs the moment you're back."
- Highlight: **offline → sync** reliability. Motion: wifi glyph greys, badge pop, green sync sweep.
- ✅ Accurate: offline = the **capture form** (real core feature).

End frame: green, three small "captured" markers held. (Hand-off to payoff.)

## PART C — PAYOFF + CTA  (~10s) · green → navy
| t | On screen | VO / caption | Highlight | Motion |
|---|---|---|---|---|
| 0:00–0:05 | **Dashboard**: all leads, **source tags** (badge / QR / form), notes + favorite stars, **Export** | "Every lead, every method — one dashboard. Export and follow up the same day." | one place; same-day follow-up | rows stream in source-tagged; count up; export pulse |
| 0:05–0:10 | **Navy** CTA: "Any device. Offline. Yours." + `https://call.cards` + logo | "Any device. Offline. Yours. Start free at call dot cards." | the close | bg green→navy; headline stagger; url-bar reveal |

---

## Shared screens to mock (asset checklist)
A (setup): browser **URL bar** typing `call.cards` · landing + **Get Started** · **onboarding form**
(Name, Phone, Company, Title) · **Start Booth** + **booth form page**.
B (collect): phone **in-app QR scanner** + **note** · **attendee phone** receiving card+catalog → lead
form / one-tap share · booth form **offline→synced** states.
C (payoff): **dashboard** (source tags, notes/favorites, Export) · **navy CTA** + url bar + logo.

## What to highlight (priority order)
1. **Three ways matched to intent** (B) — the differentiator. Name the situation each time.
2. Badge = **speed** · QR = **two-way value** · offline form = **reliability**.
3. Setup **under a minute, no app/hardware** (A) — the URL-bar moment + lean-back.
4. **One dashboard, source-tagged, same-day export** (C) — follow up while hot.

## Accuracy guardrails (recap — PRODUCT-TRUTH.md)
- Badge scan = scan + note, **not** an auto-filled full lead. The visitor fills their own details.
- No "automatic" follow-up — CallCards organizes the data; the exhibitor follows up.
- Catalog needs connectivity to view; **offline = the capture form**, not the catalog.
- One QR = card + catalog + form. Booth mode = multi-device + offline + one dashboard, no hardware.

## Build order (one VS Code chat per part)
1. **Part B — Collect** first (the heart; highest-value, proves the motion bar).
2. **Part A — Setup** (simpler; reusable).
3. **Part C — Payoff** (simplest; reusable).
4. **Assemble** — run `assemble.sh` (renders all three + concat to `exhibitor-full.mp4`); balance seams.
Each chat: read README + this file + PRODUCT-TRUTH → build that part's `index.html` → `npm run check` →
render `renders/draft/persona-demos/exhibitor-<part>.mp4`.
