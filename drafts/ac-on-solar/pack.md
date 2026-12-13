# Reel pack: Can I run my AC on solar? (ac-on-solar)

## v5 final (14.12.2026): approved by Javed, with the end card fix
Javed on v4: "Yes looks good. Make sure the final page has no delimitation between the logo and the rest. As in a different shade of black."
- Cause: the end card page was #010101 while the artwork's dark areas held a faint texture, and the browser rounded the soft fade at the band edges to pure black, so a slightly different black showed as a box around the tagline artwork (top edge under the logo, bottom edge above the CEB bill line).
- Fix (end card only, 29.0 to 35.0 s re-rendered; 0 to 29.0 s and the voice unchanged): end card background pure black #000000; a cleaned copy of the artwork, drafts/ac-on-solar/capture-the-sun-crop-clean.png, with near-black (level 12 and under) set to pure black and a smooth ramp to level 30, flare and tagline untouched (the master in drafts/assets/ is not changed); longer fade of the artwork into the page (in over 0.06 to 0.22 of the band, out over 0.62 to 0.96).
- Checked on the encoded video at 29.6, 31 and 33.5 s: the left margin is a single value (pure black) top to bottom; with brightness pushed, no band is visible. Before and after: end-card-v4-vs-v5.png.
- Files (drafts/ac-on-solar/v5/): ac-on-solar-voiced-v5.mp4 (final to post), ac-on-solar-voiced-v5-tiktok.mp4 (3.2 MB), ac-on-solar-novoice-v5.mp4, reel.html, mix.py. Same voice placement and loudness as v4 (-14.6 LUFS, peak -1.4 dBFS). Cover v3/ac-on-solar-cover-v3.png; captions: the v3 captions below.
- Status: Final approved (Javed, 14 Dec, subject to this fix). Posting Thu 17 Dec 18:30 still needs his go; the boost needs its own OK.
- For future reels: give end cards a pure black (#000000) background, use the cleaned artwork, and do not fade near-black art over a near-black (not pure) page.

## v4 voiced (13.12.2026): this is the version for final approval
Javed said "Yes, voice it first and then we decide" (13 Dec, after the weekly results). Voiced; nothing posted, scheduled or boosted.
- Voice: Javed Real Voice (X0maoJI9ThGYADts0E6N), eleven_v4, no tags, one take of the v3 cue sheet lines, 34.6 s. 226 credits (balance about 24,800 after).
- Each line cut at its real pause and placed on its cue, at least 0.18 s apart. Line 4 ("...and one AC: about 6 hours") sped up 8% (pitch kept) so "6 hours" ends at 17.3 s, before the screen moves to 2 ACs. Line 3 starts at 8.2 s, not earlier, because the picture is still daytime before that.
- Final placements (s): VO1 0.30, VO2 4.24, VO3 8.20, VO4 12.80, VO5 17.49, VO6 21.00, VO7 25.37, VO8 30.31, VO9 32.62 to 34.70 (tagline ends 0.3 s before the last frame).
- Mix: v3 sound-effects bed lowered 4 dB and ducked under the voice (sidechain); two-pass loudness, -14.6 LUFS integrated, peak -1.4 dBFS. No music.
- Picture: unchanged v3 (35.0 s, 1080 x 1920, 60 fps). Sync checked on frames at 16.6, 17.3, 17.8, 18.6, 19.0, 20.9, 23.4, 24.4, 25.4, 30.4 and 32.7 s.
- Files (repo drafts/ac-on-solar/v4/): ac-on-solar-voiced-v4.mp4 (final), ac-on-solar-voiced-v4-tiktok.mp4 (720 x 1280, 30 fps, 3.2 MB, under 3.8 MB), vo-take1.mp3 (raw take), mix.py and filter.txt (how it was placed and mixed). Cover: v3/ac-on-solar-cover-v3.png. Captions: the v3 captions below.
- Next: Javed's final approval and his go to post (target Thu 17 Dec 18:30), then his OK for a USD 3 a day boost.

## v3 (12.12.2026, after Javed's notes): this is the version for review
Javed's notes on v2: (1) the end card keeps "Send us a photo of your CEB bill." as usual, with no extra "Nomad Energy" line; only the voice must not finish on it (the voice ends on the tagline). (2) Show even more ACs and make it clear that a bigger or second battery is then needed.

What changed in v3:
- New scene 20.8 to 24.6 s: essentials + 3 ACs, 3,090 W, about 2 hours, then "Then CEB carries on." with the CEB ON chip.
- New scene 24.6 to 29.0 s: "More ACs? Add a bigger or second battery." The 10 kWh battery moves left and a dashed battery labelled BIGGER OR SECOND BATTERY slides in beside it. Sub line: "We size it to your ACs and your bill." No runtime figure is given for the bigger or second battery.
- 2 ACs scene shortened to 3.6 s. The separate call-to-action scene was dropped: the end card carries the CEB bill line.
- End card 29.0 to 35.0 s: tagline artwork, "Send us a photo of your CEB bill.", WHATSAPP +230 5500 9652, held 3.4 s after the number lands.
- Files: v3/ac-on-solar-sfx-v3.mp4 (with sound effects), v3/ac-on-solar-novoice-v3.mp4 (35.0 s, 60 fps, CRF 10, silent), v3/ac-on-solar-cover-v3.png (same cover as v2), ac-on-solar-v2-vs-v3.png. v1 and v2 kept (v2's end card was corrected the same way).

Sound effects (added 12.12.2026 on Javed's question): v3/ac-on-solar-sfx-v3.mp4 is the same picture with a sound-effects bed made in code (sfx.py, no ElevenLabs, no music, no voice). Soft click and air hiss when each AC switches on (0.7, 14.4, 17.5, 21.1 s), light ticks on chip flips and as each appliance switches on (rising pitch), a tick for every number the hours counter rolls through, short whooshes on scene changes, a soft tone as the hours land and as the second battery's "+" appears, and a low swell under the end card with a soft tone when the number lands. Mixed at about -19 LUFS, peak -1.5 dBFS; when the voice goes on, the effects drop well under it (voice at about -14 LUFS overall). Source wav: v3/sfx-v3.wav.

v3 numbers (all [CHECK], for Javed's approval):
- 10.24 kWh x 90% = 9.216 kWh usable; x 0.92 losses = 8.48 kWh delivered.
- Essentials 390 W; each AC 900 W night average.
- 1 AC: 1,290 W, 6.57 h, "about 6 hours". 2 ACs: 2,190 W, 3.87 h, "about 3 hours". 3 ACs: 3,090 W, 2.74 h, "about 2 hours" (rounded down; 2.5 would also be true).
- 3,090 W is inside the Solis 5K back-up rating (5 kW) and the BSM48200 standard discharge (100 A x 51.2 V = 5.1 kW). Stopped at 3 ACs: 4 ACs would be about 4 kW running, too close to the 5K limit with start-up surges (the 10K would be needed).
- "Bigger or second battery": no size or hours stated.

v3 review (issue list):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V3-01 | 33 s | Strategy | End card said "Nomad Energy" instead of the usual CEB bill line | "Send us a photo of your CEB bill." restored (v2 and v3) | High | Fixed |
| V3-02 | 24.6-29 s | Engineering, QA | First battery shown nearly empty next to a full new one; could read as "yours ran out, buy another" | Both batteries shown full: it compares capacity, not charge | Medium | Fixed |
| V3-03 | 17.2-17.5 s | QA | Load climbs to 2,190 W a moment before the hours roll from 6 to 3 | Reads as the change in motion | Low | Open, accepted |
| V3-04 | 24.6-29 s | Art | Second battery drawn dashed (an option, not a fitted part); no size shown | Intentional until Javed confirms sizes | Low | Open by design |

v3 voiceover cue sheet (Javed Real Voice, eleven_v4; the voice ends on the tagline, not on the CEB bill):

| Cue | In | Out | Line | Chars |
| --- | --- | --- | --- | --- |
| VO1 | 0.3 | 3.4 | Can solar run your AC? Short answer: yes. | 41 |
| VO2 | 4.0 | 7.7 | In the day, the panels run it, and charge the battery too. | 58 |
| VO3 | 8.3 | 11.9 | At night, the battery takes over. About 9 kilowatt hours you can use. | 69 |
| VO4 | 12.8 | 16.8 | Fridge, lights, fans, TV, and one AC: about 6 hours. | 52 |
| VO5 | 17.4 | 20.4 | Two ACs: about 3 hours. | 23 |
| VO6 | 21.0 | 24.3 | Three ACs: about 2 hours. Then CEB carries on. | 46 |
| VO7 | 24.9 | 28.6 | Want more? Then you need a bigger battery, or a second one. We size it with you. | 80 |
| VO8 | 30.5 | 32.4 | Send us your CEB bill on WhatsApp. | 34 |
| VO9 | 32.8 | 34.8 | Capture the sun. Put it to work. | 32 |

Total about 435 characters: about 450 credits for one take with a preview, about 900 for two.

v3 captions:
Facebook and Instagram:
Can solar run your AC? Yes.
In the day, the panels run the AC and charge the battery. At night, a 10 kWh battery gives about 9 kWh you can use: with the fridge, lights, fans, TV and Wi-Fi on, that is about 6 hours with one AC, about 3 hours with two and about 2 hours with three. Then CEB carries on.
Want more ACs on the battery for longer? Then you need a bigger battery or a second one. We size it to your ACs and your bill.
Example home, typical night use. Your hours depend on what you run.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652, and tell us how many ACs you run.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #SolarBattery

TikTok:
Can solar run your AC? By day the panels do. At night a 10 kWh battery gives about 6 hours with one AC, 3 with two, 2 with three. More ACs? You need a bigger or second battery. Example home. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #NomadEnergy

Sign-offs for v3: Strategy approved; Engineering approved with conditions (numbers above); Script approved; Art direction approved; Motion approved; Compliance approved with conditions (numbers; no size or price for the bigger or second battery); QA approved, reads with the sound off.

---

## v2 record (superseded by v3)

Status (v2): CEO review, 12.12.2026. Built silent by the scheduled production task. Nothing voiced, posted, scheduled or boosted, and no ElevenLabs credits used.
Pipeline: #1 in claude/content-pipeline.md. Built with the 1-battery case only; the 2-battery option stays out until Javed confirms it.

Files (repo jahbolo/nomad-post-drop, drafts/ac-on-solar/):
- v2/ac-on-solar-novoice-v2.mp4: 35.0 s, 1080 x 1920, 60 fps, H.264 CRF 10, silent
- v2/ac-on-solar-cover-v2.png
- ac-on-solar-v1-vs-v2.png: key frames at 1.5, 10.5, 17.5 and 26.5 s
- v1/ac-on-solar-novoice-v1.mp4 (30 fps) and v1/ac-on-solar-cover-v1.png, kept unchanged
- v1/reel.html, v2/reel.html (SVG page with render(t)) and shoot.py (Playwright, /usr/bin/google-chrome, Cal Sans UI checked with document.fonts before every render)

## Gate 1 (sent to Javed 12.12.2026)
- Question: Jean Pierre's comment on the battery reel ("make same simulation with aircon please") and Mauritius summer nights (claude/customer-questions.md, 10.12.2026).
- Key message: Yes. In the day the panels run your AC, and at night a 10 kWh battery keeps one AC plus the essentials going for about 6 hours. When the battery runs low, CEB carries on.
- Format: explainer. Ground: dark (the last posted reel, battery runtime, was light).

## Pass 1: team review before building
- Strategy: the hook "Can solar run your AC?" is on screen in under 0.5 s, the AC switches on at 0.7 s. It follows on from the battery reel (same battery, same load table, now with the AC as the question). Next in line: CEB approval (blocked on approval time).
- Research and fact check: BSM48200 datasheet (claude/datasheet-facts-2026-12-10.md, 10.12.2026), Solis S6-EH1P-L-PLUS datasheet (same file), battery reel load table (claude/reel-2026-12-15-battery-runtime-v2-review.md, approved in v4 on 10.12.2026).
- Engineering: see the numbers section below. All rounded down.
- Script: 7 scenes, short lines, "CEB" never "grid", one call to action (CEB bill photo), ends on the tagline artwork.
- Storyboard (s): 0 to 3.8 hook (house, sun, AC on) · 3.8 to 8.6 day (panels run the AC and charge the battery) · 8.6 to 13.4 night (battery takes over, about 9 kWh usable) · 13.4 to 18.8 essentials + 1 AC, about 6 hours · 18.8 to 23.8 essentials + 2 ACs, about 3 hours, then CEB carries on · 23.8 to 28.0 send a photo of your CEB bill, tell us how many ACs you run · 28.0 to 35.0 end card: "Capture the sun. Put it to work." artwork (x 0, y 540, width 1080), "Send us a photo of your CEB bill.", WHATSAPP +230 5500 9652, held about 4 s after the number lands. (End card line corrected 12.12.2026 on Javed's note: the end card keeps the CEB bill line as usual; only the voice ends on the tagline.)
- Art direction: charcoal ground, bone line drawing, steel for secondary lines, gold only on the node point (hours callout). Cal Sans UI only, master wordmark.
- Compliance: no prices, no grant, no warranty claims, "about" on every runtime, example label on screen, calm about CEB.

## Issue list

### v1 review (frame every 0.5 s and at every transition)

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 0-8.6 s | Art, QA | Panels-to-AC route drawn as a grey box around the left window; it read as a frame, not a flow | Short animated flow from the panel down to the AC unit, plus a moving flow line from the sun to the panels | High | Fixed |
| V1-02 | 0-3.8 s | Strategy | Hook mostly static, nothing to stop the scroll | AC pops on at 0.7 s with airflow, chips pop, the sun flow moves, headline slides in | High | Fixed |
| V1-03 | 0.6 s and 0-8.6 s | Compliance, Art | Sun drawn with rays (playbook: never sunbursts or rays) | Plain sun circle, no rays | High | Fixed in v2 second pass |
| V1-04 | 8.6-13.4 s | Engineering | Battery shows 9.2 kWh usable, but nothing on screen says what it means | Sub line "About 9 kWh you can use." and a scale-up on the battery | Medium | Fixed |
| V1-05 | 19-21 s | Motion | Hours jump 6, 5, 4, 3 with hard cuts | Rolling counter, eased, in sync with the load rising to 2,190 W | Medium | Fixed |
| V1-06 | 21.8-23.8 s | Engineering, QA | "Then CEB carries on" has no visual | CEB ON chip pops above the battery as it reaches its reserve | Medium | Fixed |
| V1-07 | 13.0-13.6 s | Motion | House and counter cross-fade as ghosts | House slides out first, the battery stays as a match cut, the bus then draws in | Medium | Fixed |
| V1-08 | all | Motion | Linear fades everywhere | Eased in and out (cubic), small overshoot on pops, staggered headline lines | Medium | Fixed |
| V1-09 | 23.8-28 s | Motion | Call to action static | Bill draws in, the photo travels to the phone, SENT label | Medium | Fixed |
| V1-10 | 0-1 s | Art | BATTERY chip shown OFF before the battery is in the scene, unclear | Battery chip appears with the battery at 4.1 s as BATTERY CHARGING | Low | Fixed |
| V1-11 | 0-8.6 s | Art | Airflow lines touch the top of the left window | Windows moved 20 px down | Low | Fixed in v2 second pass |
| V1-12 | 8.6-13.4 s | Art | Empty band between the chips and the bottom safe line | Kept: breathing room, safe zone | Low | Open, accepted |

### v2 review

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V2-01 | 19.25-19.5 s | Engineering, QA | For about 0.25 s the load reads 2,110 W while the hours still show 6 | Reads as the change in motion; the counter starts rolling at 19.5 s | Low | Open, accepted |
| V2-02 | 0.8-8.6 s | Art | The panel-to-AC flow is short (54 px) and crosses the roof slab | Readable at 60 fps as a moving dash; a longer route crowded the drawing | Low | Open, accepted |
| V2-03 | 9.0-9.5 s | Motion | Sun fades as it sets; no moon or sky change | Brand: four colours, no gradients; night shown by the clock, lit windows and SOLAR OFF | Low | Open by design |
| V2-04 | all | Motion | No motion blur | 60 fps, crisp vector art | Low | Open by choice |
| V2-05 | 28.0-28.4 s | Motion | Brief black frame with only the wordmark before the artwork | Intended pause before the end card | Low | Open, accepted |

No High or Medium issue is open.

## Numbers on screen and the calculation (for Javed's approval)
- Battery: Bluesun BSM48200, 10.24 kWh nominal. Shown as "10 KWH BATTERY".
- Usable: 10.24 x 0.90 = 9.216 kWh, shown as "9.2 KWH USABLE" and "About 9 kWh you can use." [CHECK] 90% from the BSM48200 datasheet (claude/datasheet-facts-2026-12-10.md). Nomad client documents use 80% (8.19 kWh); the battery reel v4 went out with 90%.
- Delivered to the house: 9.216 x 0.92 = 8.48 kWh. The 8% covers inverter and battery losses (Solis battery-to-AC about 93.8%, plus wiring). [CHECK]
- Essentials: fridge 100 W, lights 70 W, 2 fans 120 W, TV 80 W, Wi-Fi 20 W = 390 W. [CHECK] Same table as the battery reel.
- 1 AC: 12,000 BTU inverter AC at a 900 W night average. [CHECK]
- Essentials + 1 AC: 390 + 900 = 1,290 W. 8.48 / 1.29 = 6.57 h, shown as "about 6 hours".
- Essentials + 2 ACs: 390 + 1,800 = 2,190 W. 8.48 / 2.19 = 3.87 h, shown as "about 3 hours". The pipeline note said 4 h for 2 ACs; that figure left the essentials out (8.48 / 1.8 = 4.7 h). With the essentials on, 3 is the safe rounded-down figure.
- Inverter: Solis S6-EH1P5K-L-PLUS back-up rated 5 kW, 2 times rated for 10 s; battery discharge up to 5 kW / 112 A. A 2.19 kW running load plus AC soft-start is well inside it. BSM48200 standard discharge 100 A x 51.2 V = 5.1 kW. [CHECK]
- Day: "By day, the panels run the AC and charge the battery." True on a sunny day for a 5 kW or 10 kW system with a 900 W AC; no figure is shown. On cloudy days CEB makes up the gap (the 30.11.2026 cloudy-days post).
- "Then CEB carries on.": normal evening use with CEB present (hybrid inverter). This reel is not about power cuts; in a power cut only the back-up circuits run.
- Fine print on screen 14.2 to 23.8 s: "Example home, typical night use. Your hours depend on what you run."

## Voiceover cue sheet (draft lines, Javed Real Voice, eleven_v4, no [softly])

| Cue | In | Out | Line | Chars | Land on |
| --- | --- | --- | --- | --- | --- |
| VO1 | 0.3 | 3.4 | Can solar run your AC? Short answer: yes. | 41 | "AC" with the AC switching on at 0.7 |
| VO2 | 4.1 | 8.3 | In the day, the panels run it, and charge the battery at the same time. | 71 | "charge" with the battery line at 5.3 |
| VO3 | 9.0 | 13.0 | At night, the battery takes over. About 9 kilowatt hours you can use. | 69 | "9" with the sub line at 9.8 |
| VO4 | 14.0 | 18.5 | Fridge, lights, fans, TV, and one AC: about 6 hours. | 52 | "6 hours" as the counter lands at 16.5 |
| VO5 | 19.2 | 23.5 | Two ACs: about 3 hours. Then CEB simply carries on. | 51 | "3 hours" at 20.9; "CEB" with the chip at 21.4 |
| VO6 | 24.2 | 27.6 | Send a photo of your CEB bill, and tell us how many ACs you run. | 64 | "photo" with the phone fill at 25.1 |
| VO7 | 29.6 | 32.6 | Capture the sun. Put it to work. | 32 | with the number landing at 30.3 |

Total: 380 characters. Gaps of 0.4 to 1.0 s left between cues.

Music direction: calm, minimal bed at 80 to 90 BPM, felt piano or warm pad with a light pulse, no lyrics or drops. About 8 dB under the voice. Slight thinning at nightfall (8.6 s), a soft lift as the hours land (16.5 s), a gentle drop at the CEB line (21.4 s), resolving on the end card. Loudness about -14 LUFS.

## ElevenLabs credits needed
About 380 characters for one take of the whole script (about 1 credit per character on eleven_v4), so about 400 with a short preview, or about 800 for two takes. Check account usage first (on 10.12 the battery reel used 224 credits; the balance was low then).

## Captions (English, same on Facebook and Instagram; TikTok shorter)

Facebook and Instagram:
Can solar run your AC? Yes.
In the day, the panels run the AC and charge the battery. At night, a 10 kWh battery gives about 9 kWh you can use: with the fridge, lights, fans, TV, Wi-Fi and one AC on, that is about 6 hours. With two ACs, about 3 hours. When the battery runs low, CEB carries on.
Example home, typical night use. Your hours depend on what you run.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652, and tell us how many ACs you run.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #SolarBattery

TikTok:
Can solar run your AC? By day the panels do. At night a 10 kWh battery runs one AC plus the essentials for about 6 hours. Example home. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #NomadEnergy

Suggested posting: Tuesday or Thursday at 18:30 Mauritius time (Facebook, Instagram), TikTok 19:00 to 20:00.

## Department sign-off
- Strategy: approved. Question and answer in the first 3 s; follows the battery reel and Jean Pierre's comment.
- Engineering: approved with conditions. 90% usable, 8% losses, 390 W essentials, 900 W AC average and the 2-AC figure (3 h, not the pipeline's 4 h) need Javed's OK.
- Script and on-screen text: approved. Short lines, each on screen at least twice its reading time, "CEB" not "grid", one call to action.
- Art direction: approved. Cal Sans UI only, four colours, master wordmark, gold only on the node, safe zones kept (top 250, bottom 340, right 140).
- Motion: approved. Eased moves, match cut on the battery, rolling counter, sequenced end card.
- Compliance: approved with conditions. No prices, grant or warranty; "about" on every runtime; example label on screen; calm about CEB. Numbers await Javed.
- QA: approved. Reads with the sound off.

## Pre-publish check
- [x] One message, one action (CEB bill on WhatsApp) · [x] numbers traceable, awaiting Javed · [x] no prices · [x] gold only on the node · [x] dark ground (alternation) · [x] node calls out one fact (hours) · [x] no rays, gradients in art, exclamation marks, emoji, em dashes · [x] master wordmark · [x] CEB, never grid · [x] no competitor, no fear · [x] drawn art, no stock · [x] Cal Sans UI rendered · [x] relevance: a Mauritian homeowner wants to know whether solar can carry their AC on summer nights · [x] an engineer would sign it once the [CHECK] items are confirmed
