# Expo organizer flow: routes and on-screen wording

Live on call.cards since 2026-12-01 (`deploy/prod/2026-12-01.1`). Use these exact
strings in the storyboard. The product is free: no prices on screen.

The founder's line from `expo/EXPO-BOOTH-LINK-BRIEF-2026-11.md` is unchanged.

## 1. Admin creates the expo

- Route: `/admin/tent-cards`
- Booths come in through **Batch Import**: a CSV with a `Stall No` column
  (e.g. `A12`, `B3`). One batch = one expo.
- Then the **Expos** tab:
  - Heading: **Expos**
  - Helper text: "An expo is a card batch. Import the organizer's booth list in
    Batch Import (with a "Stall No" column), then set the expo details here."
  - Picker: **Expo batch**, items read `{Expo name} ({N} booths)`
  - Section **Expo details**: Expo name · Start date · End date ·
    Venue (optional) · City (optional)
  - Buttons: **Save details and stalls** · **Download all tent cards (PDF)** ·
    **Download organizer report (PDF)**
  - Table heading: **Booths · {X} of {N} set up**, columns Stall · Booth ·
    Card ID · Set up (Yes / Not yet)
  - Toasts: "Expo details saved", "{N} tent cards in one PDF"

## 2. Tent cards

- One PDF, all booths, sorted by stall (A2 before A10; no stall last).
- Under the QR: **Stall A12 · {card ID}**
- QR opens `call.cards/cc/{cardId}`.

## 3. Booth claims its card

- Route: `/claim/{cardId}/{claimCode}` (the claim link the admin sends each booth).

## 4. Post-expo organizer report (PDF)

- Title: **{Expo name}: booth report**, then dates · venue, city
- Four stats: **booths** · **booths set up their card** ·
  **booths captured leads** · **leads captured in total**
- Line: **By method:** QR / badge scans & visitor shares · Booth form ·
  Business card / typed · Paper form · Other
- Table: Stall · Booth · Card set up · one column per method · Total
- Footnote: "Leads captured on CallCards during the expo dates. Counts only: lead
  names and contact details belong to each booth and are not shared."
- Counts only. Never show lead names or contacts in the video.
