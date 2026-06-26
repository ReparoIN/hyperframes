# Persona 3 — Expo Attendee

> Read `../README.md` first (style, motion library, build conventions, accuracy guardrails).

## Who
A visitor walking the expo floor — collecting brochures, scanning QR codes, swapping cards. Ends the
day with a bag of paper they'll never open and contacts they can't find later. Has no reason to download
yet another event app.

## What they need / fear
- **Needs:** a frictionless way to keep what they liked (the exhibitor's card + catalog) and to share
  their own details without writing on a form every single time.
- **Fears:** losing brochures, app fatigue, giving details into a void with nothing kept for themselves.

## The hook for the attendee
> The visitor gets a **free digital business card for life** — and every exhibitor they liked is saved
> in one place. They come *back* to it.

## Product flow to mock (accurate to PRODUCT-TRUTH — "Visitor Flow, First Scan")
1. Visitor **scans an exhibitor's QR** (no app download).
2. Sees the **exhibitor's digital card**; it's **saved to their CallCards wallet** (Cards tab).
3. Shown a **lead form**; fills it → **their own free digital card is created**.
4. **Second scan onward:** they just **tap to share** their card back — no re-filling the form.
5. Their saved cards/catalogs live in one organized wallet; raw QR/text scans go to the **Scans** tab,
   with **Notes & Favorites** to remember who mattered.

Accuracy: the catalog needs connectivity to view (only the card ID is saved for resync) — don't promise
fully-offline catalog browsing. No app download is required to scan/receive a card.

## Narrative beats (target ~35–40s; lighter, friendlier than organizer)
- **Hook (cream):** a bag stuffed with brochures + a fan of paper cards. "You'll keep none of these."
- **Pivot → green:** "Scan once. Keep everything." 
- **Beat 1 — First scan:** phone scans a booth QR → exhibitor card flips in and **drops into a wallet**
  stack. "Their card — saved to your wallet. No app."
- **Beat 2 — Your own card is born:** quick form → a clean personal digital card materializes.
  "And you get your own digital card. Free. For life."
- **Beat 3 — Tap to share (the payoff):** at the next booth, no form — a single **tap** sends the card;
  a green thread connects the two. "Next booth? Just tap. No forms ever again."
- **Beat 4 — The wallet:** the Cards tab fills with saved exhibitors; a Favorite star + note on one.
  "Everyone you met — organized, with notes. Nothing lost."
- **CTA (navy):** "Your expo, in your pocket. Free at call.cards."

## Motion notes
- Hero technique = **card-into-wallet** drops (a card scales/falls into a stack) and the **tap-to-share
  thread** draw-on. Use a **3D card flip** for the personal-card reveal, **stagger** the wallet filling,
  and a satisfying **tap ripple** on the share beat. Friendly easing (a little bounce on `back.out`).

## Headline / resonance
Keep-everything + free-for-life. **"Scan once. Keep everything."**
