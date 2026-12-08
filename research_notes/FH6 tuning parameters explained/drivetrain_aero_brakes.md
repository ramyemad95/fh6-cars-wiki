# Drivetrain, aero and brake tuning in Forza Horizon (FH6 where possible, FH5 otherwise)

Researched 2026-12-09. How to read the labels:
- **FH6 (community)** means a fan or gaming-site guide written for FH6 states it. I found **no official Playground Games, Turn 10 or Xbox documentation** for any of these settings, so nothing here is FH6-confirmed by the developer.
- **FH5 / older (not yet confirmed for FH6)** means the source is about an earlier game.
- **Real-world** means general vehicle physics.

Source access limits:
- The forums.forza.net threads now redirect (301) to forza.net/forums, so I could not open them in full. Claims cited to those threads come only from search-result excerpts and are weaker evidence.
- Destructoid's FH6 "all sliders explained" guide, its inkl mirror, Traxion, Simracingsetup and Windows Central would not load (403, bot check or truncated page). I did not try to get around those blocks.

## Gearing: final drive vs individual gears, and how the gearing graph reads

### Takeaway
Final drive multiplies every gear at once. A numerically higher final drive gives shorter gears: quicker acceleration and a lower top speed. A lower final drive gives longer gears: more top speed and slower acceleration. Individual gear ratios, which need the Race transmission, set the spacing between gears and so how far the rpm drops on each upshift. The usual community target is to hit the rev limiter in top gear at the end of the longest straight.

### Cited Findings
- **Real-world:** Final drive and gear ratios trade wheel torque against road speed per rpm. I did not fetch a dedicated real-world gear-ratio source, so this is listed under Gaps.
- **FH6 (community), which parts unlock which sliders:**
  - Stock and Street transmissions allow no gearbox tuning.
  - The Sport transmission unlocks a single Final Drive slider.
  - The Race transmission unlocks individual gear ratios and 6 to 10 speeds.
  - Cars converted to a different drivetrain (e.g. RWD to AWD) get the Race transmission automatically.
  - Source: [ForzaFire FH6 Drivetrain Tuning Guide, updated 2026-05-20](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (community), direction of the final drive:** Raising it shortens all gears, which means better acceleration and a lower top speed. Lowering it lengthens all gears, which means worse acceleration and a higher top speed. Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
  - A second FH6 guide agrees: "Lower final drive = more top speed, slower acceleration." It adds: tighten the ratios for short circuits and open them up for long straights such as Japan's freeway stretches. Source: [FH6Guide (jiswarrior.github.io), updated 2026-05-21](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- **FH6 (community), discipline guidance:** Dirt and cross-country builds use a shorter final drive than road builds, and drift uses longer gearing. Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
  - Source disagreement: FH6Guide says drift wants a lower final drive. Grindout gives drift a +0.10 final-drive offset, which is a shorter (higher) final drive. Sources: [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html); [Grindout FH6 Tuning Guide, updated 2026-07-20](https://grindout.com/forza-6/guides/tuning)
- **FH6 (community), Grindout's rules:**
  - Final drive is "a single multiplier applied to every gear." Most builds only change final drive. The target is the rev limiter in top gear at the end of the longest straight.
  - Community formula: FD = 4.25 + ((400 − hp) / 6) × 0.01. Examples: about 4.50 at 250 hp, about 3.91 at 600 hp. Heavy aero adds an offset of −0.05 to −0.40.
  - Discipline offsets: rally +0.50, off-road +0.75, drag −0.20.
  - Individual gears mainly matter for drag (tune 1st gear on the strip; set top gear long and fill the lower gears in a smooth curve), drift, and unusual power-to-weight builds.
  - Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
  - Caveat: the formula is community lore, not official.
- **FH5 / older (not yet confirmed for FH6), reading the gearing graph:** RPM runs up the left side and speed along the bottom. Each line is one gear: its bottom is the rpm that gear starts at (after the upshift) and its top is redline. Source: search excerpt of the forum thread [How I tune my gears](https://forums.forza.net/t/how-i-tune-my-gears/15444) (could not open in full)
- **FH5 / older (not yet confirmed for FH6), what the graph does not show:** It shows the speed you would reach at a given rpm in a given gear, not whether the car can actually reach that rpm against drag. Source: search excerpt only; I believe it came from Traxion's FH5 gearing guide, but the page returned 403 ([Traxion](https://traxion.gg/how-to-fix-broken-gearing-in-forza-horizon-5)).
- **FH5 / older (not yet confirmed for FH6), gear-spacing method:**
  - Set the final drive so the top gear reaches the end of the graph.
  - Don't let a later gear start at a lower rpm than the gear before it.
  - If shifts drop the rpm too far, the car bogs down below its power band. Fix it by closing up the next gear.
  - Source: search excerpts of [How I tune my gears](https://forums.forza.net/t/how-i-tune-my-gears/15444) and [How I tune gears](https://forums.forza.net/t/how-i-tune-gears/15443)
- **FH5 / older (not yet confirmed for FH6), when to touch individual gears:** ForzaTune's reported advice is to adjust individual gears only when a specific shift point feels wrong. Source: search excerpt only, from the same gearing search; I could not open the original ForzaTune page.
- **FH5 (not yet confirmed for FH6), common gearing faults:** Broken gearing usually shows up as an unrealistically low top speed or as the car not using all its gears. It can usually be fixed with one change in the Gearing tab. Source: search excerpt of [Traxion](https://traxion.gg/how-to-fix-broken-gearing-in-forza-horizon-5)
- **FH6 (community), PI cost:** Transmission PI cost scales with engine power, so re-check PI after engine upgrades. Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)

### Inferences
- For an animation: final drive is one dial that stretches or squeezes every gear line on the graph horizontally at the same time.
  - Shortening (raising the final drive) packs the lines to the left. The car reaches redline sooner in each gear, which gives harder acceleration, and top gear tops out at a lower speed.
  - Individual ratios move single lines. Closer lines give a smaller rpm drop per upshift, which keeps the engine nearer peak power.
- On the "higher" vs "shorter" wording, numerically higher = shorter gearing in every source I fetched. Some search summaries garbled this, so keep the wording explicit.

### Gaps
- I found no official FH6 explanation of the gearing graph's axes or of the in-game stat readouts.
- I did not fetch a real-world gear-ratio source (e.g. Wikipedia "Gear train" or "Transmission"). The physics statements above are basic but have no citation in these notes.
- Whether FH6 changed how the gearing graph accounts for drag is unknown.

## Aero: downforce vs drag, front/rear balance, effect on top speed

### Takeaway
Downforce presses the tyres harder into the road and so adds grip. It grows with the square of speed and always costs drag, which lowers top speed and acceleration. In Forza, more front downforce reduces high-speed understeer and more rear downforce reduces high-speed oversteer. FH6 adds an "Aero Balance" readout on the Performance panel (community-reported), but sources **disagree on which direction its number runs**.

### Cited Findings
- **Real-world, what downforce is:**
  - Downforce is a "downwards lift force created by the aerodynamic features of a vehicle."
  - It "increases with the square of the car's speed," so it only becomes significant above a certain speed.
  - Passive devices make downforce only at the "cost of increased aerodynamic drag."
  - It adds cornering grip by "increasing the vertical force on the tires."
  - Source: [Wikipedia: Downforce](https://en.wikipedia.org/wiki/Downforce)
- **FH6 (community), unlocks and front downforce:**
  - A race front bumper unlocks the front downforce slider. A race rear wing unlocks the rear slider (stock rear downforce is often zero).
  - Raising front downforce adds front grip at turn-in and reduces understeer. It adds drag and slightly lowers top speed.
  - Lowering front downforce does the reverse, giving more top speed and acceleration.
  - Source: [ForzaFire FH6 Aero & Appearance Tuning Guide, updated 2026-05-20](https://www.forzafire.com/guides/forza-horizon-6-aero-and-appearance-tuning-guide)
- **FH6 (community), rear downforce:**
  - Raising it holds the rear down in corners and under acceleration, which reduces oversteer.
  - It adds more drag per unit of downforce than front aero does.
  - Lowering it lets the rear rotate more freely, with less drag and a higher top speed.
  - Source: [ForzaFire aero guide](https://www.forzafire.com/guides/forza-horizon-6-aero-and-appearance-tuning-guide)
- **FH6 (community), fix by symptom:** For high-speed understeer, add front downforce. For high-speed oversteer, add rear downforce. Add to one end only. Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH6 (community), overall cost:**
  - Aero "costs top speed and acceleration."
  - Circuit and time-attack builds run near maximum; sprint and speed builds run much lower; drag builds run minimum aero or none.
  - Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH6 (community), new Aero Balance and Aero Efficiency readouts:**
  - Grindout says Aero Balance is a new FH6 stat. Target 0.40–0.45, with **"higher means more front downforce"**. Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
  - ForzaFire says **0.50 is neutral, below 0.50 is front-biased and above 0.50 is rear-biased**. Its road targets: AWD 0.40–0.45, RWD 0.50–0.55, FWD 0.45–0.55. Source: [ForzaFire aero guide](https://www.forzafire.com/guides/forza-horizon-6-aero-and-appearance-tuning-guide)
  - **These two are direct contradictions on direction.** Both name 0.40–0.45 as a target, but they read it in opposite ways. This must be checked in-game before it goes into an explainer.
  - ForzaFire also describes an "Aero Efficiency" readout: downforce per unit of drag, typically 0.5–1.0. Rear wings cost more efficiency than front splitters. Source: [ForzaFire aero guide](https://www.forzafire.com/guides/forza-horizon-6-aero-and-appearance-tuning-guide)
  - Other FH6 sites mention these readouts too: [Mitchcactus](https://mitchcactus.co/?p=321209) (start Aero Balance at 0.50, per search excerpt) and [Gamer-guides](https://gamer-guides.com/forza-horizon-6/how-to-tune-cars/) (Mechanical Balance target about 0.55–0.60, per search excerpt). These are low-authority sites.
- **FH6 (community), drivetrain notes, where sources disagree:**
  - ForzaFire suggests AWD at maximum front and **minimum rear** downforce (AWD already has rear traction; front aero counters its natural understeer). RWD at 60–80% front and 60–90% rear, since rear aero is RWD's main tool for stability under power. FWD with high-to-maximum front and low-to-moderate rear. Source: [ForzaFire aero guide](https://www.forzafire.com/guides/forza-horizon-6-aero-and-appearance-tuning-guide)
  - Grindout says "the new Aero Balance stat replaces the old 'max front, min rear' approach". It suggests RWD leans slightly rear-biased, FWD and AWD slightly front-biased, and high-power RWD may need extra rear downforce. Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH5 / older (not yet confirmed for FH6), drift:** For drift, max front and min rear downforce are often recommended, and "more wing always means more drag which will lower your top speed massively." Source: search excerpt attributed to the [Red Bull FH4 tuning guide](https://www.redbull.com/us-en/forza-horizon-4-tuning-guide) (the page body came back empty when fetched)

### Inferences
- Animation idea: draw downward arrows on each axle that grow with speed² and a drag arrow behind the car that grows with them.
  - Front arrows bigger than rear: the front holds and the rear slides at speed (oversteer).
  - Rear arrows bigger: the front washes wide (understeer).
- Because downforce scales with speed², aero changes barely matter in slow corners. Their effect on balance is mostly a mid-corner, high-speed effect.

### Gaps
- No official FH6 definition of the Aero Balance number or its direction, and community sources contradict each other.
- I did not find a source that gives Forza's actual drag figures, such as top-speed loss per slider step.

## Brakes: balance (front %) and pressure; lock-up, stability, entry rotation; ABS

### Takeaway
- More front bias is more stable but understeers or locks the fronts under heavy braking.
- More rear bias helps the car rotate on entry and when trail-braking, but risks rear lock-up and spins.
- Pressure scales total braking force. Lower it if the wheels lock; raise it if the car won't slow down.
- In FH5 and earlier, many players report the **balance slider labels are backwards**. One FH6 guide says this is fixed in FH6, but no second source confirms it.

### Cited Findings
- **Real-world:**
  - Braking moves weight onto the front tyres, so they can take more braking force.
  - Brake bias decides which axle locks first. Front lock-up is easier to correct than rear lock-up.
  - Too much front bias under-uses the rear tyres and causes understeer. Too much rear bias can cause a spin on corner entry.
  - Road cars come from the factory with front bias.
  - Sources: [Wikipedia: Brake balance](https://en.wikipedia.org/wiki/Brake_balance); [HP Academy: Brake bias](https://www.hpacademy.com/courses/race-driving-fundamentals/brake-bias-brake-bias/); [Flow Racers: What is brake bias](https://flowracers.com/blog/what-is-brake-bias/). These come from search-result summaries; I did not fetch the pages.
- **FH6 (community), bias:**
  - Higher front bias is safer and reduces rotation on entry. Lower front bias (more rear) helps trail-braking but risks a spin.
  - Start at 50% front; move toward 45% for more rotation.
  - Source: [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- **FH6 (community), bias and the slider-label fix:**
  - More forward bias adds stability but pushes the car wide under heavy braking. More rearward bias helps rotation when trail-braking but the rear can step out.
  - **The FH6-specific claim:** "the brake bias slider text was fixed, so moving it toward Front now adds front bias as expected." This comes from one source only and is unverified.
  - Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH6 (community), pressure:**
  - Default is 100%. Drop 5–10% if the wheels lock; raise 5–10% if the car won't slow down. Aim for lock-up only in the last 10–15% of pedal travel.
  - Weak stock brakes lock up on rapid downshifts, so upgrade at least one tier in low and mid classes.
  - Presets (front % / pressure): AWD 52–55 / 105–115; aggressive RWD 48–51 / 110–120; FWD 55–60 / 100–110; drift tandem 55–70 / 90–100.
  - Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH5 / older (not yet confirmed for FH6), labels reported backwards:**
  - Players report that the displayed % behaves as the rear value: setting "front" bias locks the rear first.
  - An FH5 thread says it is "still labeled backwards just like it was in FH4". Players advise moving the slider toward the "rear" label to get front bias.
  - One poster disagreed that it is a bug.
  - Sources (search excerpts only; the threads now redirect): [Brake bias labeled backwards (FH5)](https://forums.forza.net/t/braking-brake-tuning-changes-have-ruined-rwd-tandem-drifting-and-brake-bias-is-labeled-backwards/535290); [Bug: brake balance slider is reversed](https://forums.forza.net/t/bug-brake-balance-slider-is-reversed/18871); [Tuning braking bias is reversed?](https://forums.forza.net/t/tuning-braking-bias-is-reversed/43124)
  - The same FH5 thread reportedly says noticeable braking force reaches the rear wheels even at full front bias (search excerpt).
- **FH5 / older (not yet confirmed for FH6), balance before pressure:**
  - Lock-ups are more often a balance problem than a pressure problem.
  - Lower the balance number if the car plows under hard braking without locking; raise it if the car gets loose. (The direction depends on the label issue above.)
  - Method: move the bias rearward until the rears lock first, then forward 1–2% so the fronts lock just ahead.
  - Source: search excerpts of forum threads such as [Brake bias](https://forums.forza.net/t/brake-bias/25905) and [Question about brake tuning](https://forums.forza.net/t/question-about-brake-tuning-for-the-pros-out-there/24859)
- **FH5 / older (not yet confirmed for FH6), pressure is preference:** One player runs 160–200%, another 90–100%. A third says pressure doesn't change overall performance and is mostly about getting close to lock-up without locking. Source: search excerpts of the same forum threads.
- **FH5 / older (not yet confirmed for FH6), ABS-off test:**
  - Set pressure to about 65–70%, brake hard from about 100 mph, and watch from the side to see which wheels lock.
  - On controller, change the trigger curve so most brake force comes in the last 20–30% of trigger travel.
  - A forum thread title says ABS-off felt "significantly more challenging than in previous games" (context unknown).
  - Sources: search excerpts; [DAE find ABS OFF more challenging](https://forums.forza.net/t/dae-find-abs-off-significantly-more-challenging-than-in-previous-games/754191)

### Inferences
- ABS on vs off: with ABS on, too much pressure or bias mostly lengthens stopping distances instead of locking wheels. With ABS off, the lock-up behaviour above becomes visible. This is inferred from the forum test method, not stated by an official source.
- For the explainer, show the bias % with a clear "% to the front" label. Add a caveat that FH5's label was reportedly reversed and that FH6 reportedly fixed it (one source).

### Gaps
- No official statement on whether FH6's brake balance number means front % or rear %.
- I found no source describing how FH6's ABS interacts with the pressure setting.

## Differential: acceleration and deceleration lock; AWD centre balance; front/rear diffs on AWD

### Takeaway
- **Acceleration lock** couples the driven wheels on throttle: more exit traction, but stronger power understeer or power oversteer depending on the source.
- **Deceleration lock** couples them off throttle: more stability on entry and less rotation.
- **Centre balance** (AWD) is the % of torque sent to the rear axle: higher means more rear-driven, which reduces AWD push.

Sources agree on the decel/stability link but **disagree** on whether high accel lock causes understeer or oversteer, and on what too much decel does.

### Cited Findings
- **Real-world:**
  - An open diff "will always" send equal torque to both wheels, so the slipping wheel limits the drive. An LSD "limits the maximum difference between the two shafts."
  - A 1-way LSD locks only under power and acts open when you lift. A 1.5-way locks both ways with less on overrun, which racing cars use for stability under engine braking. A 2-way locks equally both ways.
  - Under power, a locking diff sends more torque to the inside wheel, "which can result in understeer."
  - On an FWD car, a 1-way diff that unlocks on lift helps turn-in instead of "ploughing forward."
  - Source: [Wikipedia: Limited-slip differential](https://en.wikipedia.org/wiki/Limited-slip_differential)
  - Mapping: Forza's Acceleration slider ≈ the on-power lock, and the Deceleration slider ≈ the overrun lock. Decel at 0% is roughly a 1-way diff.
- **FH6 (community), which parts unlock which sliders:**
  - RWD shows only rear sliders and FWD only front.
  - Sport diff unlocks Acceleration. Race diff unlocks Acceleration and Deceleration, plus Center Balance on AWD.
  - Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (community), slider effects per ForzaFire:**
  - Higher acceleration lock gives more traction on power but **more understeer (RWD)** or harder turn-in (FWD).
  - Higher decel lock gives more stability into corners. **Too high causes lift-off understeer; too low causes lift-off oversteer.**
  - Center Balance % is torque to the rear axle (50% = even split). Higher counters AWD understeer.
  - Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (community), slider effects per Grindout:**
  - Higher acceleration lock gives more exit traction but **"raise[s] oversteer tendency."**
  - Higher decel stabilises entry and reduces rotation. Keep decel at 5% or more and AWD center at 50% or more.
  - Keep FWD/AWD front accel at 95% or less, because higher limits turn-in.
  - Symptom fixes:
    - Entry understeer: lower decel 2–5%.
    - Entry oversteer: raise decel 2–5%.
    - Exit understeer or wheelspin: lower accel 4%.
    - Power oversteer: lower accel 4%.
    - Snap oversteer: lower accel 4–8%.
  - Source: [Grindout](https://grindout.com/forza-6/guides/tuning)
- **FH6 (community), slider effects per FH6Guide:**
  - Rear accel lower lets the rear spin up easily for more rotation and drift; higher gives more exit traction.
  - Rear decel lower makes trail-braking easier and entry looser; higher adds braking stability but **"can cause snap oversteer."**
  - Front accel lower gives more throttle understeer; higher gives better front traction on exit.
  - Source: [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- **Conflicts to flag:**
  - (a) Does high rear accel lock cause understeer or oversteer? ForzaFire says understeer; Grindout says oversteer. The real-world article supports on-power understeer from a locked diff. Both can be true at different phases: push at low throttle, then snap once the rear breaks traction. That reconciliation is my inference.
  - (b) Too-high decel: lift-off understeer (ForzaFire) vs snap oversteer (FH6Guide).
- **FH6 (community), starting values vary widely between sources:**
  - RWD road: rear accel 25–35% / decel 15–20% ([FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)); accel 40–65% / decel 15–30% ([ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)); 50–60% / 10–20% ([Grindout](https://grindout.com/forza-6/guides/tuning)).
  - AWD road:
    - ForzaFire: front 28/0, rear 100/45, center 70–85% rear.
    - Grindout: front 80–95/5–10, rear 50–70/10–15, center 70–80% rear.
    - FH6Guide: front accel 25%, rear accel 30–40%.
  - **The AWD front accel figures disagree wildly (25–28% vs 80–95%).**
  - FWD: Grindout front 80–95% / 5–10%. For comparison, an FH5 forum guide gives FWD 10–50% / about 0% ([Forza forums FH5 guide](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843), search excerpt).
  - Drift RWD: 80–100% accel ([ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)); 95–100% accel / 10–40% decel ([Grindout](https://grindout.com/forza-6/guides/tuning)). FH6Guide instead gives rear accel 15–20% / decel 30%+ for drift ([FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)). That is a sharp disagreement.
- **FH6 (community), centre balance:**
  - Longer-wheelbase cars tolerate up to about 90% rear; shorter ones sit best around 70–80%. Rally 65–75% and cross-country 55–65%. Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
  - Another FH6 blog links a "heavy" feel to too much front torque and recommends 75–85% rear. Source: [DTGRE FH6 Differential guide, 2026-05](https://www.dtgre.com/2026/05/forza-horizon-6-differential-tuning-guide-2026-understeer-fix.html), search excerpt only, low-authority.
  - A dissenting forum opinion (older game, hedged "IIRC"): excessive rear torque can cause understeer without traction control. Source: [AWD Differentials and reducing understeer](https://forums.forza.net/t/awd-differentials-and-reducing-understeer/31881), search excerpt.
  - FH5 guidance: fix exit understeer on AWD by raising the centre rear bias and rear accel and lowering front accel. Source: search excerpt attributed to [Forza forums FH5 guide](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843)
- **FH5 (not yet confirmed for FH6), general rules:**
  - Accel lock mainly affects exit traction; decel affects off-throttle and braking, i.e. entry stability.
  - Starting points: RWD 50–90% accel / 10–15% decel.
  - Source: [Forza forums: Optimizing Performance Through Car Tuning in FH5](https://forums.forza.net/t/optimizing-performance-through-car-tuning-in-forza-horizon-5/768843) (search excerpt)
- **FH6-specific changes (community, unverified):**
  - The AWD diff page now shows separate Front, Rear and Center sections; ForzaFire contrasts this with a single centre value in earlier games. (FH5 already had front/rear accel/decel plus centre on AWD race diffs, so this "change" claim is doubtful and needs checking.)
  - The Race diff now costs a small amount of PI on some cars (usually 0 PI in FH5).
  - Some chassis get a Rally/Off-Road diff.
  - Classes rebalanced: A caps at 700.
  - Source: [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
  - Grindout adds a new "Mechanical Balance" stat. Source: [Grindout](https://grindout.com/forza-6/guides/tuning)

### Inferences
- Animation for accel lock: two rear wheels on a curve.
  - 0% lock: the inside wheel spins up and smokes, so drive is lost.
  - High lock: both wheels are tied together. The car pushes straight at first; with more throttle the whole rear breaks loose (power oversteer).
- Decel lock: on lift-off, a low setting lets the rear wheels rotate independently, so the car turns in freely (lift-off rotation). A high setting ties them together, so the car feels stable or pushes.
- Centre balance animation: a torque bar split front/rear. Moving it rearward makes the car behave more like a RWD car: less push, more rotation on exit.
- FWD: high front accel lock improves exit traction but drags the nose wide (torque steer / understeer). Low decel helps turn-in, matching the real-world 1-way FWD behaviour.

### Gaps
- No official FH6 statement on the diff model or the direction of the centre balance number. Every FH6 source I fetched says % = rear, but none is official.
- I found no Arabic-language Forza tuning guide covering these settings: the Arabic search returned only English pages ([search returned Red Bull FH4 and Traxion only](https://www.redbull.com/us-en/forza-horizon-4-tuning-guide)).
- I did not cover YouTube in this pass (no youtube-captions lane was run). Tuning videos (e.g. FH6 tuning tutorials) could resolve the brake-label and Aero Balance direction disputes visually.
- The FH6 claims about the brake label fix, the Aero Balance direction, and the separate AWD Front/Rear/Center sections each need an in-game check.
