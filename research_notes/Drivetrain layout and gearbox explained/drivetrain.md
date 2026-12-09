# Drivetrain layout (RWD, FWD, AWD/4WD): how it changes how a car drives

Researched 2026-12-09. Public sources only. Two pages blocked automated access (Hagerty AWD explainer, Sheffield Hallam paper by Lenzo et al.), so they were **not read** and are not cited for content. Forza-specific claims come from third-party guides and community forums. **No official Playground Games or Forza Support page on drivetrain conversions was found for FH5 or FH6.**

Video sources (captions read with yt-dlp):
- "Front Engine Cars - FWD vs RWD vs AWD", Engineering Explained, 2014-12-28: https://www.youtube.com/watch?v=5p4NiX4A8hw
- "انظمة الدفع في السيارات, أمامي ,خلفي, رباعي ودفع كلي ؟ ما هي الفروقات بينهم", Ahmed Salam, 2022-05-13: https://www.youtube.com/watch?v=CHYSp0QbkOk
- "أيهما أفضل.. الدفع الأمامي أم الدفع الخلفي ؟", CarTech, 2023-04-13: https://www.youtube.com/watch?v=27h_HQrACBU

## 1. Physically: which wheels drive, and how power gets there

### Takeaway
FWD drives the front wheels, which also steer. RWD sends power back to the rear wheels, usually through a driveshaft. AWD/4WD drives both axles. Full-time systems use a centre differential. On-demand systems use a clutch or viscous coupling to engage the second axle. Part-time 4WD locks both axles together and is meant only for loose surfaces.

### Cited Findings
- Layouts are grouped by where the engine or motors sit and which wheels they drive: FF, FR, MR, RR, and four-wheel layouts F4, M4, R4 and dual-motor — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- FF (front engine, front-wheel drive) "is the most common layout for cars since the late 20th century" — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- FR (front engine, rear-wheel drive) "was the traditional automobile layout for most of the 20th century" — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- MR places the engine just ahead of the rear axle, behind the passenger compartment, for low moment of inertia and favourable weight distribution. RR places the engine's centre of mass between the rear axle and the rear bumper — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- In FWD the front wheels both move and steer the car. The rear wheels get no engine torque and only help with braking — [Ahmed Salam (Arabic), YouTube](https://www.youtube.com/watch?v=CHYSp0QbkOk)
- FWD removes the need for a central tunnel or extra chassis height for a driveshaft — [Wikipedia: Front-engine, front-wheel-drive layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)
- Front-engine RWD and AWD cars have a driveshaft running to the back, which creates a "drive shaft hump" in the cabin — ["Front Engine Cars - FWD vs RWD vs AWD", Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- Transaxle example: the Corvette places the transmission at the rear with the differential to reach about 50/50 weight distribution — ["Front Engine Cars - FWD vs RWD vs AWD", Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw). The Nissan GT-R (2008) has a rear-mounted transaxle, and its AWD "requires two drive shafts", one to the transaxle and one to the front wheels — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- FMR variant (engine behind the front axle): moving the engine mass rearward aids front/rear weight distribution and reduces moment of inertia. Examples are the Jaguar E-Type, Corvette (C2 to C7) and Dodge Viper — [Wikipedia: Front-engine, rear-wheel-drive layout](https://en.wikipedia.org/wiki/Front-engine,_rear-wheel-drive_layout)
- **Full-time AWD** "drive[s] both front and rear axles at all times via a center (interaxle) differential", which lets the axles turn at different speeds — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- **Part-time 4WD** has no centre differential. Its systems "require driver intervention to couple and decouple the secondary axle", so it should be used only on loose or off-road surfaces. A locked centre causes driveline wind-up on dry pavement — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- **On-demand AWD** normally drives one axle and engages the second only when needed, through a passive or active coupling. Multi-plate clutch (Haldex-type) systems are used in the Audi A3/TT quattro and BMW xDrive, among others — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- Viscous couplings transfer torque in proportion to slip. The Lamborghini Murciélago uses one to drive the front wheels when the rears slip — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- Ferrari's 4RM uses independent Haldex-type clutches with no differential and sends "at most 20%" of torque to the front — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- **Torque split:** bevel-gear centre diffs split 50:50, while planetary diffs can be asymmetric. Examples are BMW 37/63 (1980s), Porsche Cayenne 38/62 and Jensen FF about 40/60 (front/rear) — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- **Naming:** "AWD" vs "4WD" reflects marketing as much as engineering. SAE J1952 prefers "AWD" for all of them, and in North America "4WD" usually means an off-road system with a transfer case — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- Dual-motor EV AWD drives each axle with its own motor, which "eliminates the need of a drive shaft" — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)

### Inferences
- For the animation, the power paths can be drawn as: FWD is a short path from engine to front wheels. FR runs a long driveshaft down the middle to the rear diff. AWD splits power at a centre diff or clutch into two shafts. Part-time 4WD is the same picture with a lock icon and no centre diff.

### Gaps
- No Wikipedia or motoring source read here describes a *front-engine transaxle* in detail beyond the Corvette and GT-R examples.

## 2. Weight transfer under acceleration; FWD traction loss; torque steer

### Takeaway
Accelerating shifts load from the front tyres to the rear. That helps RWD, keeps AWD strong because every tyre is driven, and unloads FWD's driven wheels. That is why powerful cars are rarely FWD. Torque steer is a steering pull under power, mostly in powerful transverse-engine FWD cars.

### Cited Findings
- Under acceleration, weight transfers toward the rear (the car squats). Under braking it transfers forward (nose dive) — [Wikipedia: Weight transfer](https://en.wikipedia.org/wiki/Weight_transfer)
- Formula: ΔW_front = a·h·m / b (a = longitudinal acceleration, h = centre-of-mass height, m = mass, b = wheelbase) — [Wikipedia: Weight transfer](https://en.wikipedia.org/wiki/Weight_transfer)
- "The acceleration itself causes the front wheels' traction to decrease", which is why powerful cars are rarely FWD and why RWD/AWD is typical for sports cars — [Wikipedia: Weight transfer](https://en.wikipedia.org/wiki/Weight_transfer)
- FWD: weight moving rearward unloads the front wheels, which "caps usable power" in high-performance cars — [Wikipedia: FF layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)
- FWD has good initial traction from a stop because engine weight sits on the driven wheels. Accelerating hard moves load to the rear, so wheel slip can follow — ["Front Engine Cars - FWD vs RWD vs AWD", Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- RWD: load transfer under acceleration adds load on the rear tyres, increasing grip for acceleration — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- AWD: all of the car's weight is always on driven wheels, so maximum acceleration is "pretty much always possible" on almost any surface — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- Torque steer is "an unintentional pull in the steering caused by engine torque", most noticeable in high-power FWD cars under hard acceleration. It comes from differing forces at the left and right driven contact patches — [Wikipedia: Torque steer](https://en.wikipedia.org/wiki/Torque_steer)
- A key cause is unequal driveshaft length. "The problems associated with unequal-length driveshafts are endemic to the transverse engine layout." Other causes include engine movement, suspension geometry (scrub radius), worn bushings and μ-split surfaces — [Wikipedia: Torque steer](https://en.wikipedia.org/wiki/Torque_steer)
- RWD cars feel the reaction too, but it doesn't reach the steering wheel — [Wikipedia: Torque steer](https://en.wikipedia.org/wiki/Torque_steer)
- Mitigations include equal-length driveshafts via an intermediate shaft, matched torsional stiffness, sending part of the torque to the rear (full-time AWD) and calibrated EPS. Limited-slip differentials can worsen it unless the suspension is designed for them — [Wikipedia: Torque steer](https://en.wikipedia.org/wiki/Torque_steer)

### Inferences
- In the animation, a load arrow moving rearward on launch shows the main idea: the rear tyre patches grow, and the front patches shrink.

### Gaps
- No measured launch-time comparison (same car in FWD/RWD/AWD form) was found.

## 3. Handling tendency: power-oversteer, understeer, AWD and torque split

### Takeaway
FWD tends to understeer because the front tyres accelerate, steer and do most of the braking. RWD can be steered with the throttle (power oversteer). AWD has the most traction and usually leans toward understeer. Sending more torque to the rear, or vectoring it to the outer rear wheel, reduces that understeer.

### Cited Findings
- FWD cars tend to understeer on slippery curves, and hard acceleration reduces the grip left for cornering — [Wikipedia: FF layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)
- In FWD, the front tyres do the accelerating, most of the braking and all the steering. When they are overloaded they slip and the car understeers. Front-heavy weight gives a poor moment of inertia — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- Front-engine cars are front-heavy and more prone to understeer, which is generally considered safer than oversteer — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- "If a rear-wheel-drive vehicle has enough power to spin the rear wheels, it can initiate oversteer at any time." Once the rear tyres lose grip they are "relatively free to swing laterally" — [Wikipedia: Understeer and oversteer](https://en.wikipedia.org/wiki/Understeer_and_oversteer)
- Power distribution, brake bias and weight transfer decide which wheels lose traction first — [Wikipedia: Understeer and oversteer](https://en.wikipedia.org/wiki/Understeer_and_oversteer)
- Front-engine RWD is more prone to oversteer, especially with little weight on the rear. It splits the tasks: the front steers and brakes while the rear accelerates. It is also a good basis for drifting — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- Consumer-facing summary: front-drive cars tend to understeer when entering a corner too fast, and RWD's rear can slide when there is more power than traction (summarised from [Kia UK](https://kia.com/uk/about/news/rwd-vs-fwd-vs-awd) and [CarGurus](https://www.cargurus.com/Cars/articles/front-wheel-drive-vs-rear-wheel-drive) via search results; the pages themselves were not read in full)
- Audi's RS Torque Splitter on the RS 3 can send up to 50% of drive torque to the rear and vector it to the outer wheel. Audi credits it with "increased agility and less understeer during dynamic cornering" — [Audi press release](https://www.audi.com/en/press-releases/getting-the-hang-of-itdrifting-with-torque-rear-in-all-wheel-and-rear-wheel-drive-14985)
- AWD vs RWD drifting (Audi): in the RS 3, the front axle is always driven, so oversteer is "more difficult to induce" but the drift is "easier to hold". The mid-engine RWD R8 "rotates faster", which makes drifts harder to hold — [Audi press release](https://www.audi.com/en/press-releases/getting-the-hang-of-itdrifting-with-torque-rear-in-all-wheel-and-rear-wheel-drive-14985)
- Asymmetric rear-biased centre diffs exist in production, for example Porsche Cayenne 38/62 and BMW 37/63 — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- AWD helps acceleration more than braking or steering, and tests cited by Wikipedia found it does not improve braking on snow — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)

### Inferences
- "AWD usually understeers" is well supported by game guides and implied by Audi's marketing of torque vectoring as an understeer fix. No neutral engineering source read here states it as a general rule, so the page should phrase it as "often" or "tends to".

### Gaps
- Academic studies on torque distribution and understeer (Lenzo et al., Sheffield Hallam; Eberhart, TU Wien; Klomp, Chalmers) appeared in search results, but one was blocked and the others were not read. Search snippets were contradictory: one said RWD understeered *more* than AWD in a steady-state steering pad test. Do not cite them without reading them.
- A Milliken (*Race Car Vehicle Dynamics*) quote was not found in a quotable secondary source.

## 4. Trade-offs: weight, packaging, cost, efficiency, rain/snow

### Takeaway
FWD is the lightest, cheapest and roomiest layout and does well in snow, but it is front-heavy and power-limited. RWD gives better balance and acceleration but adds a driveshaft, a cabin hump, cost and weaker loose-surface traction. AWD has the best traction everywhere but is heavier, less efficient and more expensive.

### Cited Findings
- FWD: roomy cabin and boot, ease of manufacturing, simple drivetrain, and good handling on snow, ice and mud. Its main drawback is weight distribution, with the heaviest part at one end. It is also poor for towing — [Wikipedia: FF layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)
- FWD is the lightest option with the fewest parts, short shafts and low drivetrain losses, so it is efficient and cheap. It also has good traction on dirt, snow and ice — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- FWD cars are generally better on fuel and emissions because of their lower weight, and they have fewer parts to fail — [Ahmed Salam (Arabic)](https://www.youtube.com/watch?v=CHYSp0QbkOk)
- RWD compared with FWD has more drivetrain loss (driveshaft), more weight, a cabin hump, higher cost and easier wheelspin on loose surfaces. It can turn more tightly because no driveshafts run to the front wheels — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- AWD adds a significant amount of weight, adds drivetrain losses at every wheel, keeps the hump and costs more — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw)
- AWD crossovers cost more and use more fuel — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- Dual-motor EVs usually have less range than single-motor versions with the same battery — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- Motorsport weight penalty: weight penalties eventually levied a "de facto ban" on the Skyline GT-R — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive)
- History: almost all cars were RWD until the late 1950s because it was easy to build, until the first true FWD car (the Mini) changed that. Rough global shares quoted in the video are about 45% FWD and 12% RWD (spoken figures, unverified) — ["أيهما أفضل.. الدفع الأمامي أم الدفع الخلفي ؟", CarTech](https://www.youtube.com/watch?v=27h_HQrACBU). The Mini of 1959 used a transverse engine driving the front wheels — [Wikipedia: FF layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)

### Gaps
- No exact figures were found for kilograms added by AWD or the efficiency penalty in percent. Leave numbers out unless a source is found.

## 5. Forza Horizon specifics (FH5 vs FH6)

### Takeaway
Both games let you change a car's drivetrain through the conversion upgrades. Guides agree that AWD launches best and is standard for dirt and drag, that RWD is the drift layout, and that FWD launches slowest but turns in well. The AWD swap costs PI and weight. **Every Forza claim below comes from third-party guides or players, not Playground Games.**

### Cited Findings
- **FH6 (official page):** conversions are found under "Upgrades & Tuning menu > Custom Upgrade > Body Kits and Conversions" (stated for engine swaps; the drivetrain section of that page was not confirmed) — [forza.net FH6 Engine Swaps List](https://forza.net/fh6engines)
- **FH6 (ForzaFire guide):** "FH6's AWD has a slight inherent understeer bias". AWD swaps are suggested for S1/S2 road, dirt and cross-country, and RWD swaps of AWD cars for drift or B–A class where AWD's PI cost outweighs traction. The guide advises leaving factory AWD cars (quattro, GT-R, Evo, WRX STI) alone — [ForzaFire FH6 Drivetrain Tuning Guide](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (ForzaFire):** AWD swap PI cost varies by car, for example "might cost 30 PI on one car and 80 PI on another" — [ForzaFire FH6 Drivetrain Tuning Guide](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (ForzaFire):** the Center Balance slider shows the percentage of torque sent to the rear. Its road AWD starting point is 70–85% rear to counter understeer, with up to about 90% on long wheelbases — [ForzaFire FH6 Drivetrain Tuning Guide](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (ForzaFire):** drag builds use AWD for launch traction. Drift "required" RWD with the race diff at 90–100% accel — [ForzaFire FH6 Drivetrain Tuning Guide](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- **FH6 (Mitch Cactus guide):** AWD gives strong launch and traction but adds weight and understeer. RWD offers better top-speed potential and PI efficiency but needs throttle control. FWD is light and quick to turn in, but weaker at launch and prone to understeer. "AWD improves launch, while RWD can produce stronger top-end speed." AWD swaps "can consume too much PI on a light B-class car" — [Mitch Cactus: FH6 Conversion Tuning](https://mitchcactus.co/blog/forza-horizon-6/forza-horizon-6-conversion-tuning/)
- **FH6 (search snippet only, page not read):** after an RWD-to-AWD conversion the car is already on Race Transmission as part of the package — [ForzaFire FH6 Drivetrain Tuning Guide via search](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide). Needs verification.
- **Series guide (game version not specific):** AWD gives better launch and corner-exit acceleration but adds weight and can inflate PI. FWD launches slower than RWD and much slower than AWD but turns in better (search summary of [ForzaFire Conversion Tuning Guide](https://www.forzafire.com/guides/conversion-tuning-guide); page not read in full)
- **FH5 (community):** players argue AWD swaps dominate online racing and make cars drive alike. Others say well-tuned RWD/FWD can still win, and AWD helps high-power cars at the start of short races — [Forza forums: Remove drivetrain swaps](https://forums.forza.net/t/remove-drivetrain-swaps/534512), [page 2](https://forums.forza.net/t/remove-drivetrain-swaps/534512?page=2). FH5 drift: RWD is the ideal drivetrain for drifting — [Pro Game Guides](https://progameguides.com/forza-horizon-5/how-to-drift-in-forza-horizon-5-tips-car-choice-and-tuning/)
- **FH6 community:** a forum thread titled "Drivetrain swaps ruin tuning; 6 needs to ditch them" shows the AWD-swap debate continuing into FH6 — [Forza forums](https://forums.forza.net/t/drivetrain-swaps-ruin-tuning-6-needs-to-ditch-them/818020). The thread redirected and could not be read.

### Inferences
- "AWD = best launch, RWD = drift, FWD = slow launch but sharp turn-in" is consistent across FH5 and FH6 guides. Treat it as community consensus, not official.

### Gaps
- **FH5-only / unconfirmed for FH6:** the AWD-swap dominance debate in online races is documented for FH5. For FH6 only a thread title was seen.
- No official statement on drivetrain swap rules, PI cost formula, or FH6 physics changes for AWD was found.
- One bossdown.com FH6 AWD guide returned an unrelated login page.

## 6. Example cars per layout (examples only)

### Cited Findings
- FF: Mini (1959, transverse engine) — [Wikipedia: FF layout](https://en.wikipedia.org/wiki/Front-engine,_front-wheel-drive_layout)
- FR / FMR: Chevrolet Corvette (rear transaxle, about 50/50) — [Engineering Explained](https://www.youtube.com/watch?v=5p4NiX4A8hw); Jaguar E-Type, Dodge Viper — [Wikipedia: FR layout](https://en.wikipedia.org/wiki/Front-engine,_rear-wheel-drive_layout)
- RR: Porsche 911 (RR since 1963; AWD added in 1989) — [Wikipedia: Car layout](https://en.wikipedia.org/wiki/Car_layout)
- MR: Audi R8 V10 GT RWD — [Audi press release](https://www.audi.com/en/press-releases/getting-the-hang-of-itdrifting-with-torque-rear-in-all-wheel-and-rear-wheel-drive-14985)
- AWD: Audi quattro (1980, permanent AWD road car) and Nissan GT-R (transaxle, two driveshafts) — [Wikipedia: Four-wheel drive](https://en.wikipedia.org/wiki/Four-wheel_drive); Audi RS 3 (torque-splitter AWD) — [Audi press release](https://www.audi.com/en/press-releases/getting-the-hang-of-itdrifting-with-torque-rear-in-all-wheel-and-rear-wheel-drive-14985)

### Gaps
- Popular FWD performance examples such as the Honda Civic Type R and VW Golf GTI were not confirmed in a source read here.
