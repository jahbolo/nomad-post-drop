# Reel pack: Power cut. Will my water pump still work? (water-pump)

Pipeline #9. Built silent by the Mon/Thu production task on 31.12.2026. Nothing was voiced, posted, scheduled or boosted, and no ElevenLabs credits were used.

Files (repo drafts/water-pump/):
- v2/water-pump-novoice-v2.mp4: the version for review. 35.0 s, 1080 x 1920, 60 fps, H.264 CRF 10, silent, 3.5 MB.
- v2/water-pump-cover-v2.png: the cover.
- v1/water-pump-novoice-v1.mp4 (30 fps, CRF 12) and v1/water-pump-cover-v1.png: v1, kept unchanged.
- water-pump-v1-vs-v2.png: key frames at 0.0, 4.6, 12.0 and 21.5 s (top row v1, bottom row v2).
- sheet-v1.png (v1 stills) and sheet-v2.png (v2, one frame every 0.5 s).
- v1/reel.html and v2/reel.html: the source (SVG page with render(t)). shoot.py renders it with Playwright and /usr/bin/google-chrome. Cal Sans UI comes from npm @calcom/cal-sans-ui 1.3.0 (checksums match the package), and document.fonts was checked loaded before every render.

## Gate 1 (sent 31.12.2026, about 05:47)
- Question: "How long will the battery keep my house on in a power cut, and what can I run on it?" (customer-questions.md, 10.12.2026). #8 covered big appliances at once. This reel covers the booster pump that many Mauritian homes rely on for water pressure.
- Key message: a battery runs your water pump in a power cut if the pump is wired to the battery circuit. The pump draws power only while water runs, so it costs a couple of hours of battery, not the night.
- Format: explainer in the AC-reel pattern (a "can I run X" question, then numbers case by case), light ground. #7 off-grid (dark) was the last reel posted (29 Dec).
- Why not #2, #3, #5, #6: still blocked (CEB approval time; current battery rule; panel count per system; whether the export tariff is still current). The warranty-years and apartment-ACs topics also need Javed's facts.

## Pass 1: team review before building
- **Strategy.**
  - Hook: the question is on screen from frame 0 over the house drawing. CEB goes OFF at 1.0 s and the chips flip, with PUMP OFF.
  - Answer by 8 s: "Yes, if it is on the battery circuit." lands at 3.6 s, and the pump starts at 4.2 s.
  - Links: follows #8 (what can I run at once) and the battery runtime reel (how long). Leads into any later "what do you wire to the battery" or bigger-system topic.
- **Research and fact check.**
  - Solis S6-EH1P(3-10)K-L-PLUS datasheet (claude/datasheet-facts-2026-12-10.md): back-up rated 5 kW on the 5K; overload 2x rated for 10 s.
  - BSM48200 datasheet: 10.24 kWh, 90% usable (9.216 kWh).
  - Essentials 390 W and 8% losses: approved by Javed on 13.12.2026 (AC reel).
  - Pump 1,100 W: typical 1 hp (0.75 kW) domestic booster pump rating plate, electrical input taken at the upper end. Not from our datasheets: [CHECK].
- **Engineering (rounded down, conservative).**
  - At once: 390 + 1,100 = 1,490 W, under the 5,000 W limit, so it fits.
  - Pump start-up surge: about 3 to 5 times running for under a second, so roughly 3,300 to 5,500 W plus essentials. That is inside the 5K's 2x overload for 10 s (10,000 W). Not on screen.
  - Delivered energy: 10.24 x 0.90 x 0.92 = 8.48 kWh.
  - Essentials only: 8.48 / 0.39 = 21.7 h, shown as "about 20 h" (same as the battery reel).
  - Plus 1 h of pumping: (8.48 - 1.1) / 0.39 = 18.9 h, shown as "about 18 h".
  - Plus 2 h of pumping: (8.48 - 2.2) / 0.39 = 16.1 h, shown as "about 16 h".
  - Hours of pumping are an example (a booster pump runs only while taps are open). Labelled on screen.
- **Script.** Short lines, plain English, "CEB" never "grid", one call to action, and the voice ends on the tagline.
- **Storyboard.**

| Time | Scene |
| --- | --- |
| 0 to 3.6 s | Hook: "Power cut. Will my water pump still work?" The house is drawn, with a roof tank, a ground booster pump, the inverter and the battery. CEB flows in, then at 1.0 s the chips flip to CEB OFF / BATTERY ON, and the battery flow lights the house. PUMP OFF |
| 3.6 to 7.8 s | "Yes, if it is on the battery circuit." The back-up circuit to the pump draws in (BACK-UP CIRCUIT TO THE PUMP), the impeller spins, water flows up the pipe and the tank level rises. PUMP ON chip pops |
| 7.8 to 14.6 s | "Pump plus essentials: the watts add up." The meter (0 to 6,000 W, limit 5,000 W with the node). Essentials 390 W, then the water pump 1,100 W. The total counts to 1,490 W. "Well under 5,000 W. It all runs." FITS chip |
| 14.6 to 24.4 s | "A 10 kWh battery: about 9 kWh to use." A battery fills to 90% with a hatched reserve. "The pump only runs when water is used." Hour bars: essentials only about 20 h, plus 1 hour of pumping about 18 h, plus 2 hours about 16 h |
| 24.4 to 28.8 s | "Tell us what must keep running." The inverter branches to three back-up circuits (fridge and lights; fans, TV, Wi-Fi; water pump). "We wire it to the battery, and size the system for it." |
| 28.8 to 35.0 s | End card (Javed's 24 Dec version): black rises, the tagline artwork, the large centred wordmark, a rule and WHATSAPP +230 5500 9652. Held 6 s |

- **Art direction and compliance.** Light ground, Cal Sans UI only, the four colours, gold only on the node point (on the 5,000 W limit), and master wordmarks. Example label in the top label and the fine print. No prices, no grant, no warranty claims; "about" on every runtime.

## Issue list

v1 review (stills at each transition and every 2 s, plus the cover):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 4.2-7.8 s | Art | BACK-UP CIRCUIT label sat on the ground line and the cable | Label moved under the cable ("BACK-UP CIRCUIT TO THE PUMP"), chips moved down 48 px | High | Fixed |
| V1-02 | 0.0 s | Strategy | Frame 0 showed only part of the drawing (weak first frame and thumbnail) | House fully drawn from frame 0; only the flows animate | High | Fixed |
| V1-03 | 24.4-28.8 s | Script | Last scene repeated scene 2 ("Pump on the back-up circuit.") | "Tell us what must keep running." then "We wire it to the battery, and size the system for it." | Medium | Fixed |
| V1-04 | 4.2-7.8 s | Motion, QA | Water only shown as dashes; the result was not visible | Roof tank level rises while the pump runs | Medium | Fixed |
| V1-05 | 1.0, 4.2 s | Motion | Chips changed state with no motion | Chips pop (small overshoot) on each change | Low | Fixed |
| V1-06 | cover | Art | Small house, empty lower half | House moved down to fill the frame under the question | Medium | Fixed |
| V1-07 | 0-1.0 s | Motion | CEB line faded in after the start | CEB line on from frame 0, cut at 1.0 s | Low | Fixed |

v2 review (one frame every 0.5 s and at every transition, re-rendered once):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V2-01 | 18.6-22.8 s | QA, Engineering | Hour values counted up ("0 h", "17 h") before "about", which could read as exact | Value fades in as "about 20 h" once the bar has grown | Medium | Fixed |
| V2-02 | 14.6-15.0 s | Motion | Near-empty frame before the battery drew in | Battery starts 0.4 s earlier, overlapping the meter's exit | Medium | Fixed |
| V2-03 | 7.9-8.3 s | Motion, QA | Near-empty meter, then "0 W" shown before any load | First load at 8.0 s; total appears with it | Medium | Fixed |
| V2-04 | cover | Art | House at 1.07 scale broke the 940 px right margin | Cover house kept at 1.0 scale | Medium | Fixed |
| V2-05 | 3.6-7.8 s | Art | Lower third (y 1420 to 1580) empty in the house scenes | Accepted: it keeps the drawing calm; the bottom 340 px is the safe zone anyway | Low | Open, accepted |
| V2-06 | 28.8-29.3 s | Motion | Half a second of plain black before the artwork | Intentional pause, as on #4, #7 and #8 | Low | Open, accepted |
| V2-07 | all | Motion | No motion blur | 60 fps line art stays crisp | Low | Open by choice |
| V2-08 | 9.8-24 s | Engineering | Pump 1,100 W is a typical rating plate value, not ours | Javed to confirm or give his figure; fine print says "Check yours" | Medium | Open, Javed to confirm |
| V2-09 | 18.4-24 s | Engineering | 1 and 2 hours of pumping are examples | Labelled; Javed to say if another example fits Mauritian homes better | Low | Open, Javed to confirm |

## Numbers and claims on screen (for Javed's approval)

| On screen | Working | Source | Status |
| --- | --- | --- | --- |
| Example 5 kW system; LIMIT 5,000 W | Solis 5K back-up rated 5 kW | Solis datasheet; approved as shown in #8 (28 Dec) | [CHECK] |
| Essentials 390 W | fridge 100 + lights 70 + 2 fans 120 + TV 80 + Wi-Fi 20 | Load table approved 13.12.2026 | Approved before |
| Water pump, booster pump 1 hp: 1,100 W | 0.75 kW pump, input at the upper end | Typical rating plate | [CHECK] new |
| 1,490 W, FITS | 390 + 1,100 | Arithmetic | [CHECK] |
| A 10 kWh battery: about 9 kWh to use | 10.24 x 0.90 = 9.2 kWh | BSM48200 datasheet; approved 10 Dec | Approved before |
| Essentials only: about 20 h | 8.48 / 0.39 = 21.7 h | 8% losses approved 13 Dec | Approved before |
| Plus 1 hour of pumping: about 18 h | (8.48 - 1.1) / 0.39 = 18.9 h | Arithmetic | [CHECK] |
| Plus 2 hours of pumping: about 16 h | (8.48 - 2.2) / 0.39 = 16.1 h | Arithmetic | [CHECK] |
| Yes, if it is on the battery circuit / We wire it to the battery, and size the system for it | Back-up circuits are chosen with the client | Engineering | [CHECK] wording |
| Fine print: "Example. Back-up circuits only. Pump: typical 1 hp rating plate. Check yours." / "Example. Power cut at night, 8% losses counted. The pump only draws power while water runs." | | Compliance | n/a |

## Voiceover cue sheet (draft lines, Javed Real Voice, eleven_v4, never [softly])

| Cue | In | Out | Line | Chars | Land on |
| --- | --- | --- | --- | --- | --- |
| VO1 | 0.3 | 3.2 | Power cut. Will your water pump still work? | 43 | "Power cut" with the chip flip at 1.0 |
| VO2 | 3.8 | 7.4 | Yes, if we wire it to the battery circuit. | 42 | "wire" with the circuit drawing; "battery" as the pump starts at 4.2 |
| VO3 | 8.0 | 14.2 | Fridge, lights and fans, plus the pump: about 1,500 watts. Well under the 5,000 limit. | 86 | "pump" with its row at 9.8; "5,000" with FITS at 11.6 |
| VO4 | 14.8 | 17.8 | A 10 kilowatt hour battery gives you about 9 to use. | 52 | "about 9" as the fill completes |
| VO5 | 18.4 | 24.0 | The pump only runs when water is used. An hour of pumping costs about two hours of battery. | 92 | "two hours" as the 18 h bar lands at 21.0 |
| VO6 | 24.6 | 28.4 | Tell us what must keep running, and we size the system for it. | 63 | "keep running" with the water pump branch |
| VO7 | 29.2 | 34.6 | Send us a photo of your CEB bill on WhatsApp. Capture the sun. Put it to work. | 79 | ends on the tagline as the wordmark settles |

- Total: about 457 characters.
- ElevenLabs credits: one take of the whole script is about 460 credits on eleven_v4 (about 40,500 were left after #8 on 28 Dec; check usage first).
- Cuts: snap to the real pauses in the take (drafts/mixvo.py), never to word timings alone (24 Dec lesson).
- Music direction: calm, minimal bed at about 85 BPM (felt piano or warm pad, light pulse), about 8 dB under the voice. A soft low hum as the pump starts at 4.2 s, a soft tick on each meter row and hour bar. Lift at 24.4 s, resolve on the end card. Loudness about -14 LUFS.

## Captions (Facebook, Instagram, TikTok; English)

Facebook and Instagram:
In a power cut, a battery can keep your water pump running, as long as the pump is on the battery circuit.
A typical 1 hp booster pump draws about 1,100 W, so with the fridge, lights, fans and TV it is still well under the 5,000 W a 5 kW system gives at once. The pump only draws power while water runs, so an hour of pumping costs about two hours of battery. Example figures; check the plate on your own pump.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652. Tell us what must keep running in a power cut and we size the system for it.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #PowerCut

TikTok:
Power cut: will your water pump still work? Yes, if it is on the battery circuit. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #PowerCut

Suggested slot: #8 was suggested for Tue 5 Jan but was already posted on 28 Dec, so Tue 5 Jan 2027 18:30 is free for this reel. Set the boost (USD 3 a day for 3 days, Mauritius 25+, WhatsApp) at the same time as scheduling, with Javed's OK.

## Pre-publish check
- One message, one fact (the pump fits and costs about 2 hours of battery an hour), one action (the CEB bill on WhatsApp): yes.
- Every number real and checkable: approved figures plus the pump watts and the two pumping cases marked [CHECK].
- No prices, no grant line, no warranty claims; "about" on every runtime; example labels on screen: yes.
- Gold only on the node point at the limit: yes.
- Light ground by the reel alternation (C9): yes.
- "CEB" or "power cut", never "grid": yes. No competitor, no fear.
- Cal Sans UI rendered (fonts checked loaded): yes. No em dashes, no emoji.
- Relevance: a Mauritian homeowner would want to know this because a power cut also means no water pressure in many homes.
- Would an engineer sign it: yes, once the pump figure and the pumping examples are confirmed.

## Sign-offs
- **Strategy:** approved. "Can I run X" pattern on something the viewer owns, question on frame 0, answer at 3.6 s.
- **Engineering:** approved with conditions. Pump 1,100 W and the 1 h / 2 h pumping examples need Javed's check.
- **Script and on-screen text:** approved. Two-line headlines, each on screen 3 s or more.
- **Art direction:** approved. Brand rules met; end card per Javed's 24 Dec logo version.
- **Motion:** approved. Eased moves, values in sync, no empty frames at scene changes.
- **Compliance:** approved with conditions (numbers await Javed's approval).
- **QA:** approved. It reads with the sound off.
