# Reel pack: In a power cut, what can I run at the same time? (power-at-once)

Pipeline #8. Built silent by the Mon/Thu production task on 28.12.2026. Nothing was voiced, posted, scheduled or boosted, and no ElevenLabs credits were used.

Files (repo drafts/power-at-once/):
- v2/power-at-once-novoice-v2.mp4: the version for review. 35.0 s, 1080 x 1920, 60 fps, H.264 CRF 10, silent.
- v2/power-at-once-cover-v2.png: the cover.
- v1/power-at-once-novoice-v1.mp4 (30 fps, CRF 12) and v1/power-at-once-cover-v1.png: v1, kept unchanged.
- power-at-once-v1-vs-v2.png: key frames at 0.0, 15.0, 19.0 and 26.5 s (top row v1, bottom row v2).
- sheet-v1.png (v1 stills) and sheet-v2.png (v2, one frame every 0.5 s).
- v1/reel.html and v2/reel.html: the source (SVG page with render(t)). shoot.py renders it with Playwright and /usr/bin/google-chrome. Cal Sans UI comes from npm @calcom/cal-sans-ui 1.3.0, and document.fonts was checked loaded before every render.

## Gate 1 (sent 28.12.2026, 05:4x)
- Question: "How long will the battery keep my house on in a power cut, and what can I run on it?" (customer-questions.md, 10.12.2026). The battery reel answered "how long". This reel answers "what at once". Timely after the 27 Dec Wooton sub-station power cut.
- Key message: the battery sets how long you run, and the inverter sets how much you can run at once (up to 5,000 W on a 5 kW system). So run big heaters one at a time.
- Format: explainer in the AC-reel pattern (a "can I run X" question, then numbers case by case), on a light ground. #7 off-grid (dark) posts Tue 29 Dec before this one, so light keeps the feed alternating. Flip to dark if #7 moves.
- Why not #2, #3, #5, #6: still blocked (CEB approval time; current battery rule; panel size from the PI; export tariff). The warranty-years and apartment-ACs topics also need Javed's facts.

## Pass 1: team review before building
- **Strategy.**
  - Hook: the question is on screen from frame 0, with CEB going OFF and the battery coming ON at 1.0 s.
  - Answer by 8 s: "up to 5,000 W at once" lands at 3.7 s and the first load at 7.0 s.
  - Links: follows the battery runtime reel (how long) and the AC reel (which loads). It leads into any later "bigger system" or 10 kW topic.
- **Research and fact check.**
  - Solis S6-EH1P(3-10)K-L-PLUS datasheet (claude/datasheet-facts-2026-12-10.md): back-up output rated 5 kW on the 5K and 10 kW on the 10K; overload 2x rated for 10 s; battery max discharge 5 kW on the 5K.
  - BSM48200 datasheet: standard discharge 100 A, max 200 A, at 51.2 V.
  - Essentials load table, 390 W: approved by Javed on 13.12.2026 (AC reel).
  - AC, kettle and iron watts: typical appliance rating plates, not from our datasheets. All three are [CHECK].
- **Engineering (rounded conservative: appliance watts taken at the upper end).**
  - 5K back-up limit: 5,000 W. The battery's 5 kW discharge limit on the 5K matches it.
  - Essentials 390 W, plus 1 AC 1,100 W, plus kettle 2,200 W, comes to 3,690 W. That is under 5,000 W, so it fits.
  - Add the iron (2,000 W): 5,690 W, over 5,000 W, so it is too much.
  - Kettle off, iron on: 390 + 1,100 + 2,000 = 3,490 W, which fits.
  - Start-up surges (AC compressor, fridge) are covered by the 2x for 10 s overload. Not on screen.
  - No 10 kW figure on screen. With one BSM48200, the standard discharge is 100 A x 51.2 V = about 5.1 kW, so a 10K at night may be held near 5 kW by a single battery. The screen says only "Want more on at once? We size the system for it." Javed to confirm, or give the 10K plus battery figure if he wants it shown.
  - No runtime on screen, so no "about" figure is needed. The battery drains in the last scene to show "how long", with no number.
- **Script.** Short lines, plain English, "CEB" never "grid", one call to action, and the voice ends on the tagline.
- **Storyboard.**

| Time | Scene |
| --- | --- |
| 0 to 3.6 s | Hook: "Power cut. What can I run at the same time?" The house draws in. The CEB line runs, then at 1.0 s chips flip to CEB OFF / BATTERY ON and energy flows battery > inverter > house. Windows stay lit |
| 3.6 to 7.0 s | "A 5 kW system: up to 5,000 W at once." A horizontal meter (0 to 6,000 W), the limit line drops in at 5,000 W, and the node lands on it |
| 7.0 to 14.4 s | "Fridge, AC, kettle: the watts add up." Rows slide in (essentials 390 W, AC 1,100 W, kettle 2,200 W). The total counts up in sync with the meter fill: 390, 1,490, 3,690 W |
| 14.4 to 17.4 s | "Under 5,000 W: all of it runs." A FITS chip pops in |
| 17.4 to 20.4 s | "Add the iron: too much at once." The iron row comes in, the total reaches 5,690 W, the part past the limit is hatched, and the chip changes to TOO MUCH |
| 20.4 to 23.4 s | "Kettle, then iron. One at a time." The kettle row dims, the total falls to 3,490 W, the hatch retracts, and the chip goes back to FITS |
| 23.4 to 28.8 s | "Battery: how long. Inverter: how much at once." A battery drains (HOW LONG, Battery, kWh) and an inverter gauge swings (HOW MUCH AT ONCE, Inverter, kW). "Want more on at once? We size the system for it." |
| 28.8 to 35.0 s | End card: black rises, the tagline artwork, the large centred wordmark, a rule and WHATSAPP +230 5500 9652. Held 6 s |

- **Art direction and compliance.** Light ground, Cal Sans UI only, the four colours, gold only on the node point (on the 5,000 W limit), and master wordmarks. The end card follows Javed's 24 Dec instruction on #4 and #7: no CEB bill line, emphasis on the logo. The standard's end card with "Send us a photo of your CEB bill." can be swapped back in one edit if Javed wants it. Example label in the top label and in the fine print.

## Issue list

v1 review (stills at each transition and every few seconds, plus the cover):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 8.6-23.6 s | Art, QA | The vertical meter's LIMIT / 5,000 W label ran into the essentials row; the "Wi-Fi" text and 390 W overlapped | Layout rebuilt: a horizontal meter under the total, limit label under the bar, rows below with values right-aligned at 940 | High | Fixed |
| V1-02 | 18.6-21 s | Art | TOO MUCH chip ran into the meter | Chip sits beside the total, clear of the meter | High | Fixed |
| V1-03 | 0.0 s | Strategy | Third hook line still faded on frame 0 (weak first frame) | Whole question fully on screen at frame 0 | Medium | Fixed |
| V1-04 | 3.6-8.6 s | Strategy, Motion | 5 s of an almost empty meter before the first load | Loads start at 7.0 s; the scene is retimed (total 35.0 s kept) | Medium | Fixed |
| V1-05 | 8.6-15.8 s | Script | "Switch things on." was generic | "Fridge, AC, kettle: the watts add up." | Medium | Fixed |
| V1-06 | 4.2-6 s (v2 first pass) | QA | "0 W" big total showed before anything was on | Total appears with the first load | Medium | Fixed |
| V1-07 | all | Art | Node and limit at x 905 to 941 broke the TikTok right margin (940) | Node now at x 797 | Medium | Fixed |
| V1-08 | 16-22 s | Motion | Chip changed state with no motion | Chip pops (small overshoot) on each change | Low | Fixed |
| V1-09 | cover | Strategy, Art | Overlaps and an empty lower half | Cover rebuilt on the horizontal meter: "Power cut. What can I run at once?" with the node on the limit | Medium | Fixed |

v2 review (one frame every 0.5 s and at every transition, re-rendered twice):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V2-01 | 3.4-3.9 s | Motion | Near-empty frames between the house and the meter | Meter fades in as the house leaves | Medium | Fixed |
| V2-02 | 23.2-23.7 s | Motion | Near-empty frames before the battery and inverter drew in | Drawings start 0.25 s earlier, overlapping the meter's exit | Medium | Fixed |
| V2-03 | the meter background was full steel on the first v2 render | Art | Opacity overwritten by the animation | fill-opacity used instead | High | Fixed |
| V2-04 | 3.6-7.0 s | Art | Lower half empty while the limit is introduced | Accepted: it keeps the eye on the one number; rows fill it from 7.0 s | Low | Open, accepted |
| V2-05 | 17.6-18.2 s | QA | The total passes 4,000 to 5,000 W with the chip still on FITS before it flips | Correct while counting (it is under 5,000 W) | Low | Open, accepted |
| V2-06 | 28.8-29.3 s | Motion | Half a second of plain black before the artwork | Intentional pause, as on #4 and #7 | Low | Open, accepted |
| V2-07 | all | Motion | No motion blur | 60 fps line art stays crisp | Low | Open by choice |
| V2-08 | 7-23 s | Engineering | AC, kettle and iron watts are typical rating plate values, not ours | Javed to confirm or give his own; fine print says "check yours" | Medium | Open, Javed to confirm |
| V2-09 | 23.4-28.8 s | Engineering | 10 kW capacity at night depends on the battery count | No 10 kW number shown; Javed to confirm the wording | Low | Open, Javed to confirm |

## Numbers and claims on screen (for Javed's approval)

| On screen | Working | Source | Status |
| --- | --- | --- | --- |
| A 5 kW system: up to 5,000 W at once | Solis 5K back-up rated 5 kW; the 5K's battery discharge limit is also 5 kW | Solis S6-EH1P-L-PLUS datasheet | [CHECK] |
| Essentials 390 W (fridge, lights, fans, TV, Wi-Fi) | fridge 100 + lights 70 + 2 fans 120 + TV 80 + Wi-Fi 20 | Load table approved 13.12.2026 | Approved before |
| Air conditioner, one unit running: 1,100 W | 12,000 BTU inverter AC, upper end of the typical cooling input | Typical rating plate | [CHECK] new |
| Kettle 2,200 W | Upper end of 1,800 to 2,200 W | Typical rating plate | [CHECK] new |
| Iron 2,000 W | Typical steam iron | Typical rating plate | [CHECK] new |
| 3,690 W, FITS | 390 + 1,100 + 2,200 | Arithmetic | [CHECK] |
| 5,690 W, TOO MUCH | 3,690 + 2,000 | Arithmetic | [CHECK] |
| 3,490 W, FITS (kettle, then iron) | 390 + 1,100 + 2,000 | Arithmetic | [CHECK] |
| Battery: how long. Inverter: how much at once. | General principle; no figures | Engineering | [CHECK] wording |
| Want more on at once? We size the system for it. | No 10 kW figure (single battery may limit a 10K at night) | BSM48200 datasheet, 100 A standard | [CHECK] wording |
| Example. Back-up circuits only. Watts from typical rating plates: check yours. | Fine print | Compliance | n/a |

## Voiceover cue sheet (draft lines, Javed Real Voice, eleven_v4, never [softly])

| Cue | In | Out | Line | Chars | Land on |
| --- | --- | --- | --- | --- | --- |
| VO1 | 0.3 | 3.3 | Power cut. What can you run at the same time? | 46 | "Power cut" with the chip flip at 1.0 |
| VO2 | 3.9 | 6.8 | A 5 kilowatt system gives up to 5,000 watts at once. | 52 | "5,000" as the node lands at 5.3 |
| VO3 | 7.2 | 13.6 | Fridge, lights, fans and TV. Then the AC. Then the kettle. The watts add up. | 76 | each item with its row at 7.0, 9.4 and 11.8 |
| VO4 | 14.4 | 16.8 | Still under 5,000. It all runs. | 31 | "runs" with the FITS chip |
| VO5 | 17.6 | 22.8 | Add the iron, and it's too much. So kettle, then iron. One at a time. | 69 | "too much" with the hatch at 18.4; "one at a time" at 21.4 |
| VO6 | 23.6 | 28.2 | The battery sets how long. The inverter sets how much at once. | 63 | "how long" with the drain; "how much" with the gauge |
| VO7 | 29.2 | 34.6 | Send us a photo of your CEB bill on WhatsApp. Capture the sun. Put it to work. | 79 | ends on the tagline while the wordmark settles |

- Total: about 416 characters.
- ElevenLabs credits: one take of the whole script is about 420 credits on eleven_v4 (about 45,000 were left on 24 Dec; check usage first).
- Cuts: snap to the real pauses in the take (drafts/mixvo.py), never to word timings alone (24 Dec lesson).
- Music direction: calm, minimal bed at about 85 BPM (felt piano or warm pad, light pulse), about 8 dB under the voice. A soft tick on each row and a low muted thud when the meter crosses the limit at 18.4 s. Lift at 23.4 s, resolve on the end card. Loudness about -14 LUFS.

## Captions (Facebook, Instagram, TikTok; English)

Facebook and Instagram:
In a power cut, the battery sets how long you run, and the inverter sets how much you can run at once.
On a 5 kW system that is up to 5,000 W at the same time. Fridge, lights, fans, TV, an AC and the kettle fit together. Add the iron as well and it is too much, so big heaters go one at a time. Example figures; check the watts on your own appliances.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652. Tell us what you want running in a power cut and we size the system for it.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #PowerCut

TikTok:
Power cut: what can you run at once? On a 5 kW system, up to 5,000 W. Kettle and iron, one at a time. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #PowerCut

Suggested slot: Thu 31 Dec 18:30 is empty, but New Year's Eve evening is a weak slot. Better: Tue 5 Jan 2027 18:30. Set the boost (USD 3 a day for 3 days, Mauritius 25+, WhatsApp) at the same time as scheduling, with Javed's OK.

## Pre-publish check
- One message, one fact (5,000 W at once), one action (the CEB bill on WhatsApp): yes.
- Every number real and checkable: the datasheet limit plus three appliance figures marked [CHECK].
- No prices, no grant line, no warranty claims, no runtime promises: yes.
- Gold only on the node point at the limit: yes.
- Light ground by the reel alternation (C9): yes.
- "CEB" or "power cut", never "grid": yes. Inverter brand Solis (not named on screen).
- No competitor, no fear: calm about CEB, the cut is just the setting.
- Cal Sans UI rendered (fonts checked loaded): yes. No em dashes, no emoji.
- Relevance: a Mauritian homeowner would want to know this because after the 27 Dec power cut they will ask whether the kettle, the AC and the iron can all run on a battery.
- Would an engineer sign it: yes, once the three appliance figures and the 10 kW wording are confirmed.

## Sign-offs
- **Strategy:** approved. "Can I run X" pattern, question on frame 0, answer by 4 s.
- **Engineering:** approved with conditions. AC, kettle and iron watts and the 10 kW wording need Javed's check.
- **Script and on-screen text:** approved. Two-line headlines, each on screen 2.6 s or more.
- **Art direction:** approved. Brand rules met; end card per Javed's 24 Dec logo version.
- **Motion:** approved. Eased moves, values animate in sync with the meter, no empty frames at the scene changes.
- **Compliance:** approved with conditions (numbers await Javed's approval).
- **QA:** approved. It reads with the sound off.
