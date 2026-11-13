# Video Tooling Review — 2026-11

Question: is there a better way to make CallCards short ads (15–30s, 9:16) and a 3–6 min VSL
than the current HyperFrames + Azure TTS pipeline?

**Short answer:** no wholesale switch. Keep HyperFrames as the motion-graphics engine. The
gap is not the tool. It is the **creative format**: everything we have is faceless animated
text over TTS. Add a human face (founder on camera) and real screen recordings of the app.

Sources are mostly vendor/affiliate blogs. Prices conflict across sources: treat every number
as indicative and check the vendor page before paying. **[U] = unverified / single weak source.**

---

## 1. "Claude Motion": it exists

- An Anthropic feature, **in beta**. It turns a prompt, chart, report or images into a short
  animation that Claude writes as code (text, charts, shapes, images). Saved as an Artifact,
  exportable to **MP4**. Each element is code, so you can change one word or timing and leave
  the rest. Official: https://support.claude.com/en/articles/17454997-get-started-with-claude-motion
- **No video generation model:** no realistic footage, no people.
- **Plans: Team and Enterprise only.** On by default on Team. Off on Enterprise until an owner
  enables it. **Pro/Max not listed.** Longer animations use more of the plan's usage limit.
- Help article dated 2026-10-08. Third-party coverage gives that as the launch date [U].
- **Not documented:** aspect ratios (9:16?), resolution, max length, **audio/voiceover**. Third-party
  write-ups don't say either (https://vuela.ai/blog/can-claude-make-videos,
  https://pexo.ai/blog/what-is-claude-motion-3387).
- **For us:** conceptually the same thing HyperFrames already does (LLM writes animation code,
  renders MP4), but hosted, with no voiceover sync we can confirm, and gated to a Team plan. Worth a
  15-minute test **only if** we already have Team access: make one hook animation, then check whether
  it exports 9:16. Not a reason to buy a Team seat.

## 2. HyperFrames: still a good choice

- Open source (Apache 2.0) from **HeyGen**. It renders HTML/CSS/GSAP to deterministic MP4 frames
  via headless browser + FFmpeg. "Write HTML. Render video. Built for agents."
  https://github.com/heygen-com/hyperframes · https://hyperframes.heygen.com/introduction
- GitHub on 2026-11-11: ~82k stars, ~7k commits, 9 agent skills
  (`npx skills add heygen-com/hyperframes`), ~450 catalog blocks (captions etc.), Studio editor,
  optional Lambda / HeyGen cloud rendering. Needs Node 22+ and FFmpeg. Repo uses Git LFS.
  The GitHub page shows no tagged releases. Check that our `npm i -g hyperframes` is current.
- Other agent video stacks (OpenMontage, video-use) reportedly use it as a backend [U]
  (https://explainx.ai/blog/hyperframes-heygen-html-to-video-ai-agents-2026).
- Fit: our product **is** a web app. HTML is the most faithful way to show its UI, and our
  section-locked TTS sync (`sync-edu-tts.py`) already works. Switching costs real time for no
  output gain.

## 3. Code/template video alternatives

- **Remotion** (React): the most mature option. Official Claude Code plugin + Agent Skills since
  Jan 2026 (https://www.remotion.dev/docs/ai/claude-code-plugin). A company licence is needed above
  a small team size [U, check remotion.dev/license]. We already have `demo video/remotion/`.
- **Revideo** (fork of Motion Canvas): headless rendering, MIT licence. Now under Midrender, with
  an MCP route to agents [U] (https://midrender.com/revideo,
  https://www.pkgpulse.com/guides/remotion-vs-motion-canvas-vs-revideo-programmatic-video-2026).
- **Motion Canvas**: core is effectively dormant (last release Dec 2024 per pkgpulse) [U].
- Verdict: running **two** code toolchains (HyperFrames + Remotion) is the real waste.
  Pick one. HyperFrames has all 30 ads + the sync pipeline, so consolidate there and archive the
  Remotion project once its storyboards are mined.

## 4. Generative video (Veo, Sora, Kling, Runway, Luma)

- **On-screen text/UI is still unreliable.** Veo guidance: text on signs/screens "often appears
  distorted", so add it in post (https://www.mindstudio.ai/blog/google-veo3). Sources disagree on
  whether Kling 3.0 or Veo 3.1 handles text better (https://oakgen.ai/blog/kling-3-vs-veo-3-1-tested).
  **None can render our real app UI faithfully.** Never use them for the product screens.
- Indicative API prices (https://invideo.io/blog/ai-video-model-pricing/,
  https://apiframe.ai/blog/ai-video-api-pricing-2026):
  - Veo 3.1: ~$0.40/s 1080p with audio, Fast ~$0.10–0.15/s. So an 8s clip is ~$1–3.
  - Kling 3.0: ~$0.03–0.11/s via resellers [U, wide spread].
  - Runway Gen-4.5: ~$0.12/s (12 credits/s).
  - Sora 2 API: reportedly being sunset (Sept 2026) [U]. Don't build on it.
- **Good use for us:** 3–6s B-roll inserts with no text: a crowded expo hall, a pile of business
  cards, an exhibitor phone-in-hand. Then composite our real UI on top in HyperFrames. Budget
  ~$10–20 per ad batch.

## 5. AI avatars / UGC tools + voice

- **HeyGen**: free 3 watermarked/mo, Creator ~$29/mo, Pro ~$49/mo, 175+ languages
  (https://www.heygen.com/blog/best-ai-avatar-tools-ugc-ads, vendor source).
- **Arcads**: ~$99–110/mo for ~10 videos, the most "UGC-actor" realism
  (https://www.wireflow.ai/blog/arcads-pricing) [U, prices not public].
- **Creatify**: ~$19–39/mo entry, URL-to-ad, ecommerce focus
  (https://creatify.ai/blog/the-8-best-ai-ugc-ad-tools-in-2026).
- **Synthesia**: corporate training look, wrong vibe for ads. Not researched in depth.
- **No source confirms Indian-accented avatars/actors** in any of these. That matters: an American
  AI actor selling to Indian exhibitors reads as fake. **HeyGen digital twin of the founder**
  (own face + own voice) is the one avatar use that fits.
- **Voice:** sources say ElevenLabs leads on expressiveness and has good Indian-English voices.
  Azure is cheaper (~$15/M chars neural vs ElevenLabs ~$40+/M) and has India regions
  (https://fish.audio/blog/text-to-speech-api-comparison-pricing-features/,
  https://invideo.io/blog/ai-voice-model-pricing/). Quality claims for en-IN are **unverified**.
  Run a blind A/B: same hook, Azure en-IN neural vs 2–3 ElevenLabs Indian-English voices.
  ElevenLabs Starter/Creator tier is enough for our volume.

## 6. What performs for B2B short ads in 2026 (evidence is thin)

- No head-to-head study of UGC vs founder vs demo vs faceless exists in what I found, and none
  is India-specific.
- Meta: UGC-style ranks 4th of 15 asset types by hit rate, ahead of high-production
  (https://library.motionapp.com/research/creative-benchmarks-2026/top-asset-types). "Text-forward"
  assets also rank well on that page. Our faceless text ads are not the wrong format, just one format.
- UGC CTR 1.88% vs polished 1.41% on Meta, but recall and >$200 purchase intent are higher for
  polished (Benly 12k ads, via https://blog.mean.ceo/?p=11677) [U]. "Clarity beats polish"
  (https://segwise.ai/blog/why-boring-ads-beat-polished-ads.md).
- LinkedIn: video median CTR 0.24%, below single image at 0.42%. Keep video ads <30s, ideally <15s.
  Founder-voice video is a recurring pattern in competitor tests
  (https://zenabm.com/blog/linkedin-video-ads-best-practices,
  https://www.rivalads.io/blog/linkedin-ads-benchmarking-what-b2b-competitors-are-testing-now) [observational].
- Implication: test **format** before tooling. Run 3 cells (faceless text, founder selfie, screen-rec
  demo) on the same hook. CallCards is free, so the KPI is signups per ₹, not CTR.

---

## Comparison

| Tool | Best for | Cost (indicative) | Agent/code-friendly? | Fit 1–5 |
|---|---|---|---|---|
| HyperFrames (current) | Animated text/UI, captions, VO-synced ads | Free (OSS) | Yes, HTML/GSAP + official skills | **5** |
| Claude Motion | Quick animated explainers from a prompt | Team/Enterprise plan only | Yes (hosted), no VO confirmed | 2 |
| Remotion | React-based programmatic video, VSL chapters | Free small teams, licence above [U] | Yes, official Claude plugin | 3 (duplicate of HF) |
| Revideo / Motion Canvas | TS vector explainers | Free | Partial / none | 1 |
| Veo 3.1 | Text-free B-roll with audio | ~$0.10–0.40/s | API | 3 (B-roll only) |
| Kling 3.0 | Cheap B-roll | ~$0.03–0.11/s [U] | API via resellers | 3 (B-roll only) |
| Runway Gen-4.5 | B-roll, editing tools | ~$0.12/s | API | 2 |
| Sora 2 | n/a | API sunsetting [U] | — | 1 |
| HeyGen | Founder digital twin, avatar VO | $0–49/mo | API + owns HyperFrames | 4 (twin only) |
| Arcads | AI "UGC actor" ads | ~$110/mo [U] | Web UI | 2 (no Indian actors confirmed) |
| Creatify | URL-to-ad, ecommerce | ~$19–39/mo | Web UI/API | 2 |
| ElevenLabs | Expressive VO, Indian-English | ~$5–22/mo tiers | API | 4 (A/B vs Azure) |
| Azure TTS (current) | Cheap, reliable en-IN neural | ~$15/M chars | API | 4 |
| Phone + screen recorder | Founder-on-camera, real app demo | ₹0 | No | **5** |

## Recommended stack

**(a) Short ads (15–30s, 9:16)**
1. Keep HyperFrames + `sync-edu-tts.py` for faceless text/UI ads (already 30 built).
2. Add **real screen recordings** of call.cards on a phone (scan → card → lead) as video layers
   inside HyperFrames, instead of re-drawing the UI in HTML.
3. Add a **founder-on-camera** cell: 10–20s phone selfie at an expo, captions burned in by HyperFrames.
4. Optional: 1–2 Veo/Kling text-free B-roll shots per ad (~$1–3 each).
5. Voice: A/B Azure en-IN vs ElevenLabs Indian-English once. Keep the winner.

**(b) VSL (3–6 min)**
- **Founder on camera + screen recording**, edited in a normal NLE (CapCut/DaVinci, free). A VSL
  carries trust, and a synthetic voice over animated text for 5 minutes will not hold attention.
- HyperFrames renders the inserts: title cards, stat callouts, chapter bumpers, captions.
- Fallback if on-camera isn't possible: a HeyGen digital twin of the founder (own voice), not a stock avatar.

## Keep hyperframes?

**Keep.** It is free, open source, actively maintained by HeyGen, built for agents, and matches
how our product looks (HTML). Archive `demo video/` (Remotion) after mining its storyboards, so we run
only one code toolchain. Don't buy a Team seat for Claude Motion.

---

## Addendum 2026-11-13: zero-filming options

Scope: no camera at all. B-roll from AI or stock, real phone screen recordings, HyperFrames for text/UI, local or API voice.
Same rule as above: **[U] = unverified / single weak source**. Most prices come from affiliate or competitor blogs.

**Higgsfield: a reseller and front-end, not its own video model.** It bundles third-party models (Seedance 2.5 by
default, plus Seedance 2.0, Kling 3.0, Veo 3.1, Grok Video, its own "Soul" image models, GPT Image 2.6) behind one
credit wallet, plus a "Marketing Studio" for UGC/product ads with stock AI presenters.
- Plans (Blotato, checked 2026-10-30, competitor source): Starter $19/270 credits (no full Seedance), Plus $59 ($47 annual)/1,200,
  Ultra $129/3,000. Credits don't roll over. Kling 3.0 720p ≈ 7 credits per 5s clip; Seedance 2.5 1080p ≈ 80 credits per 5s [U].
  A separate pay-as-you-go **API** has its own $ balance ($5 minimum, Kling 3.0 from ~$0.084/s) [U, figures conflict].
- **Agent skills (`higgsfield-ai/skills`) are real and official.** They drive the `higgsfield` CLI (`higgsfield auth login`,
  device flow, no API key). Plan credits are spent at standard rates. Skills include generate (image/video/audio/3D, Marketing Studio,
  "Virality Predictor"), soul-id, product-photoshoot, brandkit, faceless-video/video-explainer, youtube-thumbnail and websites.
  **No hard spend cap:** the skill tells the agent to "prefer the quality default" (expensive Seedance 2.5) and not to
  pre-estimate cost. The help centre says any limit is a prompt instruction only. If used, set the model to Kling 3.0 yourself and check `higgsfield account` balance.
- Indian expo B-roll: plausible for **wide or blurred crowds, stall aisles, hands with a visiting-card diary**. Close-up faces read
  "AI" more often on Seedance (Reddit, via aliteq.com [U]). **No review tests Indian crowd scenes.** On-screen text: reviews disagree
  on Kling vs Seedance, so the rule from section 4 stands: keep all text and UI in HyperFrames.
- Verdict: **convenient wrapper, not needed.** The same Kling/Seedance models are cheaper per clip through fal.ai or a direct API with
  a hard prepaid balance. Fine as a one-month Starter trial if the founder prefers a UI. Don't use Marketing Studio avatars (no Indian presenters confirmed).

**Kimi K3: not a video tool.** It exists. It is Moonshot AI's open-weight **LLM**, released 2026-07-16: ~2.8T params, 1M context,
vision *input*, ~$3/$15 per MTok (https://venturebeat.com/technology/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems,
https://en.wikipedia.org/wiki/Kimi_(AI)). It cannot generate video or voice. At most it could write scripts, which Claude already does. **Irrelevant to this pipeline.**

**`superpowers@ai-video-generation` (skills.sh):** treat as **suspect**. The same 86-skill "superpowers" bundle is mirrored under many
unrelated orgs (101-skills, magentosh, skills-shell, styleof...). Counts disagree wildly for the same skill (10 vs 194K vs 1M).
It is a thin wrapper that routes generation through the third-party **inference.sh** CLI. Socket flags one alert (gptSecurity).
Nothing it offers is beyond calling fal/Kling directly. Don't install.

**Other B-roll and voice (Nov 2026, per second of output):**
- fal.ai: Kling 3.0 Std ~$0.084/s (no audio), Pro ~$0.112/s; Veo 3.1 Fast ~$0.10/s, Std $0.20–0.40/s; Seedance 2.0 Fast ~$0.24/s,
  2.5 ~$0.47/s (720p); Hailuo 2.3 Pro ~$0.49 per clip [U, old] (https://www.teamday.ai/blog/fal-ai-pricing-2026, https://www.genrates.com/).
  **Veo reportedly being removed from fal's catalogue, deprecation 2026-11-17 [U].** Use Gemini API/Vertex for Veo.
- Stock: Pexels "india exhibition" has **0 clearly Indian trade-fair clips**, only two generic trade-show timelapses (location unknown).
  Pixabay is likely similar [U, not checked]. Storyblocks (~$30/mo unlimited) and Envato (~$17/mo) [U, prices from memory] have more
  generic "trade show" footage, but Indian-specific clips are rare. Stock is good for generic hall timelapses, not for Indian specifics.
- Voice: **Sarvam Bulbul** (Indian company, Indian voices) at ₹3 per 1K chars (V3) or ₹2 per 1K (V4 Flash, launched Nov 2026)
  (https://www.sarvam.ai/api-pricing). Which voices are good **Indian-English** is unverified. ElevenLabs Starter ~$6/mo, 30K credits; v3 ≈1 credit/char [U].
  Azure en-IN neural ~$15/M chars (section 5). Kokoro (current, local, free) has **no en-IN voice** that I know of [U, check `VOICES.md`].

| Tool | Use for us | Cost | API / agent-friendly | Verdict |
|---|---|---|---|---|
| Kling 3.0 via fal.ai | Text-free B-roll: crowds, stalls, card diary | ~$0.42 per 5s clip | REST API, prepaid cap | **Use** (default B-roll) |
| Veo 3.1 Fast (Gemini API) | B-roll when Kling looks off | ~$0.50–1 per 5s | API | Backup |
| Seedance 2.5 | Most realistic human motion | ~$1.20–2.40 per 5s | API (fal/BytePlus) | Only for hero shots |
| Higgsfield | Same models, one UI + official skills | $19–59/mo, credits expire | CLI + skills, no spend cap | Optional 1-month trial |
| Kimi K3 | — (LLM) | — | — | Irrelevant |
| superpowers ai-video-gen | — | — | Via inference.sh | Skip (suspect) |
| Pexels / Pixabay | Generic hall timelapses | Free | Pexels API | Use for filler |
| Storyblocks / Envato | Bulk generic stock | ~$17–30/mo [U] | Web | Skip unless volume grows |
| Sarvam Bulbul | Indian-voice VO | ~₹3 per 1K chars | REST API | **A/B test** |
| ElevenLabs | Expressive VO | ~$6/mo | API | A/B test |
| Azure en-IN / Kokoro | Current or cheap VO | ~$15/M chars / free | API / local | Baseline in the A/B |

**Recommended zero-filming stack**
1. **Phone screen recordings** of call.cards (scan → card → lead) as the core of every ad. This is the product, and real UI is the proof.
2. **HyperFrames** for all text, captions, UI callouts and the compositing. Unchanged.
3. **Kling 3.0 via fal.ai** for 1–3 text-free B-roll inserts per ad. Generate a still first (cheap) and animate the one you like (image-to-video).
   Prompt for wide, shallow-depth-of-field, no legible signage. Put a $15 prepaid cap on the account.
4. **Voice:** one 20-minute blind A/B on the same hook: Kokoro (current) vs Sarvam Bulbul vs Azure en-IN. Keep the winner, which is probably Sarvam or Azure for an Indian accent.
5. Not filming, but worth knowing: IITF at Bharat Mandapam usually runs ~14–27 Nov [U for 2026]. One visit with a phone yields real Indian expo
   B-roll that AI can't match. That's a choice for the founder, not part of this stack.

**Rough cost, first 4 ads (15–30s):** ~10 B-roll clips needed, assume 2× rerolls = 20 × 5s on Kling ≈ **$8–9**, plus ~10 stills ≈ $1.
VO ≈ 4 × 500 chars: Sarvam < ₹10, Azure free tier likely covers it. Stock: $0. **Total ≈ $10–15 (₹900–1,300).** With a Higgsfield
Starter month instead: $19. Time, not money, is the real cost: ~1 session per ad once the B-roll prompts are templated.
