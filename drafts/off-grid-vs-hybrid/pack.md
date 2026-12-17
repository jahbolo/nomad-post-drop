# Reel pack: Can I have no CEB bill at all? (off-grid-vs-hybrid)

Pipeline "Possible" item (off-grid vs hybrid). Built silent by the Mon/Thu production task on 17.12.2026. Nothing was voiced, posted, scheduled or boosted, and no ElevenLabs credits were used.

Why this one: #4 (lifespan) was the only video waiting for review, so one more was due. The others are blocked:
- #2 needs the current CEB approval time.
- #3 needs the current battery rule.
- #5 needs the real panel size from the PI.
- #6 needs the export tariff.

Files (repo drafts/off-grid-vs-hybrid/):
- v2/off-grid-vs-hybrid-novoice-v2.mp4: the version for review. 35.2 s, 1080 x 1920, 60 fps, H.264 CRF 10, silent.
- v2/off-grid-vs-hybrid-cover-v2.png: the cover.
- v1/off-grid-vs-hybrid-novoice-v1.mp4 and v1/off-grid-vs-hybrid-cover-v1.png: v1, kept unchanged.
- off-grid-vs-hybrid-v1-vs-v2.png: key frames at 0.0, 10.0, 19.5 and 27.0 s (v1 on top, v2 below).
- sheet-v1.png and sheet-v2.png: stills every 0.5 s.
- v1/reel.html and v2/reel.html: the source (SVG page with render(t)).
- shoot.py: renders with Playwright and Chrome. Cal Sans UI 1.3.0 comes from npm @calcom/cal-sans-ui, and the fonts were checked loaded before every render.

## Gate 1 (sent 17.12.2026)
- **Question:** "Can I have no CEB bill at all?" This came from the 13 Dec comment on the battery reel (someone running off-grid with no CEB bill), logged in customer-questions.md as a misconception.
- **Key message:** You can go fully off CEB, but then the battery is all you have, so the system has to cover the worst week. A hybrid keeps CEB as a quiet backup: the lights stay on, the system is sized to your bill, and a small CEB bill stays.
- **Format:** quick myth-buster, dark ground. The last posted reel (battery runtime) was light, and #4 lifespan (light) is set for after the AC reel (dark).

## Pass 1: team review before building
- **Strategy.**
  - Hook: the question is on screen from frame 0, over the house with its CEB line.
  - Answer by 8 s: "Yes, off-grid. Then the battery is all you have." is fully on screen by 5.2 s.
  - Links: it follows the CEB-bill-zero reel (2 Dec) and the battery and AC reels (same battery, same essentials). It leads to #6 (selling surplus to CEB), once the tariff is known.
- **Research and fact check.**
  - BSM48200 datasheet (claude/datasheet-facts-2026-12-10.md): 10.24 kWh, 90% usable.
  - Essentials of 390 W and about 20 hours: approved in the battery reel (10 Dec) and the AC reel (13 Dec).
  - Fact sheet: a residual CEB bill always stays (minimum charge and fixed items), and Solis can also run off grid.
- **Engineering.** Usable: 10.24 x 0.90 = 9.216 kWh, shown as "9". Delivered: 9.216 x 0.92 = 8.48 kWh. Essentials: 8.48 / 0.39 = 21.7 h, shown as "about 20 hours". The cloudy-days scene has no figures. It shows a battery that gains a little each cloudy day and loses more each night until it is empty, which is physically true for an off-grid system sized like a hybrid one.
- **Script.** Short lines in plain English, "CEB" throughout, one call to action, and the voice ends on the tagline.
- **Storyboard.**

| Time | Scene |
| --- | --- |
| 0 to 3.8 s | Hook: house with panels, CEB pole and line, power flowing; chips CEB ON, SOLAR ON |
| 3.8 to 8.2 s | Off-grid: the CEB line unplugs, the pole greys out, the battery slides in and charges; NO CEB chip |
| 8.2 to 13.4 s | Night: windows lit, battery "9 KWH USABLE" drains; "about 20 hours of essentials" |
| 13.4 to 20.0 s | Cloudy days 1 to 3: clouds over the sun, day and night labels, the battery steps down to empty; POWER OFF, house dims |
| 20.0 to 25.2 s | Hybrid: the CEB line reconnects, CEB ON, windows lit again; "Lights stay on. A small CEB bill stays." |
| 25.2 to 29.2 s | Table OFF-GRID vs HYBRID (CEB bill, cloudy week, sized for); the node on "Your bill" |
| 29.2 to 35.2 s | End card: tagline artwork, "Send us a photo of your CEB bill.", WHATSAPP, +230 5500 9652 |

- **Art direction and compliance.** Dark ground, Cal Sans UI only, the four colours, gold only on the node point, master wordmark. The end card is on pure black with the cleaned artwork, as in AC v5. There are no prices, no grant and no competitor, and the tone about CEB is calm (CEB is shown as the backup, never as a problem).

## Issue list

v1 review (frames every 0.5 s and at each transition, plus the cover):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V1-01 | 0.0 s | Strategy | First frame had only the headline; the drawing faded in | Drawing on screen from frame 0 | High | Fixed |
| V1-02 | 13.9-18.0 s | QA, Motion | Cloudy day and night labels changed every 0.6 s at 22 px; unreadable | Phases of 0.75 s, label at 26 px in bone, smooth day/night easing | High | Fixed |
| V1-03 | 8.2-13.4 s | Engineering, QA | Battery read "9 KWH" with no "usable" | Added "USABLE" under it | Medium | Fixed |
| V1-04 | 18.0-19.4 s | QA | POWER OFF moment too short and the house looked unchanged | Moment held about 1.6 s, house dims to 45% | Medium | Fixed |
| V1-05 | 3.8-5 s | Script | "Yes: go off-grid." read as advice | "Yes, off-grid." | Medium | Fixed |
| V1-06 | 24.8-25.4 s | Motion | Near-empty frame between the drawing and the table | Table starts 0.2 s after the drawing leaves; rows stagger in | Medium | Fixed |
| V1-07 | 13.4-19.4 s | Script | "Off-grid is sized for the worst week." stated as a rule | "Off-grid has to cover the worst week.", timed with the empty battery | Medium | Fixed |
| V1-08 | cover | Strategy, Art | Cover had no hint of the answer | Underline on "No CEB bill" and the line "Off-grid or hybrid?" | Medium | Fixed |

v2 review (same method):

| ID | Time | Department | Issue | Fix | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| V2-01 | 19.8-20.2 s | Motion | Headline gap of about 0.3 s while POWER OFF holds | Reads as a deliberate pause on the outage | Low | Open, accepted |
| V2-02 | 20-25 s | Engineering | Hybrid scene shows the battery near empty with CEB on; a real hybrid keeps a reserve | Shown as "BATTERY LOW"; no figure | Low | Open, accepted |
| V2-03 | all | Motion | No motion blur | 60 fps line art stays crisp | Low | Open by choice |
| V2-04 | 25-29 s | Compliance | Table implies Nomad would size an off-grid system | Line says "We size it to your bill and your goal." Javed to say whether we offer off-grid | Low | Open, Javed to confirm |

No High or Medium issues are open.

## Numbers and claims on screen (for Javed's approval)
- **"9 KWH USABLE"** [CHECK]: BSM48200, 10.24 x 0.90 = 9.216 kWh (datasheet). Approved for the AC reel on 13 Dec.
- **"about 20 hours of essentials"** [CHECK]: 9.216 x 0.92 losses = 8.48 kWh, then 8.48 / 0.39 kW = 21.7 h, rounded down. Essentials are 390 W: fridge 100, lights 70, fans 120, TV 80, Wi-Fi 20 (battery reel, 10 Dec).
- **"A small CEB bill stays"** [CHECK]: fact sheet (minimum charge and fixed items). No rupee figure.
- **Cloudy days 1 to 3:** labelled example, with no figures or durations claimed.
- **Table:**

| | OFF-GRID | HYBRID |
| --- | --- | --- |
| CEB BILL | None | Small |
| CLOUDY WEEK | Battery only | CEB tops up |
| SIZED FOR | Worst week | Your bill |

- **Fine print:** "Example home, essentials only. Hours depend on use and weather."
- **Not shown:** prices, grant, off-grid sizing multiples, generator, the competitor comment.

## Voiceover cue sheet (draft, Javed Real Voice, eleven_v4, no [softly]; the voice ends on the tagline)

| Cue | In | Out | Line | Chars | Land on |
| --- | --- | --- | --- | --- | --- |
| VO1 | 0.2 | 3.4 | Can you have no CEB bill at all? | 32 | "no CEB bill" with the underline at 0.4 |
| VO2 | 4.0 | 7.9 | Yes, if you go off-grid. But then the battery is all you have. | 62 | "off-grid" as the line unplugs at 4.0 to 4.7 |
| VO3 | 8.6 | 12.9 | At night, one battery runs the essentials for about 20 hours. | 61 | "20 hours" with the underline at 9.5 |
| VO4 | 13.8 | 19.6 | Then a few cloudy days in a row, and off-grid has to cover the worst week. | 74 | "worst week" as the battery empties at 18.8 |
| VO5 | 20.3 | 24.8 | With a hybrid, CEB stays as the backup. The lights stay on, and a small CEB bill stays. | 86 | "backup" as CEB ON pops at 21.0 |
| VO6 | 25.5 | 28.8 | We size it to your bill and your goal. | 38 | "your bill" with the node at 27.2 |
| VO7 | 29.8 | 31.6 | Send us your CEB bill on WhatsApp. | 34 | the number comes in at 31.3 |
| VO8 | 32.4 | 34.9 | Capture the sun. Put it to work. | 32 | ends 0.3 s before the last frame |

Gaps of 0.5 s or more are left between lines. The total is about 420 characters.

**Music direction**
- Calm, minimal bed at 80 to 90 BPM (soft felt piano or a warm pad), no lyrics, about 8 dB under the voice.
- It thins out at the unplug (4.0 s) and drops to near silence at POWER OFF (18.8 s).
- Warm return when CEB reconnects (21.0 s), then it resolves on the end card.
- Optional code-made sound effects as on the AC reel: a soft click at the unplug and the reconnect, and a low tone at power off.

**ElevenLabs credits**
- One take of the whole script is about 420 characters, so about 420 credits.
- A preview plus a retake would be about 900.
- Check usage before generating.

## Captions (English; the caption ends with the tagline)

Facebook and Instagram:
Can you have no CEB bill at all? Yes, off-grid, but then the battery is all you have.
One battery runs a home's essentials for about 20 hours at night. A few cloudy days in a row can empty it, so an off-grid system has to be sized for the worst week. A hybrid system keeps CEB as the backup: the lights stay on, the system is sized to your bill, and a small CEB bill stays.
Example home, essentials only. Hours depend on use and weather.
Send a photo of your CEB bill on WhatsApp: +230 5500 9652.
Capture the sun. Put it to work.
#Mauritius #SolarMauritius #NomadEnergy #OffGrid

TikTok:
No CEB bill at all? Off-grid, the battery is all you have, so it must cover the worst cloudy week. Hybrid keeps CEB as the backup and a small CEB bill stays. Send your CEB bill on WhatsApp +230 5500 9652. Capture the sun. Put it to work. #Mauritius #SolarMauritius #NomadEnergy

Suggested posting: the slot after #4 lifespan (Tue 22 Dec), so Thu 24 Dec 18:30 or the first slot after the holidays, at Javed's choice. Facebook, Instagram and TikTok, only on his go.

## Pre-publish check
- One message and one action: yes.
- Numbers traceable and approved: they are already approved figures, but they still wait for Javed's [CHECK] in this reel.
- No prices: yes.
- Gold only on the node: yes.
- Reel alternation: yes (dark after the light lifespan reel).
- "CEB", never "grid": yes.
- No competitor and no fear: yes.
- Cal Sans UI rendered: yes.
- Relevance: a Mauritian homeowner would want to know this because people are told off-grid means no CEB bill.
- Would an engineer sign it? Yes.

## Sign-offs
- **Strategy:** approved. Question on screen from frame 0, answer by 5 s.
- **Engineering:** approved with conditions. The figures are the ones already approved, and they still need Javed's check here.
- **Script and on-screen text:** approved. Short lines, each on screen 3 s or more, one call to action.
- **Art direction:** approved. Four colours, gold only at the node, safe zones kept (nothing above 250 px or below 1,580 px; drawings end before x 940).
- **Motion:** approved. Eased throughout, overlapping transitions, end card held about 3.5 s after the number settles.
- **Compliance:** approved with conditions. No prices or grant, calm about CEB; whether Nomad offers off-grid is open (V2-04).
- **QA:** approved. It reads with the sound off.
