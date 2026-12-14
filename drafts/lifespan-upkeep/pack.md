# Reel pack: How long does solar last, and what upkeep does it need? (lifespan-upkeep)

Pipeline #4. Built silent by the Mon/Thu production task on 14.12.2026. Nothing was voiced, posted, scheduled or boosted, and no ElevenLabs credits were used.

Files (repo drafts/lifespan-upkeep/):
- v2/lifespan-upkeep-novoice-v2.mp4: the version for review. 34.6 s, 1080 x 1920, 60 fps, H.264 CRF 10, silent.
- v2/lifespan-upkeep-cover-v2.png: the cover.
- v1/lifespan-upkeep-novoice-v1.mp4 and v1/lifespan-upkeep-cover-v1.png: v1, kept unchanged.
- lifespan-upkeep-v1-vs-v2.png: key frames at 1.5, 6.5, 11.0 and 26.5 s.
- sheet-v1.png: v1 stills.
- v1/reel.html and v2/reel.html: the source (SVG page with render(t)).
- shoot.py: renders frames with Playwright and Chrome. Cal Sans UI comes from npm @calcom/cal-sans-ui 1.3.0, and the fonts were checked loaded before every render.

## Gate 1 (sent 14.12.2026)
- Question: How long do panels, inverter and battery last, and what upkeep do they need? (customer-questions.md, 12 Dec, "many").
- Key message: the battery is rated for 6,000 cycles, which is 10 years or more of daily use, and the upkeep is light.
- Format: explainer, light ground. The AC reel (dark) posts on 17 Dec before this one, so light keeps the feed alternating. Flip to dark if the AC reel slips.

## Pass 1: team review before building
- **Strategy.**
  - Hook: the question is on screen from frame 1 (lesson from the 13 Dec results: viewers stay about 8 s).
  - Answer by 8 s: the 6,000-cycle counter lands at 6.0 s and "10 years or more" at 6.9 s.
  - Links: follows the battery runtime and AC reels (same battery). It leads into #2 (CEB approval) and the later cyclone and mounting reel.
- **Research and fact check.**
  - BSM48200 datasheet (claude/datasheet-facts-2026-12-10.md): more than 6,000 cycles at 0.2C, 25 °C, 80% DoD; design life 10 years+.
  - Fact sheet: LiFePO4 with CORNEX cells, 6,000 cycles at 80% depth.
  - Warranty wording C5 (playbook, confirmed 09.12.2026).
  - Monitoring app: SolisCloud (fact sheet).
- **Engineering.**
  - 6,000 cycles / 365 = 16.4 years of daily cycles.
  - The datasheet design life is 10 years+, so the screen shows the lower, conservative figure: "One cycle a day: 10 years or more."
  - No panel or inverter lifespan in years is given: there is no approved figure for our panels, and C5 rules out per-part warranty years.
  - The upkeep lines are general good practice, for Javed to confirm in his own words.
- **Script.** Short lines in plain English, one call to action (the CEB bill on WhatsApp), and the voice ends on the tagline.
- **Storyboard.**

| Time | Scene |
| --- | --- |
| 0 to 3.6 s | Hook: the house draws in; parts keyed 1 PANELS, 2 INVERTER, 3 BATTERY; energy flows panels > inverter > battery |
| 3.6 to 9.2 s | Battery: the counter climbs to 6,000 cycles; the node lands on it; the battery fills by DAY and drains by NIGHT |
| 9.2 to 14.0 s | Panels: "no moving parts"; a water line sweeps the dust hatch off |
| 14.0 to 18.8 s | Inverter: shade and moving air lines; the app's daily output curve draws in |
| 18.8 to 23.4 s | Once a year: a checklist ticks fixings, cables and connections; "The LiFePO4 battery has nothing to top up." |
| 23.4 to 28.4 s | Warranty: a table with the node on "1 year, Nomad"; the C5 line below it |
| 28.4 to 34.6 s | End card: black rises, then the tagline artwork, "Send us a photo of your CEB bill.", WHATSAPP, +230 5500 9652 |

- **Art direction and compliance.** Light ground, Cal Sans UI only, the four colours, gold only on the node point, master wordmarks. The end card is on pure black (#000000) with the cleaned artwork, as in AC v5.

## Issue list

v1 review (frames every 0.5 s and at each transition, plus the cover):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 0-3.6 s | Strategy, Motion | Hook drawing static; first frame had no question on it | House draws in line by line, keys pop in, energy flow moves; question on screen from frame 0 | High | Fixed |
| V1-02 | 28.4-28.9 s | Art, Motion | Light-to-black crossfade gave a flat grey frame | Wordmark wipes out, black rises from the bottom, then the artwork fades in | High | Fixed |
| V1-03 | 3.6-9.2 s | Engineering, QA | Battery flipped DAY/NIGHT every 0.55 s with linear jumps; read as erratic | One eased charge/use cycle every 2.2 s, DAY/NIGHT chip, level line | Medium | Fixed |
| V1-04 | 3.6-9.2 s | QA | "6,000" with no unit next to it; label too small to carry it | "cycles" under the number; label "RATED CYCLES, 80% DEPTH" | Medium | Fixed |
| V1-05 | 9.2-14 s | Motion, QA | Dust fade too faint to see; nothing showed rinsing | Visible dust hatch, a water line with drops sweeps it off, then "RINSED: FULL OUTPUT AGAIN" | Medium | Fixed |
| V1-06 | 14-18.8 s | Motion | Inverter scene static | Shade bar wipes in, air lines move up, app curve draws in | Medium | Fixed |
| V1-07 | 13.8-14.2 s, 18.8 s | Motion | Empty frames between scenes; hard crossfades | Scenes slide in and out with easing and overlap; headlines overlap | Medium | Fixed |
| V1-08 | 23.4-28.4 s | Art | Warranty table small, no point of focus; "warranty." alone on a third line | 36 px values, rules draw in, node on "1 year, Nomad", C5 line on 2 lines | Medium | Fixed |
| V1-09 | all | Motion | Linear fades everywhere | Cubic easing, staggered lines, underline on key words | Medium | Fixed |
| V1-10 | cover | Strategy, Art | Lower half empty, no hint of the answer | Drawing moved up; callout on the battery "BATTERY, RATED / 6,000 cycles" with the node | Medium | Fixed |
| V1-11 | 18.8-23.4 s | Motion | Ticks popped on in a single frame | Ticks draw on in sequence | Low | Fixed |

v2 review (same method, re-rendered twice):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V2-01 | 4.0-9.2 s | Art | "cycles" placed beside the number ran into the battery at 6,000 | Unit moved under the number | High | Fixed |
| V2-02 | 0.0 s | Strategy | First frame had only the wordmark (weak first frame and thumbnail) | Hook headline fully on screen at frame 0 | Medium | Fixed |
| V2-03 | 9.2, 14.0, 18.8 s | Motion | About 0.4 s of near-empty frames at scene changes | Next scene and headline start 0.15 s earlier; panel draws in faster | Medium | Fixed |
| V2-04 | 28.4 s | Motion | Warranty gone before the black wipe started | Warranty fades out under the wipe | Medium | Fixed |
| V2-05 | 3.4-3.7 s | Motion | House and the "0" counter overlap briefly as ghosts | Reads as a crossfade at speed | Low | Open, accepted |
| V2-06 | 14-18.8 s | Compliance, Art | App drawn as a schematic (curve and label, no numbers). The brand rules say no fake dashboards | Kept as a line drawing; can swap for a real SolisCloud screenshot once we have one from an install | Low | Open, Javed to choose |
| V2-07 | 18.8-23.4 s | Engineering | Yearly check items (fixings, cables, connections) are general practice | Javed to confirm wording, and whether Nomad offers the check (no price on screen either way) | Low | Open, Javed to confirm |
| V2-08 | all | Motion | No motion blur | 60 fps line art stays crisp | Low | Open by choice |

## Numbers and claims on screen (for Javed's approval)
- **"6,000 cycles", label "RATED CYCLES, 80% DEPTH"** [CHECK]: BSM48200 datasheet (more than 6,000, tested at 0.2C, 25 °C, 80% DoD) and the fact sheet (CORNEX cells). Shown as exactly 6,000, not "more than", to stay conservative.
- **"One cycle a day: 10 years or more."** [CHECK]: 6,000 / 365 = 16.4 years of daily full cycles, but the datasheet design life is "10 years+". The screen uses the lower of the two and does not claim 16 years.
- **Fine print:** "Battery datasheet rating, tested at 25 °C. Real life depends on use."
- **Warranty:** table rows PANELS, INVERTER and BATTERY say "Manufacturer"; WORKMANSHIP says "1 year, Nomad". The line below reads "Manufacturer warranties plus a 1-year Nomad workmanship warranty." (C5; no years per part).
- **Upkeep** [CHECK, Javed's wording]:
  - Panels: "no moving parts"; "Rinse off dust and salt with plain water."; "RINSED: FULL OUTPUT AGAIN".
  - Inverter: "shade and air"; "The SolisCloud app shows if anything is off."
  - Once a year: fixings (on the roof and the rails), cables (runs, clamps and glands), connections (board, isolators, battery).
  - Battery: "The LiFePO4 battery has nothing to top up."
- **Not shown:** prices, panel or inverter lifespan in years, warranty years per part, grant, any maintenance price or offer.

## Voiceover cue sheet (draft, Javed Real Voice, eleven_v4, no [softly]; the voice ends on the tagline)

| Cue | In | Out | Line | Chars | Land on |
| --- | --- | --- | --- | --- | --- |
| VO1 | 0.2 | 3.3 | How long does solar last, and what upkeep does it need? | 56 | "upkeep" with the underline at 0.8 |
| VO2 | 3.8 | 8.6 | The battery is rated for 6,000 cycles. One a day, that's 10 years or more. | 75 | "6,000" as the counter lands at 6.0 |
| VO3 | 9.4 | 13.6 | Panels have no moving parts. Rinse off dust and salt with plain water. | 70 | "rinse" with the water sweep at 10.6 |
| VO4 | 14.2 | 18.4 | Keep the inverter shaded, with air around it. The app shows if anything is off. | 79 | "app" as the phone slides in at 15.2 |
| VO5 | 19.0 | 23.0 | Once a year, have the fixings, cables and connections checked. | 62 | each item with its tick at 20.1, 20.7, 21.2 |
| VO6 | 23.6 | 27.9 | And it's covered by manufacturer warranties, plus our 1-year workmanship warranty. | 82 | "1-year" with the node at 25.0 |
| VO7 | 29.0 | 31.4 | Send us your CEB bill on WhatsApp. | 34 | the number comes in at 30.6, settled at 31.1 |
| VO8 | 32.0 | 34.3 | Capture the sun. Put it to work. | 32 | ends 0.3 s before the last frame |

Gaps of 0.5 s or more are left between lines for music. The total is about 490 characters.

**Music direction**
- Calm, minimal bed at 80 to 90 BPM (soft felt piano or a warm pad, light pulse), no lyrics, about 8 dB under the voice.
- A small lift as the counter lands (6.0 s), light ticks with the checklist, and it resolves on the end card.
- Optional code-made sound effects as on the AC reel: draw-on ticks, a water hiss at the rinse, a soft tone on the node.

**ElevenLabs credits**
- One take of the whole script is about 490 characters, so about 500 credits.
- A preview plus a retake would be about 1,000.
- The balance was about 24,800 after the AC reel voice (13 Dec), so this is covered. Check usage before generating.

## Captions (English; the caption ends with the tagline)

Facebook and Instagram:
How long does solar last, and what upkeep does it need?
The battery is rated for 6,000 cycles at 80% depth. One cycle a day, that is 10 years or more. Panels have no moving parts: rinse off dust and salt with plain water. Keep the inverter shaded with air around it, and the SolisCloud app shows if anything is off. Once a year, have the fixings, cables and connections checked.
Every system comes with manufacturer warranties plus a 1-year Nomad workmanship warranty.
Battery figure from the manufacturer's datasheet. Real life depends on use.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #SolarBattery

TikTok:
How long does solar last? The battery is rated for 6,000 cycles, 10 years or more at one a day. Upkeep: rinse the panels, keep the inverter shaded, check the app, a check once a year. Manufacturer warranties plus a 1-year Nomad workmanship warranty. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #NomadEnergy

Suggested posting: Tue 22 Dec 2026, 18:30 (the next reel slot after the AC reel on Thu 17 Dec). Facebook, Instagram and TikTok, only on Javed's go.

## Pre-publish check
- One message and one action: yes.
- Numbers traceable and approved: no, waiting on Javed's [CHECK].
- No prices: yes.
- Gold only on the node: yes.
- Reel alternation: yes (light after the dark AC reel).
- "CEB", never "grid": yes.
- Warranty only in the C5 wording: yes.
- No competitor and no fear: yes.
- Cal Sans UI rendered: yes.
- Relevance test passed ("a Mauritian homeowner would want to know this because it is the top 'wish I knew' question before buying"): yes.
- Would an engineer sign it? Yes, once the upkeep wording is confirmed.

## Sign-offs
- **Strategy:** approved. Question on screen from frame 0, number answer by 6 s.
- **Engineering:** approved with conditions. The 6,000-cycle and 10-year figures and the upkeep wording are for Javed to confirm.
- **Script and on-screen text:** approved. Short lines, each on screen 3 s or more, one call to action.
- **Art direction:** approved. Light ground, four colours, gold only at the node, safe zones kept (nothing above 250 px or below 1,580 px; text and drawings end before x 940 except the full-width rules).
- **Motion:** approved. Eased throughout, overlapping transitions, end card held 3.5 s after the number settles.
- **Compliance:** approved with conditions. No prices or grant, warranty in C5 wording, numbers await Javed, app drawing open (V2-06).
- **QA:** approved. It reads with the sound off.
