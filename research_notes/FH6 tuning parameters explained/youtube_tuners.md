# YouTube tuners on Forza Horizon 6 tuning (English and Arabic)

Method: captions pulled with the youtube-captions skill (yt-dlp, captions only) on 2026-12-09. 16 videos were read in full, 14 FH6 and 2 Arabic FH6. Timestamps come from the VTT files and are approximate (±10 s). Every claim below is FH6 unless it is marked **[FH5]**. Auto-captions mishear numbers. Numbers that look misheard are flagged.

**Sources read (all FH6 unless noted)**

| # | Video | Channel | Uploaded | Link |
|---|---|---|---|---|
| S1 | (Outdated) How To Build & Tune in Forza Horizon 6 – Basic Refresher & FH6 Changes Guide | HokiHoshi | 2026-05-16 | https://www.youtube.com/watch?v=I9bUB3mcqso |
| S2 | FORZA HORIZON 6 TUNING GUIDE (In-Depth How To) | JoyShift | 2026-05-25 | https://www.youtube.com/watch?v=QECdJ_cFZbc |
| S3 | HOW TO TUNE in Forza Horizon 6?! Full PRO GUIDE | Johnson Racing | 2026-05-21 | https://www.youtube.com/watch?v=hX3pmSJ-oqM |
| S4 | How to Build & Tune in Forza Horizon 6 – FULL Pro Guide | MitchCactus | 2026-06-20 | https://www.youtube.com/watch?v=r-0FBqji2-g |
| S5 | Forza Horizon 6 BEST Race Tune Guide | CRILLA18 | 2026-05-18 | https://www.youtube.com/watch?v=SqM9sxuT1PI |
| S6 | How to PURIST in Forza Horizon 6 (how to build/tune) | giron228 | 2026-09-24 | https://www.youtube.com/watch?v=EnU9NaYnU_0 |
| S7 | Learn How To Drift Tune in Forza Horizon 6 in 9 Mins | CRILLA18 | 2026 | https://www.youtube.com/watch?v=eJgaQe2PgEQ |
| S8 | How to Tune for DRIFTING in Forza Horizon 6 | Silvy2k | 2026 | https://www.youtube.com/watch?v=vI_i0uKYFzE |
| S9 | HOW TO BUILD A DRIFT CAR IN FORZA HORIZON 6 | JoyShift | 2026 | https://www.youtube.com/watch?v=IDtFaXCIC1k |
| S10 | Learn How to Drag Tune In Under 7 Minutes – FH6 | Extraa | 2026 | https://www.youtube.com/watch?v=tY5kI8EskWg |
| S11 | How To DRAG TUNE Any Car in Forza Horizon 6 | CRILLA18 | 2026 | https://www.youtube.com/watch?v=RH4TxnN5_Wg |
| S12 | How To Tune ANY Off Road / Rally Car in Forza Horizon 6 | CRILLA18 | 2026 | https://www.youtube.com/watch?v=r7wGs4xftHM |
| S13 | How To BUILD/TUNE Your Cars In FH6 RALLY/OFFROAD EDITION | wolf614 | 2026-05-25 | https://www.youtube.com/watch?v=7SiUSGQurbA |
| S14 (AR) | كيف تتعلم ال Drift في Forza Horizon 6 في اقل من 10 دقائق | SAUDI VIG | 2026-06-07 | https://www.youtube.com/watch?v=Q6JbuoNwe14 |
| S15 (AR) | فورزا هورايزن 6 – كيف أخليك محترف درفت بـ5 خطوات | BEK NITRO | 2026-07-03 | https://www.youtube.com/watch?v=IwoVNSUKbJY |
| S16 (AR) | فورزا هورايزن 6 – اقوى وزنية دراق حق GT-R R35 2012 Forza Edition | xBloushi | 2026-05-16 | https://www.youtube.com/watch?v=TTaYp0FALcM |

Notes on the sources:
- **MitchCactus (S4) closely follows HokiHoshi (S1).** It repeats the same structure and the same numbers: pressure bands, camber values, mechanical balance .52–.6, aero balance .4–.45, damping 12–20 and 5–7, diff ranges. Treat the two as **one source, not two agreeing creators.** S4 also promotes a "billion credits / super wheelspins" pinned comment (around 09:08), which is a credibility red flag.
- **wolf614 (S13) also uses HokiHoshi-style numbers:** rally 26–28 psi, off-road 15–20 psi, AWD camber -0.8/-0.8, mechanical balance about .55–.6.
- **giron228 (S6) has captions that read as a machine translation** ("Forza boom/arrow" for aero, "towing" for toe, "climbing" for toe-in). Its ARB numbers come through as "165", "1265", "651" and "6565". Read these as front-rear pairs: 1/65, 12/65, 65/1 and 65/65. That reading is an inference.
- **Johnson Racing (S3) also says "165".** In context this almost certainly means front 1 and rear 65 (Forza ARB range 1–65). Flagged as a caption reading.
- **Not read:**
  - HokiHoshi's newer full guide, "How To Tune in Forza Horizon 6 | Full Beginner Guide" (2026-11-12, https://www.youtube.com/watch?v=Qsl0FKSB6Cw). The caption download returned HTTP 429 three times.
  - "Mechanical Balance and Aero Balance Explained – FH6" by Mike Shift and the Grid (https://www.youtube.com/watch?v=kjGhJJZ_KyI). Blocked by 429.
  - The Arabic 45-minute guide by صالح العقيل – ToP Game, "كيف تخلي أي سيارة صاروخ في فورزا 6؟ الوزنيات من الصفر إلى الاحتراف" (https://www.youtube.com/watch?v=mlQ_-Ofo_U4). Blocked by 429.
  - These three should be read in a later pass.

---

## What do FH6-era tuning videos say changed in FH6's tuning or physics compared with FH5?

### Takeaway
HokiHoshi gives the only detailed account of what changed (S1). In FH6, tyres, front tyre width and brakes matter much more. Stability counts for more because braking and weight transfer are more realistic. Two new readouts were added: **Mechanical Balance** and **Aero Balance / Aero Efficiency**. Downforce should be balanced instead of "max front, min rear". The brake-balance slider text was fixed. Very extreme diff and ARB settings now need compensating. Most other logic carries over from FH5.

### Cited Findings
- Upgrade logic is broadly the same as FH5: stay within one or two classes of stock, fit the free parts that unlock tuning (diff, ARBs), pick the tyre compound, then aero, suspension, weight reduction, and power last. — [S1 HokiHoshi](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Weight matters more.** Weight balance and weight reduction "play a slightly larger role" in FH6. The new 6.2 L V8 swap is over 100 lb heavier than FH5's swap of the same name. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Tyres are the first major change.** Compounds now spread further apart, so bad tyres feel worse and good tyres feel better. Front tyre-width upgrades are now worth their PI cost and give finer control over grip. Leave room for one or two front-width notches. "Tires now matter." The game also leans less on heavy downforce. — [S1 at 03:53](https://www.youtube.com/watch?v=I9bUB3mcqso&t=233s); repeated in [S4 MitchCactus](https://www.youtube.com/watch?v=r-0FBqji2-g)
  - Johnson Racing disagrees on the front tyre: front width is "not really important most of the time" because it costs too much PI for the grip it adds. He would only use it on extreme speed builds or full handling builds. Rear width is an easy pick. — [S3 Johnson Racing](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
  - giron228 agrees that front width is PI-expensive. The PI system reads it as "the car can turn", so many purist builds skip it. — [S6 giron228](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- **Brakes are the second major change.** Bad stock brakes now lock up, especially during rapid downshifts, and cause under-braking and understeer. Save PI for at least one brake upgrade on low and mid-class cars. — [S1 at 07:12](https://www.youtube.com/watch?v=I9bUB3mcqso&t=432s)
  - giron228 says the opposite: avoid brake upgrades unless there is no other way to spend PI. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- **Drivetrain parts:**
  - The clutch is now less valuable.
  - A race transmission now swaps any car to sequential or paddle shifting, so "manual with clutch" no longer needs the clutch.
  - A sport transmission is a cheap way to unlock final-drive tuning. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- Chassis reinforcement feels more worthwhile than before for planted, quick direction changes, though it is still often not worth the PI. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **New Mechanical Balance readout.** Use it to set ARBs and springs. A higher number means more front grip relative to the rear. — [S1 at 11:53](https://www.youtube.com/watch?v=I9bUB3mcqso&t=713s); [S4 at 12:42](https://www.youtube.com/watch?v=r-0FBqji2-g&t=762s)
  - A separate 46-minute video is titled "Trying to Understand Mechanical and Aero Balance and Realizing it is Broken" (https://www.youtube.com/watch?v=tffEiYJKBeg). **Not read.** Its title suggests that at least one creator doubts these readouts.
- **New Aero Balance and Aero Efficiency readouts.** Old FH5 habit **[FH5]**: max front downforce, min rear. FH6: balance front and rear to about 0.40–0.45 aero balance, then pick the overall amount of downforce. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Brake-balance slider text fixed.** Moving the slider toward "front" now really adds front bias. A single degree is noticeable. — [S1 at 16:10](https://www.youtube.com/watch?v=I9bUB3mcqso&t=970s)
- Johnson Racing finds trail braking "more tricky" in FH6, so he keeps brake balance conservative at 48–49%. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **ARBs and springs.** Because the handling now favours stability, a wider range of ARB setups works. The FH5 extreme "1/65" setup still works but needs stiffer front springs or front bump to stop the rear locking up. A very soft front with a very stiff rear now hurts turn-in and trail braking. — [S1 at 11:26](https://www.youtube.com/watch?v=I9bUB3mcqso&t=686s)
- **Ride height.** **[FH5]** Max ride height was the meta because the game "soaked up grip" from body roll. In FH6 this mostly still holds, but lower setups have "closed the gap". — [S1 at 13:38](https://www.youtube.com/watch?v=I9bUB3mcqso&t=818s)
- **Diff extremes.** On FWD and AWD, accel above about 95% now restricts turn-in, and decel below about 5–10% causes instability. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Track design.** Tighter tracks and "Touge" (Japanese mountain-road) events favour handling builds. HokiHoshi sums up the changes as a step towards realism. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
- **Tyre stats can mislead.** The game shows "-0.04 grip" for rally tyres versus sport tyres, yet lateral Gs go up. Rally tyres also grip better on grass. — [S3 at 05:35](https://www.youtube.com/watch?v=hX3pmSJ-oqM&t=335s)
- A patch partly nerfed drag tyres on road. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- FH6 has a "snow" tyre compound. SAUDI VIG lists snow, street or stock as good learner drift tyres. Silvy2k fits "snow tires" on his drift Bentley. — [S14 SAUDI VIG](https://www.youtube.com/watch?v=Q6JbuoNwe14); [S8 Silvy2k](https://www.youtube.com/watch?v=vI_i0uKYFzE)
- Turbo lag shows up in-game. A sudden jump on the power graph means lag, and bigger turbos give more of it. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE); [S9 JoyShift](https://www.youtube.com/watch?v=IDtFaXCIC1k)

### Inferences
- The FH5-to-FH6 story is clear in only one primary voice, HokiHoshi (S1). MitchCactus repeats it, and Johnson Racing partly confirms it on trail braking and tyre grip. The front-width and brake claims are disputed.
- Mechanical Balance and Aero Balance are good hooks for the animation: one dial for each that moves as sliders change.

### Gaps
- HokiHoshi's November 2026 full guide (Qsl0FKSB6Cw) and the Mike Shift balance explainer could not be read (HTTP 429). Either may update the May 2026 "initial findings".
- I found no official Playground Games tuning changelog in this lane.

---

## Per setting: what does raising or lowering it do, according to each creator?

### Takeaway
On direction there is strong agreement for ARBs (a softer end gains grip at that end), aero (more downforce means more grip and more drag), brake bias (front is stable, rear rotates), toe (front toe-out sharpens turn-in, rear toe-in stabilises), caster (run it near max, about 7.0) and camber (low, between 0 and -1 for road). They disagree on **what tyre pressure does to grip**, on **ride height** (max versus low), and on **ARB starting values**.

### Cited Findings

**Tyre pressure**
- Lower pressure gives more grip but a softer, slower response. Higher pressure is sharper, but too high loses grip. Fixes: slippery car → lower; lazy car → raise. — [S2 JoyShift at 07:40](https://www.youtube.com/watch?v=QECdJ_cFZbc&t=460s)
- Same direction: lower means more grip, higher means more speed but less grip. Change it half a psi at a time. AWD race start: about 28 front, 27–28 rear. — [S5 CRILLA18](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- **Disagreement:** giron228 says higher pressure means more grip but less stability and more heat. Each compound has its own best range. Check in telemetry that front and rear match when hot. Raising rear pressure helps rotation. — [S6 giron228](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Lower pressure on the axle carrying the most load. Lighter cars can run less pressure, heavier cars need more. Rally tyres: 1.5–1.8 bar (21–26 psi). Too soft overheats the tyres. — [S3 Johnson Racing at 11:41](https://www.youtube.com/watch?v=hX3pmSJ-oqM&t=701s)
- **Pressure bands by compound:**

  | Tyre | Pressure | Source |
  |---|---|---|
  | Stock, street, rally | 26–28 psi | S1, S4 |
  | Semi-slick, slick, drift | about 32 psi | S1, S4 |
  | Off-road | 15–20 psi | S4, S13 |
  | Drag | about 15 psi | S4 |
  | Cross-country | 15–21 psi | S4 |

  Sources: [S1 at 09:31](https://www.youtube.com/watch?v=I9bUB3mcqso&t=571s); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); [S13 wolf614 at 06:35](https://www.youtube.com/watch?v=7SiUSGQurbA&t=395s)

**Gearing and final drive**
- A shorter final drive gives faster acceleration but less top speed, and a longer one the reverse. The final drive moves every gear at once. Aim to use most gears without bouncing off the limiter. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
- Quick method: slide the final drive until the top gear's line just touches the right edge of the graph. You should just reach top speed at the end of the longest straight. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
- On RWD cars, lengthen the lower gears to help throttle control. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- Gear for where the engine makes peak power. The Huracán peaks at 8.5–9k rpm, so never short-shift. Lengthen first gear so it doesn't hit the limiter at launch. Gearing must be set together with aero. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- Peaky engine: shorten the gears. Wide power band: lengthen them, sometimes leaving top gear unused. Check average power in telemetry. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)

**Camber**
- More negative camber gives more cornering grip, but too much loses straight-line grip. Car won't turn → more negative front. Loose rear → less negative rear. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- **Disagreement on how much:**
  - CRILLA18 starts AWD at -1.5 to -2 front and about -1 to -1.5 rear. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
  - HokiHoshi and MitchCactus say cars want less camber than the default:

    | Drivetrain | Front | Rear |
    |---|---|---|
    | RWD | -1.0 | -0.7 |
    | FWD | -0.7 | -1.0 |
    | AWD | -0.8 | -0.8 |

    — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
  - Johnson Racing: stay between -1 and 0, with front a bit more negative than rear (Huracán -0.5 / -0.3). Less front camber slows turn-in. Less rear camber adds traction out of slow corners but loses stability in long fast bends. Rear camber can be used against understeer. — [S3 at 13:53](https://www.youtube.com/watch?v=hX3pmSJ-oqM&t=833s)
  - giron228: 0 to -1°, his own default -0.9 / -0.5. Front camber affects turn entry, rear camber affects exit. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)

**Toe**
- Front toe-out sharpens turn-in but too much makes the car twitchy. Rear toe-in adds stability but too much makes the car feel "less free". — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- Use toe sparingly and last. Keep it near 0, with at most 0.1–0.2 of front toe for leftover understeer. Never go beyond 0.5° either way. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Don't change front and rear toe together. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)

**Caster**
- Widely shared: run it at or near the maximum of 7.0°. More caster gives stronger self-centring, more straight-line stability and more grip in corners, and makes tap-steering easier. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Lowering caster is an aggressive fix for "boat-like" cars that won't turn in, at the cost of speed through corners. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- If caster goes too high, steering can feel heavy or "weird". — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)

**Anti-roll bars**
- Shared direction: stiffening one end takes grip from that end. Understeer → soften the front or stiffen the rear. Oversteer → soften the rear or stiffen the front. — [S2 at 09:43](https://www.youtube.com/watch?v=QECdJ_cFZbc&t=583s); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0); [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Starting values differ widely:**

  | Creator | Starting ARBs | Notes |
  |---|---|---|
  | CRILLA18 (AWD race) | Max front and rear | Says many fast AWD builds do this. — [S5 at 02:52](https://www.youtube.com/watch?v=SqM9sxuT1PI&t=172s) |
  | Johnson Racing (AWD) | "165" (read as 1 front / 65 rear) | Softer means more grip but worse mid-corner turn. — [S3 at 15:59](https://www.youtube.com/watch?v=hX3pmSJ-oqM&t=959s) |
  | giron228 (RWD and AWD) | Rear maxed, front "comfortable", about 12/65 | Adjusts the front 3–4 clicks at a time. Calls "1/65" a running joke in the community. FWD logic is reversed: 65/1, up to 65/65 for high-speed turning. — [S6 at 17:20](https://www.youtube.com/watch?v=EnU9NaYnU_0&t=1040s) |
  | HokiHoshi | Whatever gives Mechanical Balance about .55–.6 | Good zone .55–.65. Too low means understeer, too high means instability. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso) |
  | MitchCactus | Mechanical Balance about .52–.6 | Above .60 oversteers. FWD time-attack cars about .4–.5. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g) |

**Springs**
- Stiffer springs respond faster but skip over bumps. Softer springs grip over bumps but feel floaty. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
- Many fast AWD builds run near-softest springs because soft keeps the tyres planted. — [S5 at 03:27](https://www.youtube.com/watch?v=SqM9sxuT1PI&t=207s)
- Match the front-rear spring split to the car's weight distribution. At 50% they are equal, and the heavier end gets the stiffer spring. The rally-suspension sliders are not symmetric, so read the actual rate. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- To fix behaviour:
  - Oversteer on exit or poor traction → stiffen the front and soften the rear. Understeer → the opposite. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
  - A stiffer rear gives more oversteer. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Springs work against the ARBs. If you soften the front ARB, raise the front spring a little. Balanced spring setups are the FH6 starting point. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)

**Ride height**
- **Disagreement:**
  - **Max ride height (FH5 meta carried over):** HokiHoshi and MitchCactus say the quickest setups still run it, though lower setups have closed the gap. giron228 says "ignore what you know about center of gravity" and use max height, because height lets the suspension transfer weight. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); [S6 at 18:45](https://www.youtube.com/watch?v=EnU9NaYnU_0&t=1125s)
  - **Low:** JoyShift says lower usually handles better unless it bottoms out, so raise it if the car slides over bumps. CRILLA18 says "low, but not slammed". — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
  - **Mixed:** Johnson Racing runs max front for turn-in and a lower rear for top speed and rotation. Lowering the rear for more rotation and top speed is also mentioned by giron228. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)

**Damping (rebound and bump)**
- **What they are:**
  - Rebound controls how fast the suspension extends.
  - Bump controls how fast it compresses.
  - A stiffer damper means the suspension moves more slowly.
  - — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Rebound should be much higher than bump. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **Start values differ:**

  | Creator | Rebound | Bump | Source |
  |---|---|---|---|
  | CRILLA18 | 18 / 18 | 6 / 6 | [S5 at 03:57](https://www.youtube.com/watch?v=SqM9sxuT1PI&t=237s) |
  | HokiHoshi / MitchCactus | 12–20 (stiffer with softer springs) | 5–7 | [S1](https://www.youtube.com/watch?v=I9bUB3mcqso) |
  | Johnson Racing (Huracán, off-road springs) | 8.4 / 11.0 | 3.3 / 4.7 | [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM) |
  | giron228 | about 9, following the spring ratio | about 3 | [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0) |

- **How each setting behaves:**
  - Bouncy car → more rebound. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
  - Keep rebound as soft as possible without the car bouncing after a bump. Test on the bumpy "Electric Town" track. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - Softening the front bump gives more front grip under braking. Softening the rear bump gives more rear grip on exit. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - Dropping front damping gives oversteer and dropping rear damping gives understeer. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
  - Change springs before going to extreme damping. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)

**Aero**
- More downforce means more grip and more drag, so less top speed. Front downforce helps turn-in at speed, rear downforce stabilises. High-speed understeer → add front. Rear slides at speed → add rear. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- **Disagreement on targets:**
  - CRILLA18 and Johnson Racing: max front, and as little rear as stays stable. Too little rear gives oversteer, too much gives understeer and drag. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
  - HokiHoshi: aim for aero balance 0.40–0.45 instead (see the FH6 changes above). — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
  - giron228's aero balance targets: RWD 0.4–0.5, AWD 0.45–0.6 (caption says "6"), FWD as much front as possible. If only one end is adjustable, minimise it. — [S6 at 21:08](https://www.youtube.com/watch?v=EnU9NaYnU_0&t=1268s)
- Aero Efficiency is a drag measure: higher means less drag. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- Corner-heavy events (Touge, time attack) want max downforce. Long straights (e.g. the Goliath) want much less. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- Every rear wing on the Huracán had the same downforce characteristics, so choosing a wing is cosmetic. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)

**Brakes**
- Front bias is safer and more stable. Rear bias rotates the car on entry but can spin it. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Starting points differ:**
  - CRILLA18: about 10% toward the front. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
  - Johnson Racing: 48–49%. He went down to 40% on an Aventador. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
  - giron228: default, or a few clicks forward. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- **Brake pressure:**
  - Higher pressure brakes harder but locks more easily. If it locks, lower it. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
  - HokiHoshi: 100% most of the time. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
  - giron228: 150–180% **with ABS** (he uses 160%) for much shorter stops. Without ABS, 90–100%. More grip or downforce tolerates more pressure. — [S6 at 20:17](https://www.youtube.com/watch?v=EnU9NaYnU_0&t=1217s)

**Differential**
- **What it does:**
  - Accel lock is how much the driven wheels are locked together on throttle. Higher means more aggressive on exit and easier sliding, and too high spins the car. — [S2 at 12:20](https://www.youtube.com/watch?v=QECdJ_cFZbc&t=740s); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - With a low (open) accel lock, power goes to the inside wheel, which limits turning and traction. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - Decel lock acts off-throttle. Lower decel rotates the car more on entry, and too low is unstable. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **RWD accel: big disagreement.**
  - HokiHoshi and MitchCactus: 50–60% to start. Higher gives more exit speed but more oversteer, with turning problems around 95%. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
  - Johnson Racing: 100% for all-round and handling cars, including RWD, and stay within 80–100. — [S3 at 20:01](https://www.youtube.com/watch?v=hX3pmSJ-oqM&t=1201s)
  - giron228: 100% because it is the most predictable. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - CRILLA18: "as high as possible". — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- **RWD decel:** HokiHoshi and MitchCactus say 10–20%. giron228 says single digits mostly. Johnson Racing starts at 0. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **AWD centre balance:**
  - Never below 50%. Usually 60–90%, higher for road and more balanced for off-road. Higher sends more power to the rear and gives oversteer. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
  - Johnson Racing starts about 80% and used 84% on the Huracán. Even at 0 or 100% the other axle still gets some power in this game. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **Diff part choice is "hidden handling":**
  - The rally diff may feel better on road than the race diff. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
  - giron228:

    | Drivetrain | Diff part | Why |
    |---|---|---|
    | Most RWD | Rally | Softest slip transition |
    | AWD | Drift | Throttle rotation and higher max centre balance |
    | FWD | Off-road | Traction |

    He calls the race diff an "abrupt" lock transition that also locks the rear under braking. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
  - Johnson Racing gives a similar map: RWD → rally diff, FWD → off-road diff, RWD-to-AWD swap → drift diff. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)

**Universal method advice**
- Change one thing at a time and test. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc); [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- "If it won't turn, fix the front; if the rear is unstable, fix the rear." — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- Throw real-life tuning knowledge "out of the window" for Forza. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); similar remarks about ride height and centre of gravity in [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)

### Inferences
- The camber and ride-height disagreements split "Forza meta" creators (max height, low camber, relying on telemetry: HokiHoshi, giron228) from "real-world intuition" creators (low ride height, more camber: CRILLA18, JoyShift). An explainer can show both: what real physics would suggest, and what the game rewards.
- The tyre-pressure direction is a real contradiction (S6 against S2 and S5). The safest framing is that each compound has a sweet spot and that both too low and too high lose grip. That matches S3's "not too soft, not too high".

### Gaps
- No creator I read quantified tyre temperature targets in FH6.
- The "Electric Town" and "Goliath" track names come from auto-captions and were not verified.

---

## Per discipline: standard starting points (road/grip, drift, drag, off-road/rally/cross-country)

### Takeaway
- **Drift** creators agree on drift suspension (about -5 front camber, more steering lock), max caster, low ride height, soft damping, a strongly locked diff and front-biased brakes. They openly **disagree on tyre pressure**: some run high rear (low front), JoyShift runs high front with low rear.
- **Drag** creators agree on skinny front and fat rear tyres, max front and min rear pressure, the lightest wheels, rally suspension, minimal aero, a stiff-front soft-rear spring split and diff accel at about 85–100%.
- **Rally / off-road** creators agree on AWD, max ride height, very soft springs, bump and ARBs, low pressures (15–20 psi off-road tyres, about 26–28 psi rally tyres) and centre diff 50–70% rear.

### Cited Findings

**Road / grip** (see the per-setting section above). Two quick baselines from AWD all-rounders:
- **CRILLA18:** 28/27–28 psi; camber -1.5 to -2 / -1 to -1.5; caster about 7; ARBs max; springs near softest; ride height low; rebound 18/18, bump 6/6; aero max front, min rear; brakes about 10% front; diff accel high, decel low; slight rear bias in the centre. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI)
- **Johnson Racing (S1-class Huracán AWD):** rally tyres 1.8 bar; camber -0.5/-0.3; caster 6.5–7; ARB "1/65"; springs 64.5/122 (off-road springs); max front ride height, lower rear; rebound 8.4/11, bump 3.3/4.7; max front aero, rear 115; brake balance 48–49%; diff 100/100 accel, 0/5 decel; centre 84%. — [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)

**Drift**
- **Build:**
  - Usable power, not max power: about 500–700 hp (CRILLA18), 600–800 hp at about 3,000 lb (Silvy2k). Too much power makes the car snap. — [S7 CRILLA18](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S8 Silvy2k](https://www.youtube.com/watch?v=vI_i0uKYFzE); [S9 JoyShift](https://www.youtube.com/watch?v=IDtFaXCIC1k)
  - Avoid turbo lag. Silvy2k picks engines with a smooth power curve and a centrifugal supercharger. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
  - JoyShift instead notes that a clutch kick gives instant power. — [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
  - Drift suspension widens steering angle and sets camber to about -5 front / -1.5 rear automatically. JoyShift stresses that it gives more angle and does not stop spins; spins come from throttle. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE); [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k); [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
  - Tyres: a medium-wide front for steering grip and a narrow rear so it breaks traction (about 265–285 base, wider for more power). — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
- **Tyre pressure: direct three-way disagreement.**
  - CRILLA18: **24 front / 34 rear.** Low front gives a bigger contact patch and more steering grip. High rear gives less contact and easier sliding. — [S7 at 03:19](https://www.youtube.com/watch?v=eJgaQe2PgEQ&t=199s)
  - JoyShift (5 years of real-life drifting): **60 front / 15 rear.** High front makes the steering sharp. Low rear gives contact patch and control, because "you actually want more grip". — [S9 at 03:49](https://www.youtube.com/watch?v=IDtFaXCIC1k&t=229s)
  - Silvy2k: **55/55** on a heavy car with wide tyres. Raise pressure (less traction) when you are too fast in tandem. — [S8 at 09:15](https://www.youtube.com/watch?v=vI_i0uKYFzE&t=555s)
  - SAUDI VIG (Arabic): **front 27–30, rear lower than front.** — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
  - giron228: drift tyre pressure barely matters. 39 psi was fastest in his tests, but the gain was so small it may be noise. — [S6 at 15:19](https://www.youtube.com/watch?v=EnU9NaYnU_0&t=919s)
  - HokiHoshi: drift tyres tolerate a wider pressure range. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- **Camber:**
  - CRILLA18 leaves the drift-suspension default. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
  - JoyShift runs -3.6/-3.1. He explains that front camber keeps the tyre flat at high steering angles. — [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
  - Silvy2k calls rear camber the most important drift setting. More negative rear camber means less contact and a faster car in tandem; closer to 0 slows it. — [S8 at 07:20](https://www.youtube.com/watch?v=vI_i0uKYFzE&t=440s)
  - SAUDI VIG: front -5 or -4, rear -1. — [S14 at 04:32](https://www.youtube.com/watch?v=Q6JbuoNwe14&t=272s)
- **Toe and caster:**
  - Toe: CRILLA18 runs 1.0 front toe-out and 0 rear for transitions. Silvy2k runs 0.5 front and -0.7 rear on every car. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
  - Caster: 7 (max) for everyone. Silvy2k shows "scrubbing": with max caster at full lock only the tyre edge touches the road, which leaves front skid marks even on RWD. — [S8 at 08:28](https://www.youtube.com/watch?v=vI_i0uKYFzE&t=508s); [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
- **ARBs:**
  - Soft-ish: CRILLA18 starts about 20 front / 14 rear. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
  - Silvy2k and JoyShift: softer front and stiffer rear make drifting easier. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE); [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
  - SAUDI VIG: "4 or 8". The number may be misheard. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
- **Springs, ride height and damping:**
  - Springs soft but not floaty. Silvy2k sees little difference and keeps the front slightly stiffer than the rear. SAUDI VIG sets all springs to softest. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE); [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
  - Ride height as low as possible. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
  - Damping soft. Silvy2k uses rebound 8/7 and bump 7/5. Lower front bump gives more transitional oversteer. If the car spins on transitions, raise front rebound and bump. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
- **Gearing:**
  - Final drive about 4.82. Make the gear you drift in (3rd, 4th or 5th) the longest so it doesn't hit the limiter mid-drift. 1st and 2nd are effectively unused. — [S7 at 03:36](https://www.youtube.com/watch?v=eJgaQe2PgEQ&t=216s)
  - Choose race 6-speed over the 4-speed drift transmission so you have more gears. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
- **Brakes: disagreement.**
  - CRILLA18: **100% front** so left-foot braking only pulls the front and the rear wheels keep spinning. Pressure 100. — [S7 at 08:04](https://www.youtube.com/watch?v=eJgaQe2PgEQ&t=484s)
  - Silvy2k: **80/20 front** with brake force 20, so tapping the brake kicks the rear out. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
  - SAUDI VIG calls brake balance "the most important setting": 70–80% front. — [S14 at 05:33](https://www.youtube.com/watch?v=Q6JbuoNwe14&t=333s)
- **Diff:** always a drift diff.
  - CRILLA18 and Silvy2k: **100 accel / 100 decel.** — [S7 at 08:24](https://www.youtube.com/watch?v=eJgaQe2PgEQ&t=504s); [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
  - JoyShift: 90 accel / 10 decel, because a fully locked diff felt unstable to him. **Note:** he defines a locked diff as 100 accel / 0 decel, which contradicts CRILLA18's 100/100 definition. — [S9 at 05:57](https://www.youtube.com/watch?v=IDtFaXCIC1k&t=357s)
  - JoyShift's main guide: higher decel lock makes drift entry more stable. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
  - SAUDI VIG: accel 100%. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
- **Tyre compound:**
  - Drift tyres (CRILLA18). — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
  - Semi-slicks for a high-power "max" build, like the grippy tyres real-life Formula Drift uses. — [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
  - Snow, street or stock tyres for learners. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
  - BEK NITRO insists on proper drift tyres. — [S15 BEK NITRO](https://www.youtube.com/watch?v=IwoVNSUKbJY)
  - JoyShift: lower-grip tyres help beginners feel the car before it slides, while slicks go from full grip to none suddenly. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
- **Steering angle (wheel users):**
  - BEK NITRO sets the wheel's rotation to 540° for beginners, then 620° and 710° for more realism. He drives at 800–900°.
  - He sets force feedback to about 60–80%.
  - He uses Moza wheel software and Assetto Corsa drift profiles.
  - — [S15 at 03:19](https://www.youtube.com/watch?v=IwoVNSUKbJY&t=199s)
- **Assists and learner car advice:**
  - Switch from automatic to manual for drifting. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
  - Pick a light 1990s/2000s RWD car such as the Silvia Spec-R or Chaser. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)

**Drag**
- **Build:**
  - Most power with the least weight. Skip chassis bracing. Use the lightest and smallest wheels, because wheel weight "makes a really big difference". — [S10 Extraa](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11 CRILLA18](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Tyres: drag compound, skinniest front and widest rear. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Suspension: rally suspension, which both creators found works best. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Transmission: the 4-speed drift transmission or any race transmission, which gives clutchless instant shifts. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - AWD is probably faster for most cars. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Tyre pressure:** front max (least contact, least rolling resistance), rear minimum (most contact patch). — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11 at 03:31](https://www.youtube.com/watch?v=RH4TxnN5_Wg&t=211s)
  - MitchCactus gives about 15 psi for drag tyres. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
- **Gearing:**
  - Fill the graph: top gear at the far right, the other gears spaced evenly. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Then tune **first gear** in small steps ("jumps of five" on the slider). Shorten it if the car bogs, lengthen it if it spins.
  - Then shorten 2nd and 3rd so you hit the top of 3rd at the quarter-mile line.
  - — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg)
- **Alignment:**
  - Extraa: slight negative front camber, slight positive rear, zero toe, max caster. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg)
  - CRILLA18: all zeros and caster 7. Negative front camber shrinks the front contact patch. — [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **ARBs: disagreement.** Extraa runs a soft front and stiff rear. CRILLA18 runs both stiff. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Springs: disagreement.** Extraa runs a stiff front and soft rear. CRILLA18 runs both softest "for squat". — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Ride height: disagreement.**
  - Extraa runs it low, with the rear a little higher than the front. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg)
  - CRILLA18 jacks it to max, which is why he uses rally suspension. — [S11 at 05:19](https://www.youtube.com/watch?v=RH4TxnN5_Wg&t=319s)
- **Damping (agreement):**
  - Front bump and rear rebound stiff, front rebound and rear bump soft. This keeps the rear planted.
  - CRILLA18's version is "1/12, then reversed 12/1".
  - — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11 at 05:31](https://www.youtube.com/watch?v=RH4TxnN5_Wg&t=331s)
- **Aero, brakes and diff:**
  - Aero minimal or removed. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Brakes don't matter. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
  - Diff accel about 85% (Extraa) or 90–100% (CRILLA18 dropped to 90 on a 1,600 hp Supra). Decel is irrelevant. — [S10](https://www.youtube.com/watch?v=tY5kI8EskWg); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Launch:**
  - FH6 has launch control: hold handbrake and throttle. Extraa's trick is to press the brake and spam the clutch while holding launch control. This holds higher rpm and builds boost. — [S10 at 07:02](https://www.youtube.com/watch?v=tY5kI8EskWg&t=422s)
  - xBloushi (Arabic): set manual with clutch and turn off traction control and launch assist. Hold clutch and brake at full throttle, then release both together. Don't hold the clutch to shift, and shift late at the top of the rev band. — [S16 xBloushi at 06:15](https://www.youtube.com/watch?v=TTaYp0FALcM&t=375s)

**Off-road / rally / cross-country**
- **Build:**
  - A light AWD car is "king". Use off-road race tyres (less tarmac grip) or rally tyres (better on tarmac), as wide as possible, with light rims. — [S12 CRILLA18](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13 wolf614](https://www.youtube.com/watch?v=7SiUSGQurbA)
  - Rally springs and dampers, no roll cage, as much weight reduction as possible. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
  - Switching rally tyres to off-road tyres freed PI and improved dirt grip for wolf614 (lap 58.4 s → 54.8 s with a new engine as well). — [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
- **Tyre pressure:**
  - CRILLA18: as low as possible for contact patch. — [S12 at 04:31](https://www.youtube.com/watch?v=r7wGs4xftHM&t=271s)
  - wolf614: rally tyres 26–28 psi, off-road tyres 15–20 psi (he ran 17). — [S13 at 06:35](https://www.youtube.com/watch?v=7SiUSGQurbA&t=395s)
  - MitchCactus: cross-country 15–21 psi. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
- **Gearing:** bias toward acceleration, since off-road rarely reaches top speed. Check that every gear gets used. CRILLA18 found 3.6 final drive on a Focus RS. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM)
- **Alignment:** camber -1/-0.8 (CRILLA18) or -0.8/-0.8 (wolf614). Toe 0.2 out front, 0.2 in rear. Caster 7. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
- **ARBs: disagreement.**
  - CRILLA18 runs both soft so the left and right wheels work independently over uneven ground. — [S12 at 05:38](https://www.youtube.com/watch?v=r7wGs4xftHM&t=338s)
  - wolf614 tunes them toward a mechanical balance of about .55. — [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
- **Springs, ride height and damping:**
  - Springs very soft (the rally-suspension defaults). — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
  - Ride height maxed, kept as high as possible without bottoming out. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
  - Damping: CRILLA18 uses rebound 9/6 with bump fully soft so the car "glides". wolf614 uses rebound about 13 and bump about 6. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM); [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
- **Aero and brakes:** aero a little toward cornering if adjustable; brakes slightly to the front. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM)
- **Diff:**
  - High accel and low decel front and rear. Keep front accel as high as it goes before understeer, and rear accel about 90% for drifty oversteer. Centre 50–70% rear (CRILLA18 runs 70). — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM)
  - wolf614 runs about 70% centre. — [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)
  - MitchCactus gives an example of 90 accel / 10 decel for a rally car. — [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
  - HokiHoshi: off-road builds use a more balanced centre than road builds. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso)
- Road cars can make fast dirt cars. wolf614 notes the fastest S1 times on his dirt track are set by a Mercedes CLK GTR. — [S13](https://www.youtube.com/watch?v=7SiUSGQurbA)

**Arabic-language creators (FH6)**
- **Terms:**
  - Gulf creators call a tune **"وزنية"** (wazniya). Examples: SAUDI VIG, xBloushi ("وزنية دراج", drag tune), BEK NITRO, and صالح العقيل's guide title "الوزنيات من الصفر إلى الاحتراف".
  - The launch is "الدوسة" or "القومة" (xBloushi).
  - SAUDI VIG glosses the English menu terms in Arabic: anti-roll bars "مانع الانزلاق", alignment "زاوية الكفرات", damping "مانعات الاهتزاز", aero "الضغط الهوائي", custom tuning "الضبط الدقيق".
  - — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14); [S16](https://www.youtube.com/watch?v=TTaYp0FALcM); [S15](https://www.youtube.com/watch?v=IwoVNSUKbJY)
- **What the Arabic videos are like:** the ones I read are practical walkthroughs (build list, values, driving technique) and do not explain each setting in depth. Several popular "Arabic" results are AI-dubbed or translated English videos: the Arabic titles on JoyShift, CRILLA18, Extraa and HokiHoshi uploads are YouTube auto-translated titles.

### Inferences
- For an explainer, the drift tyre-pressure split is worth showing, not hiding. CRILLA18's 24 front / 34 rear and JoyShift's 60 front / 15 rear come from opposite theories: "slide the rear easily" versus "grip the rear for control".
- Drag setups share one idea: weight transfer to the rear. Soft rear squat, stiff front bump with soft front rebound, high rear pressure contact. This lends itself to a launch-squat animation.

### Gaps
- I found no Egyptian (ammiya) FH6 tuning guide. The Arabic results were Gulf (Saudi, Emirati or Kuwaiti) or Levantine. صالح العقيل's 45-minute FH6 guide could not be read (HTTP 429).
- **[FH5]** coverage was not needed, because FH6 coverage was enough. FH5 Arabic classics were found but not read: "فورزا هورايزن 5 – كيف تسوي وزنيه سريعه بنفسك" by BANIQ8 (https://www.youtube.com/watch?v=_Wt_E8AbOEo) and TWDanx (https://www.youtube.com/watch?v=E9jkqFHfIfQ).
- No creator gave numeric steering-angle (lock) values for the drift suspension itself. Only wheel rotation degrees were given (S15).

---

## Visual ideas the videos use (for the animated explainer)

These come from the same videos; citations inline.
- **Gearing graph "touching the right edge".** Several creators teach final drive by dragging until the top-gear line meets the graph's right edge. The left panel shows live acceleration and top-speed changes. — [S5](https://www.youtube.com/watch?v=SqM9sxuT1PI); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Drift gearing:** make the gear you drift in visibly the longest bar on the graph. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
- **Live dials for Mechanical Balance and Aero Balance** that move as ARB, spring and wing sliders change, with a target band at .55–.6 and .40–.45. — [S1](https://www.youtube.com/watch?v=I9bUB3mcqso); [S4](https://www.youtube.com/watch?v=r-0FBqji2-g)
- **Tyre contact patch:** low pressure means more rubber on the ground, high pressure less. Used for drift and drag. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg)
- **Camber at full steering lock:** front camber keeps the tyre flat when the wheel is turned. — [S9](https://www.youtube.com/watch?v=IDtFaXCIC1k)
- **Caster "scrubbing":** a photo-mode close-up shows only the tyre's inner edge touching at full lock, with front skid marks on a RWD car. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE&t=508s)
- **Power and torque graph for turbo lag:** a sudden jump means lag, a smooth line means a centrifugal supercharger or NA engine. — [S8](https://www.youtube.com/watch?v=vI_i0uKYFzE)
- **Centrifugal supercharger and the PI system:** power rises with rpm, and the PI system "simulates" automatic shifts before redline, so the top-end power is hidden from PI. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **Locked versus open diff:** a locked diff makes both rear wheels spin at the same speed. An open diff sends power to the inside wheel. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ); [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0)
- **Left-foot braking with 100% front bias:** front wheels brake while the rear keeps spinning. — [S7](https://www.youtube.com/watch?v=eJgaQe2PgEQ)
- **"Turn-in" defined as the first moment of steering** (lazy versus sharp car). — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
- **Tyre "communication":** all-season tyres squeal and warn before sliding; slicks go from all grip to none. — [S2](https://www.youtube.com/watch?v=QECdJ_cFZbc)
- **Damper analogies:** bump resists compression, rebound resists extension. Test rebound on a bumpy track and watch for bouncing after a bump. — [S6](https://www.youtube.com/watch?v=EnU9NaYnU_0); [S3](https://www.youtube.com/watch?v=hX3pmSJ-oqM)
- **Drag launch squat:** soft rear springs and the damping split keep the rear planted. — [S11](https://www.youtube.com/watch?v=RH4TxnN5_Wg); [S10](https://www.youtube.com/watch?v=tY5kI8EskWg)
- **Off-road independent wheels:** soft ARBs let the left and right wheels follow uneven ground separately. — [S12](https://www.youtube.com/watch?v=r7wGs4xftHM)
- **Controller overlay:** on-screen controller inputs show light throttle in a drift. — [S14](https://www.youtube.com/watch?v=Q6JbuoNwe14)
