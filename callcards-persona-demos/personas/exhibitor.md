# Persona 2 — Exhibitor / Booth

> Read `../README.md` first (style, motion library, build conventions, accuracy guardrails).
> **Build doc:** `exhibitor-storyboard.md` — the refined, scene-by-scene script for the actual video.
> v0 smoke test exists at `../persona-a-priya/` — reuse its structure; the storyboard supersedes its script.

## Who
The person running the booth on expo day — a marketing manager, founder, or booth staff. Laptop or
phone on the table, visitors arriving in waves. Has bled leads to paper forms, illegible handwriting,
single-laptop bottlenecks, and dead WiFi.

## What they need / fear
- **Needs:** something that just works on expo day — offline, fast to hand over, usable by all staff
  on all devices at once, with leads in one place ready to follow up while hot.
- **Fears:** WiFi dying, losing a lead between capture and spreadsheet, fragmented data across devices.

## Headline / resonance
Capability + reliability. **"Any device. Offline. Yours."**

## Product flow to mock (accurate to PRODUCT-TRUTH)
1. **One QR = everything** — card + catalog + lead form behind a single code. No printing.
2. **A visitor scans → fills the 6-field form** (Name, Phone, Email, Designation, Company, Notes).
   The visitor types; *you keep the lead*. (Do NOT imply the form auto-fills.)
3. **Booth mode, multi-device** — staff log into the same account (or scan the "Share Booth Mode" QR);
   every device shows the same live lead list. One captures, everyone sees it.
4. **Offline-first** — the lead form works with no connection; captures save and sync when WiFi returns.
5. **Badge scanner + context** — scan any QR, add a note / mark Favorite *at the moment of scan*. Beats
   a rented scanner: real-time, with context, no cold bulk file later.
6. **Dashboard + export** — all leads, all devices, one dashboard; export to follow up fast in any CRM.

## Narrative beats (target ~40–45s)
- **Hook (cream):** the midnight spreadsheet / illegible paper pile. "Every expo ends the same way."
- **Pivot → green:** "What if your booth just captured them — cleanly, on every device?"
- **Beat 1 — One QR:** a single QR fans into three cards (card · catalog · form). "One code. Everything."
- **Beat 2 — Scan + form fill:** phone mockup, form fills, submit, tick. "Six fields. They type. Done."
- **Beat 3 — Multi-device live:** phone + tablet + laptop, a fresh lead row ignites on all three, counter
  ticks up. "Live on every device. One shared list."
- **Beat 4 — Offline:** WiFi drops, "Saved offline", returns, "Synced". "WiFi dies? The form doesn't care."
- **Beat 5 — Badge + note (NEW vs smoke test):** quick badge scan, a note + Favorite star added inline.
  "Scan a badge, add the context while it's fresh."
- **CTA (navy):** "Any device. Offline. Yours. Start free at call.cards."

## Refinements vs the v0 smoke test
- Add **Beat 1 (One QR → 3 cards)** and **Beat 5 (badge + note/Favorite)** — both are core and missing.
- Upgrade motion: number **counts up** (not a swap); a green **thread draws** from the visitor's phone
  to the booth dashboard on capture; **blur-dim** the two inactive devices during the offline focus;
  word-by-word headline stagger; a subtle **camera push-in** entering the phone screen.
- Tighten VO to the beats and run a sync script (README option a) — this is a VO-led demo.
