# Chassis tuning settings in Forza Horizon (FH6 where possible, FH5 otherwise)

Researched 2026-12-09. Label key used for Forza claims:
- **FH6 (community)** = from an FH6-specific guide. No official Playground/Forza documentation of FH6 tuning effects was found (see Gaps). FH6 guides are fan or gaming-site pieces, mostly published May to July 2026, and several say their numbers are "early meta".
- **FH5 / older Forza (not yet confirmed for FH6)** = from FH4/FH5/FM threads or guides.
- **Real-world** = vehicle dynamics references (mostly Wikipedia, iRacing, Tire Rack).

Source reliability notes (apply throughout):
- forums.forza.net threads now 301-redirect to forza.net/forums, so the old FH5 forum guides (for example "In-Depth Horizon 5 Tuning Guide (UPDATE: Dampers)", "Camber and tire temps", "FH6: The Physics of Tuning") could not be opened. Claims from them below come only from search-result snippets and are marked "(snippet)". Treat them as lower confidence.
- Destructoid's FH6 "all sliders explained" guide returned HTTP 403. Windows Central's FH5 guide and simracingsetup.com returned no usable text (truncated or bot check). They were not used.
- FH6 guides cited: Grindout (updated 20 Jul 2026), KeenGamer (Ali Amir, 20 May 2026), GamingProMax (Mark Smith, 22 May 2026), "FH6Guide" jiswarrior.github.io (fan site, updated 21 May 2026), fh6-tuning-reference.pages.dev (anonymous, undated, no sources).

---

## 1. Tyre pressure: effect of higher/lower pressure on grip, response, heat; cold vs hot pressure in Forza

### Takeaway
Physically, pressure trades contact-patch size and sidewall compliance against carcass stiffness and response. Grip peaks in a middle window and falls off on both sides. FH6 guides agree that lower pressure gives more grip and slower response, and higher pressure gives sharper response. Typical FH6 cold starting points are about 26 to 30 PSI for street and sport tyres and about 30 to 33 PSI for semi-slicks and slicks. Older Forza community lore puts the useful *hot* window at about 32 to 34 PSI, but no FH6 source confirms a hot target.

### Cited Findings
**Real-world physics**
- Lower pressure means a larger contact patch, which gives the opportunity for more grip. An under-inflated tyre has a large patch but "will not support the car very well" (snippet) — [iRacing Commodore's Garage 13: Tire Pressures](https://www.iracing.com/commodores-garage-13-tire-pressures/)
- Inflation has two opposing effects on cornering stiffness. Higher pressure shortens the contact length, which lowers cornering stiffness at low load. It also stiffens the carcass, so the contact patch rotates less under lateral load, which raises cornering stiffness at high load (snippet) — [arXiv: Extended Pacejka Tire Model](https://arxiv.org/pdf/2305.18422)
- Higher pressure stiffens the sidewalls and keeps the tread in place under cornering loads (snippet) — [iRacing](https://www.iracing.com/commodores-garage-13-tire-pressures/)
- Tyres gain several psi as they heat up, and grip depends on the running (hot) pressure, so hot pressures matter more than cold settings (snippet, attributed to iRacing and Tire Rack) — [Tire Rack BMW M2 track pressure test](https://www.tirerack.com/tires/tests/confirming-optimal-track-tire-pressures-14-extreme-performance-competition-tires-tested-on-a-bmw-m2?ttid=357)
- Tire Rack's M2 test found only small lateral-grip differences across the pressure sweep, except at the extremes (snippet) — [Tire Rack](https://www.tirerack.com/tires/tests/confirming-optimal-track-tire-pressures-14-extreme-performance-competition-tires-tested-on-a-bmw-m2?ttid=357)
- Over-inflated tyres crown up, reduce grip and give twitchy, oversteer-prone behaviour, and "any deviation from optimum pressure will reduce grip on that end" (snippet, forum, anecdotal) — [Rennlist thread](https://rennlist.com/forums/racing-and-drivers-education-forum/398996-why-does-increasing-front-tire-pressure-reduce-understeer.html)

**Forza: FH6 (community)**
- Lower pressure spreads the patch and gives more grip "at the cost of slower steering response". Adjust in 0.5 PSI steps. Cold starting points by compound: Stock/Street/Rally 26 to 28; Sport about 28; Semi-slick/Race slick about 32; Drift front about 32; Rally/Off-road 22 to 27; AWD circuit 28 front, 27 to 28 rear; High Performance, Race Car, Race Truck, Prototype and GP classes about +0.5 PSI — [Grindout FH6 tuning guide](https://grindout.com/forza-6/guides/tuning)
- "Start around 27–30 PSI for road cars." Lower for more grip, raise for sharper response. Road racing 27.0 to 28.5 cold; touge 26.5 to 28.0 cold; rally 24 to 27; drift front 28 to 32, rear 30 to 40; drag front 45 to 55, rear 15 to 22 (RWD) or 18 to 25 (AWD). The guide gives no hot targets — [KeenGamer FH6 tuning guide](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- Stock, street and rally tyres start at 26 to 28 PSI; semi-slick, slick and drift tyres at 30 to 33 PSI — [GamingProMax FH6](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)
- 28 to 32 PSI front and rear for road racing; drift rear 35 to 40; cross-country drop both ends by 2 to 4 PSI — [FH6Guide (jiswarrior)](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- "Around 28 to 30 PSI for most builds." Lower PSI means a bigger patch and more grip; higher PSI means sharper response. If the car slides in corners, drop rear pressure by 1 to 2 PSI — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)

**Forza: older titles (not yet confirmed for FH6); hot vs cold**
- In-game defaults are about 30 psi cold, which becomes about 33 psi when warm. Other posts give a useful window of 32 to 33 psi hot depending on compound, and an FH5 thread gives 32 to 34 psi warm (snippets from search results across forum threads) — [Forza forums: Physics Discussion: Optimal Tyre Pressures and Temperatures](https://forums.forza.net/t/physics-discussion-optimal-tyre-pressures-and-temperatures/66027); [Optimizing Performance Through Car Tuning in FH5](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843)
- Diagnosis rules: edges hotter than centre means pressure is too low. One FM6 guide adds 1 psi per 5 °F of edge-to-centre delta (snippet; FM6, not Horizon) — [Tuning Guide for FM6](https://forums.forza.net/t/tuning-guide-for-fm6/27567)
- A tyre running too hot points to low pressure, a narrow tyre, or soft springs or ARBs at that axle. A tyre too cold points to high pressure, a wide tyre, or springs or ARBs too soft (snippet, as worded in the search summary; older Forza) — [Forza forums: Making Best Use of Telemetry](https://forums.forza.net/t/making-best-use-of-telemetry-for-tuning-on-track/74012)

**Disagreements**
- Drift rear pressure: 35 to 40 PSI ([FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)) vs 30 to 40 ([KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)) vs "rear varies" ([Grindout](https://grindout.com/forza-6/guides/tuning)).
- Road-race cold pressure: 27 to 28.5 (KeenGamer) vs 28 to 32 (FH6Guide) vs about 32 for slicks (Grindout, GamingProMax). The difference is largely tyre compound; the guides do not always say which compound they assume.

### Inferences
- For an animation: lower pressure gives a bulgier sidewall, a longer and wider patch, slower response and more heat build-up. Higher pressure gives a rounder, crowned tread, a smaller patch, crisp response, and grip lost at the shoulders. Grip should be drawn as an inverted-U curve against pressure, not a straight line.
- Front vs rear: on the grip-vs-pressure curve, moving one axle away from its optimum reduces grip at that end. That shifts balance toward understeer (front off-optimum) or oversteer (rear off-optimum). The FH6 tip "drop rear 1–2 PSI if it slides" is consistent with this only if the rear started above its optimum.

### Gaps
- No FH6 source gives a hot-pressure target or says whether FH6's tuning screen shows cold pressure (the slider) and telemetry shows hot pressure. The older-Forza 30 cold to 33 hot rule comes only from forum snippets.
- No FH6-specific description of the tyre-temperature model or tyre wear in Horizon was found. Horizon historically has no tyre wear in races; I found no source confirming FH6 behaviour either way.

---

## 2. Camber, toe (front and rear), caster: direction of effect and in-game consequences

### Takeaway
Negative camber tilts the tyre top inward so it stands flatter on the loaded outside wheel in a corner. It adds cornering grip but costs straight-line braking and traction when overdone. Front toe-out sharpens turn-in, and rear toe-in stabilises the rear. Toe also scrubs the tyres, costing speed and adding heat. Positive caster adds self-centring, straight-line stability, steering weight, and dynamic negative camber when the wheel is steered. FH6 guides cluster around −1.0° to −2.0° camber, toe at 0, and caster about 5.5° to 7°.

### Cited Findings
**Camber: real-world**
- Negative camber means the bottom of the wheel sits further out than the top. It tilts the contact surface outward to match the tyre's deformation under cornering load, and loaded outside wheels benefit — [Wikipedia: Camber angle](https://en.wikipedia.org/wiki/Camber_angle)
- Zero camber gives the best straight-line traction. "Excessive camber impairs straight driving in rain and snow and when accelerating hard." Excess negative camber wears the inboard shoulder faster — [Wikipedia: Camber angle](https://en.wikipedia.org/wiki/Camber_angle)

**Camber: Forza**
- FH6 (community): race start −1.0° to −1.5° front and rear, adding 0.3° more negative at a time. Beyond about −2.0° front, raise caster instead. AWD race: −1.5° to −2° front, −1° to −1.5° rear. Drift: −5° front, about −1° rear. RWD runs slightly more negative front, FWD slightly more negative rear. Ride height is tuned before alignment because it shifts camber — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): road racing front −1.2 to −1.8, rear −0.8 to −1.4; touge front −1.5 to −2.0, rear −1.0 to −1.5; rally front −0.8 to −1.5, rear −0.5 to −1.2; drift front −3 to −5; drag 0 — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6 (community): "Around -1.0 to -2.5 degrees on both ends." More negative camber adds cornering grip but hurts straight-line braking and acceleration — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- FH4 (not yet confirmed for FH6): negative camber reduces understeer and increases cornering grip but can make the car unstable in a straight line (snippet) — [Red Bull FH4 tuning guide](https://www.redbull.com/us-en/forza-horizon-4-tuning-guide)
- Older Forza (not yet confirmed for FH6), telemetry use: the goal is to keep the outside tyre from going positive in corners, as close to 0° dynamic camber as possible. Rear camber is reduced 0.2° at a time when the inside runs too hot. Inner edge hotter than outer means too much negative camber. One FH5 poster says a well-set tyre's inside runs 30 to 45° hotter than the outside; another guide says 10 to 15 °F (snippets) — [Forza forums: Camber and tire temps (FH5)](https://forums.forza.net/t/camber-and-tire-temps/537367); [Camber & Tire Temp/Pressure](https://forums.forza.net/t/camber-tire-temp-pressure/33616); [GTPlanet: finer points of tuning analysis](https://www.gtplanet.net/forum/threads/the-finer-points-of-tuning-analysis.328678)
- **Disagreement on telemetry:** one Forza thread says Forza shows one temperature per tyre, not three zones (inner/middle/outer). Others say telemetry camber may not reflect live dynamic camber and they tune from the friction display instead (snippets) — [Forza forums: Tyre Temperatures and Indicators](https://forums.forza.net/t/tyre-temperatures-and-indicators/27928); [Camber thread p.3](https://forums.forza.net/t/camber/24402?page=3)

**Toe: real-world**
- Toe-in means the wheel fronts point toward the centreline; toe-out means they point away. Front toe-in gives straight-line stability but sluggish turn-in, so performance cars run zero or slight toe-out for sharper steering response. "Rear toe-in provides better stability during cornering." Toe puts the tyres under slight side slip, so it adds wear and rolling resistance — [Wikipedia: Toe (automotive)](https://en.wikipedia.org/wiki/Toe_(automotive))

**Toe: Forza**
- FH6 (community): front toe-out sharpens turn-in; rear toe-in stabilises high-power RWD on throttle. Any non-zero toe scrubs the tyres and costs top speed. Drift: +1° front (out), −0.1° to −0.2° rear (in). Drag: 0° — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): "Keep Toe at 0.0 for most builds." Touge +0.1 front toe-out if turn-in is weak. Drift front +0.5 to +1.0 out, rear 0 to −0.2 in — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6 (community): toe-out gives faster turn-in and less stability; toe-in gives more straight-line stability and slower turn-in. "Toe is twitchy in Forza Horizon" — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- Sign convention: Grindout and KeenGamer both treat + as toe-out and − as toe-in in FH6 ([Grindout](https://grindout.com/forza-6/guides/tuning), [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)). This is the opposite of the Wikipedia convention (toe-in = positive) — [Wikipedia](https://en.wikipedia.org/wiki/Toe_(automotive))

**Caster: real-world**
- Caster tilts the steering axis so it meets the road ahead of the contact patch, so the wheel trails and self-centres. Positive caster "improves its directional stability". Excess caster makes steering "heavier and less responsive". Racers use high caster for "improving camber gain in cornering" — [Wikipedia: Caster angle](https://en.wikipedia.org/wiki/Caster_angle)

**Caster: Forza**
- FH6 (community): most cars 6.5° to 7.0°; lighter cars 5° to 6° if 7° feels twitchy; race 7°; drift and drag max — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): road 5.5 to 6.5, touge 6.0 to 6.5, rally 5.0 to 6.0, drift 6.5 to 7.0 — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6 (community): caster is front only; most builds 5.0 to 6.5, "Higher is usually better". Higher caster gives heavier steering and more straight-line stability — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- FH6 (community): alignment (camber, toe, caster) is unlocked by race suspension upgrades — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds); [GamingProMax](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)

### Inferences
- For animation: camber is a front-view tilt; show the outside wheel under body roll going from tilted to flat, with a bigger patch, and the straight-line patch shrinking to its inner edge. Toe is a top view; show scrub arrows and heat. Caster is a side view of the steering axis; show the trail lever and, when steering, the outside wheel gaining negative camber.
- Front vs rear: front camber and front toe-out mainly affect turn-in and front grip (less understeer). Rear camber adds rear cornering grip (more stability) at the cost of rear traction under power. Rear toe-in is a stabiliser on throttle and in high-speed corners.

### Gaps
- No FH6 source states how many temperature zones FH6 telemetry shows, or whether it shows live camber. Telemetry reliability claims are from older Forza threads.
- The "Grindout: beyond −2.0° front, raise caster instead" rule is single-source.

---

## 3. Anti-roll bars and springs: front vs rear stiffness balance and its effect on understeer/oversteer

### Takeaway
Real-world physics and the FH6 guides agree: a stiffer end takes a larger share of lateral load transfer and loses grip first. So a stiffer front ARB or spring gives more understeer, and a stiffer rear gives more oversteer (less understeer). Softer is better over bumps; stiffer gives less roll and quicker response. FH6 has a new "Mechanical Balance" readout that the community targets at about 0.55 to 0.65, but nothing official explains how it is calculated.

### Cited Findings
**Real-world**
- An ARB is a torsion spring linking the left and right wheels, and it twists to resist body roll. A stiffer bar "does not change the steady state total load (weight) transfer". That total is set by centre-of-gravity height and track width. A stiffer front bar shifts more load transfer to the front, increasing understeer; a stiffer rear bar does the opposite. The bar transmits a bump on one wheel to the opposite wheel, worse with stiffer bars, and too much roll stiffness can lift the inside wheels — [Wikipedia: Anti-roll bar](https://en.wikipedia.org/wiki/Anti-roll_bar)
- Lower centre of gravity and wider track reduce lateral load transfer; a longer wheelbase reduces longitudinal transfer. In a 0.9 g turn, a car with a 1650 mm track and 550 mm CoM height sees about 30% of its weight transferred, so outer wheels carry 60% more load and inner wheels 60% less. Uneven load transfer lowers total grip because of tyre load sensitivity — [Wikipedia: Weight transfer](https://en.wikipedia.org/wiki/Weight_transfer)

**Forza: FH6 (community)**
- "Stiffer front ARB: causes understeer. Stiffer rear ARB: causes oversteer." RWD A-class baseline 20 front / 55 rear; FWD 40+ rear; heavier cars use higher numbers. Mechanical Balance target 0.55 to 0.65, sweet spot about 0.60: below 0.55 understeers, above 0.65 is unstable. Fixes: entry understeer, front ARB −0.5 to −1.0; snap oversteer, rear ARB −1.0 to −2.0. Drift: soft both ends (about 8). Drag: soft front, stiff rear — [Grindout](https://grindout.com/forza-6/guides/tuning)
- Springs: softer absorbs bumps with more roll; stiffer gives less roll but skates over rough surfaces. "The stiffer end loses grip first"; the heavier end gets stiffer springs. In FH6 testing, balanced, mildly soft overall setups are beating the old front-soft/rear-stiff pattern. Drift about 400 lb/in matched front and rear. Fixes: entry understeer, front spring −5%; nose dive, front spring +5% — [Grindout](https://grindout.com/forza-6/guides/tuning)
- Soften the front ARB if the car understeers; soften the rear if it oversteers. Stiffer springs for smooth road racing, softer for rally, dirt, bumps and jumps. Race anti-roll bars unlock roll stiffness tuning — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- Stiffening the front bar increases understeer, stiffening the rear increases oversteer: the "Easiest way to balance the car" — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- Mechanical Balance is "a live number visible in the tuning screen that shows front-vs-rear mechanical grip in a single value". Per the article it is affected by ARBs, springs, tyre compound, tyre width and weight distribution. No formula is given. The 0.55 to 0.65 target is a "community-tested guideline, not a fixed rule" — [GamingProMax](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)
- Springs +20 to 30% from default for road racing. Understeer fix: lower the front ARB. Spin-out fix: stiffen the rear ARB. Snap-oversteer fix: stiffen the front ARB slightly — [FH6Guide (jiswarrior)](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)

**Disagreements and flags**
- FH6Guide's "spin-out fix: stiffen rear ARB" contradicts the physics and the other three FH6 guides, which say a stiffer rear means more oversteer ([Wikipedia](https://en.wikipedia.org/wiki/Anti-roll_bar), [Grindout](https://grindout.com/forza-6/guides/tuning), [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds), [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)). Treat FH6Guide's ARB fixes as unreliable.
- A search-result summary of FH5 guides said "stiffer front ARBs can reduce understeer" (unverified snippet; underlying page not opened) — [Forza forums FH5 thread](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843). This also contradicts the physics. (FH5, not yet confirmed for FH6.)
- Springs: Grindout says balanced and mildly soft wins in FH6; FH6Guide says +20 to 30% stiffer for road racing ([Grindout](https://grindout.com/forza-6/guides/tuning) vs [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)).
- Mechanical Balance target: 0.55 to 0.60 (gamer-guides snippet) vs 0.55 to 0.65 (Grindout, GamingProMax). A video title in search results suggests the balance readouts may be "broken" (snippet, unverified) — [gamer-guides FH6](https://gamer-guides.com/forza-horizon-6/how-to-tune-cars/)
- GamingProMax's tuning order puts ARBs after springs, but its ARB section says to set balance with ARBs first; a commenter flagged this and it is not resolved — [GamingProMax](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)

### Inferences
- For animation: draw total load transfer as fixed (set by CG height and track). Front/rear stiffness acts as a slider that splits that fixed amount between the axles. The axle taking more load transfer reaches its tyre limit first, because of load sensitivity: understeer if the front, oversteer if the rear.
- Springs do the same roll-split job as ARBs but also set pitch (dive and squat), ride height under load and bump compliance. ARBs act only in roll (one side up, the other down) and are passive in pure heave.

### Gaps
- No official FH6 definition of Mechanical Balance: whether higher means more front grip or more rear grip, and how it is computed. Guides imply that below 0.55 means understeer.
- No FH6 source documents spring units or ranges per car beyond Grindout's drift 400 lb/in.

---

## 4. Ride height: centre of gravity, aero, bottoming out, off-road

### Takeaway
Lower ride height lowers the centre of gravity, which reduces load transfer and roll and makes the car more responsive. Too low and the car bottoms out on bumps, crests and kerbs, which is catastrophic for grip. Off-road builds go high. FH6 guides say to go as low as possible without bottoming, and to raise for Japan's mountain roads, rally and snow. Rake (rear higher than front) is used as a balance tool.

### Cited Findings
- Real-world: lowering the CoM reduces load transfer in both directions — [Wikipedia: Weight transfer](https://en.wikipedia.org/wiki/Weight_transfer)
- FH6 (community): start at minimum for the car type, front and rear matched, and raise only if the car bottoms out repeatedly. Drag: minimum both ends, rear slightly above front. Rally and off-road about 5 to 7 in. Fixes: mid-corner understeer, front ride height −0.1 in; bottoming, +0.1 to +0.3 in. Ride height is tuned before alignment because it shifts camber — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): road racing low but not bottoming; touge low-medium for bumps and kerbs; rally medium-high to high; raise for "snow, curbs, and uneven routes" — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6 (community): for scraping on hills raise 0.2 to 0.4 in. Japan's mountain roads: "Don't fully slam unless you want to bottom out" — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- FH6 (community): road racing "as far as possible without grounding"; off-road stock or slightly higher; snap-oversteer fix: raise rear 0.5 cm — [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- Older Forza, telemetry: in suspension telemetry, bars that flash red over bumps indicate bottoming. Another user says telemetry no longer shows bottoming and you must watch from chase view for sparks and scraping (snippets; titles unclear) — [Forza forums: Tuning Guide](https://forums.forza.net/t/tuning-guide/147); [TUNING QUESTION: Suspension](https://forums.forza.net/t/tuning-question-suspension/770531/15)

### Inferences
- For aero cars, ride height and rake change downforce and aero balance in real racing. No FH6 source found addresses whether FH6 models ride-height-sensitive aero, so do not animate that as a Forza fact.
- Raising the rear (rake) moves weight forward and adds front bite, consistent with "raise rear for snap oversteer" (FH6Guide) only loosely. Mechanisms are not explained in any source.

### Gaps
- No source on FH6 ride-height ranges (in/cm) by car, or on whether ride height affects aero in FH6.
- Whether FH6 suspension telemetry flags bottoming out was not confirmed.

---

## 5. Damping: rebound vs bump stiffness, weight transfer speed, front/rear effects

### Takeaway
Dampers convert motion to heat to control spring oscillation. Bump (compression) controls how fast the suspension compresses; rebound (extension) controls how fast it extends. In FH6 community practice, rebound is set clearly higher than bump, with bump at about 50 to 70% of rebound (often about 60%). Stiffer damping makes weight transfer happen faster (sharper, less compliant); softer damping lets the car float and absorb bumps. Front rebound is used to tune corner-entry balance.

### Cited Findings
- Real-world: a damper converts kinetic energy to heat; its main purpose is "to damp spring oscillations", and springs alone only store energy. Valving can be "relatively soft to compression" and "relatively stiff to extension", controlling rebound, the response to energy stored in the springs. Dampers keep wheels in contact with the ground, improving handling — [Wikipedia: Shock absorber](https://en.wikipedia.org/wiki/Shock_absorber)
- FH6 (community): bump 40 to 70% of rebound, usually about 60%. Race universal about 14 rebound / 8 bump both ends; AWD "soft meta" about 18 / 6; drift about 4 / 4; drag soft front, stiff rear; rally +1.0 rebound vs race. Fixes: entry understeer, front rebound −0.3; entry oversteer, front rebound +0.2 — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): "Keep Bump Stiffness lower than Rebound"; road racing bump about two-thirds of rebound. Soften damping if the car skips over bumps; stiffen slightly if it feels floaty. Rally: softer rebound and bump for landings — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6 (community): rebound "significantly higher than bump", baseline 18.0 rebound / 6.0 bump — [GamingProMax](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)
- FH6 (community): rebound to bump about 3:2 (for 5.0 bump try 7 to 8 rebound); avoid maxing either; bouncing fix: reduce bump — [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- FH6 (community): bump about 60 to 70% of rebound. The guide claims soft rebound "extends more slowly" and grips rough surfaces better, while stiff rebound "snaps back faster but can feel skittish" — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/)
- FH5 (not yet confirmed for FH6): bump 50 to 75% of rebound in one guide, 60 to 70% in another. One forum example uses front bump 2.5, rear bump 2.0, front rebound 5.0, rear rebound 4.0 (search snippets; underlying pages not opened) — [Forza forums FH5 thread](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843); [TUNING QUESTION: Suspension](https://forums.forza.net/t/tuning-question-suspension/770531/15)

**Disagreements and flags**
- Bump-to-rebound ratio ranges from 33% (GamingProMax 6/18) to about 67% (FH6Guide 3:2; KeenGamer two-thirds) to "40–70%" (Grindout). They all agree bump is below rebound.
- FH6 Tuning Reference says stiff rebound "snaps back faster". That is physically backwards: more rebound damping resists extension and so slows the return, consistent with Wikipedia's "stiff to extension" description — [FH6 Tuning Reference](https://fh6-tuning-reference.pages.dev/) vs [Wikipedia: Shock absorber](https://en.wikipedia.org/wiki/Shock_absorber). Its "soft rebound extends more slowly" claim is also backwards. Do not use that page for damping direction.

### Inferences
- Dampers do not change steady-state load transfer (springs, ARBs and CG do); they set how fast it happens. That follows from steady-state load transfer depending only on CG height and track (see section 3 sources). No fetched source states this explicitly for dampers, so present it as inference.
- Front rebound fixes in Grindout (less front rebound for entry understeer) fit the idea that front rebound controls how quickly the nose lifts off the brakes, and so how long front load lasts on entry. This is interpretation, not a cited mechanism.

### Gaps
- No fetched source explains, for Forza, how bump vs rebound changes transient balance front vs rear (for example, rear bump on throttle). Real-world damper tuning references (Carroll Smith's "Tune to Win") were not reached in this session.
- No FH6 source documents the damping slider units or range.

---

## 6. FH6-specific changes in physics, tyre model or tuning (including roll centre/geometry)

### Takeaway
No official FH6 physics or tuning documentation was found. Community guides report: a new Mechanical Balance readout and an Aero Balance readout in the tuning screen; tyre width now giving a meaningful grip change; stock brakes locking up; and balanced, softer suspension setups working better than in FH5. No source shows roll centre or suspension geometry sliders in FH6. Treat roll centre as **not present / unconfirmed**.

### Cited Findings
- FH6 (community): "tire width finally matters"; front width upgrades add grip, 1 to 2 notches often worth the PI. A new Mechanical Balance stat (front vs rear mechanical grip) and Aero Balance stat (target 0.40 to 0.45). The brake bias slider label was corrected so moving toward Front adds front bias. Balanced, softer setups beat the older front-soft/rear-stiff approach. Numbers are "early" and will shift — [Grindout](https://grindout.com/forza-6/guides/tuning)
- FH6 (community): Mechanical Balance is affected by ARBs, springs, tyre compound, tyre width and weight distribution; no formula is given and no official source is cited. Aero Balance is adjustable only with aero upgrades. The article gives 0.40 to 0.45 in one place and about 0.50 in another (self-contradictory). The AWD diff has a Centre Balance slider — [GamingProMax](https://gamingpromax.com/forza-horizon-6-car-tuning-guide-mechanical-balance-system/)
- FH6 (community): access via Pause Menu > Cars > Upgrades & Tuning. Race Suspension unlocks springs, ride height and alignment; Race Anti-Roll Bars unlock roll stiffness — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- An early-findings article calls FH6's handling and tuning changes "small but meaningful" with principles similar to FH5 (snippet) — [MMOexp FH6 initial findings](https://www.mmoexp.com/News/forza-horizon-6-tuning-guide-initial-findings.html)
- Roll centre: the only Forza mention found says roll centre tuning "adjusts how quickly the chassis transfers weight during cornering". The thread is not clearly FH6, and no FH6 guide lists a roll-centre slider (snippet) — [Forza forums: TUNING QUESTION: Suspension](https://forums.forza.net/t/tuning-question-suspension/770531/15). Roll centre and suspension geometry tuning in the Forza series are associated with Forza Motorsport (2023), per a GTPlanet thread title "Do the 'SUSPENSION GEOMETRY' settings exist in the real world?" (search result only; not opened) — [GTPlanet](https://www.gtplanet.net/forum/threads/do-the-%E2%80%9Esuspension-geometry%E2%80%9C-settings-exist-in-the-real-world.425097/)
- A Forza forum thread titled "FH6: The Physics of Tuning" exists but redirects to forza.net/forums and could not be read — [forums.forza.net/t/fh6-the-physics-of-tuning/832103](https://forums.forza.net/t/fh6-the-physics-of-tuning/832103)

### Inferences
- Since no FH6 guide (five checked) lists roll centre or geometry sliders, an explainer should not include a roll-centre section for FH6 unless it is verified in-game.

### Gaps
- No official Playground Games or Forza Support documentation of FH6 tuning or tyre physics was found. Official forum threads were unreachable because of the forums.forza.net to forza.net redirect.
- How Mechanical Balance is calculated, and which direction is front-biased, is unknown.
- Arabic-language FH6/FH5 tuning guides: not searched in this session (tool budget). YouTube was not used in this lane.
- Real-world references like Carroll Smith's "Tune to Win" and SAE material were not reached; the physics here relies on Wikipedia, iRacing, Tire Rack and one arXiv paper.
