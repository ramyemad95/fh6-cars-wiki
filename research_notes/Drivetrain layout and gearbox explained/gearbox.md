# Gearboxes explained: why cars have gears, how each type works and shifts, shift times, gear-count history, Forza Horizon settings

Research date: 2026-12-09. Public sources only; no bot-evasion tools used. YouTube transcripts were pulled with the youtube-captions skill (auto-captions; numbers spoken in videos are flagged where they matter).

## 1. Why a car needs gears (power band, ratio = torque multiplication vs speed, final drive, rpm drop after upshift)

### Takeaway
A combustion engine only makes strong power in a fairly narrow rpm range, and one fixed ratio cannot give both a strong launch and a relaxed highway cruise; low gears trade wheel speed for wheel torque, high gears do the reverse, and the gearbox ratio is multiplied by the final drive. Electric motors work over a much wider rpm range, which is why most EVs get by with one reduction gear.

### Cited Findings
- The power band of an engine or motor is "the range of operating speeds under which the engine or motor is able to output the most power"; for a gasoline car engine it typically starts around midrange speeds (about 4,000 rpm), where peak torque is produced. — [Wikipedia: Power band](https://en.wikipedia.org/wiki/Power_band)
- The aim of gear selection is to keep the engine inside that band; a narrower band needs more, closer-spaced gears. A CVT can also get around a narrow power band by holding the engine at its best speed. — [Wikipedia: Power band](https://en.wikipedia.org/wiki/Power_band)
- An engine has a "relatively narrow operating range where it works most efficiently." With a single fixed gear, a ratio good for highway cruising gives weak starts, and a ratio good for quick acceleration spins the engine too fast at highway speed. — [Motor1: Why your car needs a transmission](https://motor1.com/features/816412/why-your-car-needs-a-transmission/)
- Lower gears give mechanical advantage: more torque at the wheels while the wheels turn more slowly. First gear lets the car pull away without the engine making huge torque itself. Higher gears multiply torque less and let the engine run at lower rpm for a given road speed. — [Motor1](https://motor1.com/features/816412/why-your-car-needs-a-transmission/)
- Many gears (e.g. in heavy trucks) keep "the engine speed within the optimal power band for all typical road speeds." — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- Without a clutch to decouple engine and gearbox, "the engine would stall any time the vehicle stopped." — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- Final drive: the overall ratio is the gearbox ratio multiplied by the differential (final drive) ratio; the gap between consecutive gear ratios sets how far rpm drops from one gear to the next. (Enthusiast forum, not an authoritative source.) — [HP Academy forum: transmission/final drive gear ratios and power band](https://www.hpacademy.com/forum/data-analysis-fundamentals/show/lets-talk-transmissionfinal-drive-gear-ratios-and-power-band/)
- Real-car example of a final drive: Hyundai's 8-speed N DCT uses two final drive ratios, 2.714 for gears 3, 4, 7, 8 and 3.800 for gears 1, 2, 5, 6 and reverse (numbers from auto-captions). — [Manual vs Dual Clutch - What's The Best Transmission?, Engineering Explained (YouTube, 2020)](https://www.youtube.com/watch?v=oQQ3nfIf6EE)
- Porsche Taycan illustrates "ratio" plainly: in first gear "roughly 15 revolutions of the motor represent one revolution of the wheel"; second gear is "around 8:1". — [Porsche Newsroom: The powertrain](https://newsroom.porsche.com/en/products/taycan/powertrain-18555.html)
- EVs: electric motors make strong torque from very low speed and work across a much wider rpm range, so most EVs use a single-speed reduction gearbox; some performance EVs use two speeds (Porsche Taycan rear axle). — [Motor1](https://motor1.com/features/816412/why-your-car-needs-a-transmission/)
- EV motors can spin up to around 20,000 rpm while gas engines usually redline around 6,000 rpm; Jalopnik (citing Engineering Explained) works an example where, at the same ratio, a 20,000-rpm motor reaches about 140 mph and a 6,000-rpm engine only about 42 mph. — [Jalopnik: Why most electric cars don't need a traditional transmission](https://www.jalopnik.com/1938058/ev-no-transmission-explained/); see also [Motor1: Why do EVs have one gear](https://motor1.com/features/807388/why-do-evs-have-one-gear/)
- An electric motor delivers max torque from zero rpm, then roughly constant max power at higher speeds, so one ratio covers most driving. — [The Autopian: How electric motors killed the transmission](https://www.theautopian.com/how-electric-motors-killed-the-transmission/)

### Inferences
- Why rpm drops after an upshift: at a fixed road speed the engine rpm is proportional to the overall ratio (gear x final drive). Moving to a numerically lower ratio therefore drops rpm by the ratio of the two gears (e.g. going from a 2.0 gear to a 1.5 gear drops rpm to 75% of what it was). This follows from the ratio definitions above; I did not find a single authoritative page that states it in those words, so cite it as a worked example rather than a quote.
- For the animation: "short" gear = big number = more wheel torque, less top speed; "tall" gear = small number = less torque, more speed. Final drive scales all gears at once (this is exactly what Forza's Final Drive slider does, see section 5).

### Gaps
- Two pages I tried for a clean textbook statement of torque multiplication (x-engineering.org/gear-ratio and Wikipedia "Transmission (mechanical)") returned 404; no How a Car Works page was fetched. A formula-level citation (wheel torque = engine torque x gear ratio x final drive x efficiency) still needs a primary source.
- No authoritative source found giving typical idle/redline rpm numbers beyond the ~6,000 rpm redline figure in the EV articles.

## 2. How each gearbox type works and how it shifts

### Takeaway
Manuals, DCTs, automated manuals and sequentials all use fixed gear pairs and differ in how the gear is swapped and who works the clutch; torque-converter automatics use planetary gearsets locked by clutches/bands; CVTs replace gears with two variable-diameter pulleys; most EVs use one fixed reduction gear.

### Cited Findings
**Manual (H-pattern, clutch pedal, synchros)**
- Flywheel on the crankshaft; clutch disc clamped between flywheel and pressure plate; the pedal connects/disconnects engine and gearbox. Most car gearboxes have input shaft, countershaft (layshaft) and output shaft; the gears are in constant mesh, and a dog clutch moved by a selector fork (linked to the gear lever) locks the chosen gear to the shaft. — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- Synchromesh uses cone-shaped synchronizer rings to match the speed of the shaft and the selected gear before engagement, so the driver does not need to double-clutch. — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- Shift sequence: press clutch (power to wheels cut), move the collar from one gear to the next, release clutch. — [Manual vs Dual Clutch, Engineering Explained](https://www.youtube.com/watch?v=oQQ3nfIf6EE); and the drive wheels get no power during that gap, felt as a lull in acceleration — [Working of Dual Clutch Transmission (DSG), Sabin Civil Engineering (YouTube)](https://www.youtube.com/watch?v=lFAtc-zOKZs)
- While the clutch is in, the car is not just coasting but decelerating (aero drag, rolling resistance). — [Engineering Explained, oQQ3nfIf6EE](https://www.youtube.com/watch?v=oQQ3nfIf6EE)
- Manual advantages per Engineering Explained: lighter (Veloster N manual about 140 lb lighter than the DCT car), cheaper (DCT a $1,500 option, 2021 US), can be bump-started, efficient (no torque converter), more engaging. — [Engineering Explained, oQQ3nfIf6EE](https://www.youtube.com/watch?v=oQQ3nfIf6EE)

**Torque-converter automatic**
- Uses planetary gearsets instead of a manual's shafts-and-gears layout; internal clutches, friction bands or brake packs hold parts of the gearsets to make each ratio. — [Wikipedia: Automatic transmission](https://en.wikipedia.org/wiki/Automatic_transmission)
- A torque converter (fluid coupling before the 1960s) replaces the friction clutch between engine and gearbox. A pump pressurises ATF and a valve body routes it to the clutches/bands; older units used a governor and spring valves, newer ones use solenoids run by a TCU/ECU. — [Wikipedia: Automatic transmission](https://en.wikipedia.org/wiki/Automatic_transmission)
- Lock-up torque converters (common from the 1980s) improved fuel economy; conventional automatics are 86–94% efficient. — [Wikipedia: Automatic transmission](https://en.wikipedia.org/wiki/Automatic_transmission)
- The torque converter slips whenever input and output speeds differ, generating heat and lowering efficiency. — [Sabin Civil Engineering, lFAtc-zOKZs](https://www.youtube.com/watch?v=lFAtc-zOKZs)

**Dual-clutch (DCT: Porsche PDK, VW DSG, etc.)**
- One clutch drives the odd gears, the other the even gears; the box pre-selects the next gear on the idle shaft, and a shift is one clutch opening as the other closes, so torque to the wheels is not interrupted. Clutches can be wet or dry. — [Wikipedia: Dual-clutch transmission](https://en.wikipedia.org/wiki/Dual-clutch_transmission)
- Porsche: PDK = "Porsche-Doppelkupplungsgetriebe"; each clutch has its own shaft; sensors predict and pre-select the next gear; a shift takes "a fraction of a second" with no power interruption; the ECU can switch between up- and downshift almost instantly. First Porsche road car with PDK: 2008 911 (997). Raced in the 962C (1986 World Sports-Prototype Championship win). — [Porsche: What is PDK?](https://www.porsche.com/stories/innovation/what-is-pdk/)
- Porsche 718 Cayman: PDK 0–100 km/h 4.9 s vs 5.1 s six-speed manual; WLTP 8.6 vs 9.1 l/100 km. — [Porsche: What is PDK?](https://www.porsche.com/stories/innovation/what-is-pdk/)
- First mass-production DCT car: 2003 VW Golf R32 (BorgWarner). Concept dates to Adolphe Kégresse, 1939. Porsche PDK prototype in a 956 in 1983, raced in the 1985 962C. Bugatti Veyron (2005) 7-speed DCT. VW claims its DQ200 7-speed dry DCT is 6% more economical than a 6-speed manual and 20% more than a hydraulic automatic. — [Wikipedia: Dual-clutch transmission](https://en.wikipedia.org/wiki/Dual-clutch_transmission)
- DCT weak spot: Acura added a torque converter to its 2015 TLX 8-speed DCT to eliminate "jolting and shuddering sometimes found in DCTs at low speed." — [Wikipedia: Dual-clutch transmission](https://en.wikipedia.org/wiki/Dual-clutch_transmission)
- Engineering Explained walk-through: first gear on clutch A while second is already engaged on shaft B; shifting = swapping clutches, "you never actually lose torque." Hyundai N DCT uses wet multi-plate clutches for durability and torque capacity. — [Manual vs Dual Clutch, Engineering Explained](https://www.youtube.com/watch?v=oQQ3nfIf6EE)
- Arabic-language explainer (Iraqi dialect) also traces the type to the 2003 Golf R32 DSG and notes each maker brands it differently. — [ماذا تعرف عن ناقل الحركة (الكير) دبل كلتج؟ الشرح المفصل | DCT-DSG, Ahmed Salam (YouTube, 2023)](https://www.youtube.com/watch?v=xxIgKz48LIA). A second Arabic (Gulf dialect) video lists brand names (Porsche PDK, Ford PowerShift, Mercedes SpeedShift DCT) and says BMW moved away from DCT — [YouTube 3-ZiBUXvqMA (title not captured)](https://www.youtube.com/watch?v=3-ZiBUXvqMA); its claims of ~6% better 0–100 and 6–10% better fuel use than an automatic are unsourced YouTuber figures, do not use.

**Automated manual / single-clutch (BMW SMG, Ferrari F1, Lamborghini e-gear / ISR, Alfa Selespeed, Lexus LFA ASG)**
- An AMT is a conventional manual gearbox with actuators working the clutch and/or shifts, run by a control unit; electro-hydraulic actuators are faster and take more torque. Examples: Ferrari F355 "F1" (1997), BMW SMG (E36 M3 1997; SMG-II E46 M3 2000; SMG-III E60 M5 2004), Lamborghini e-gear (Murciélago/Gallardo), Lamborghini ISR (Aventador, 2011), Alfa Romeo Selespeed (156, 1999), Lexus LFA ASG (2010). The article has internal date conflicts (e.g. Selespeed 1996 vs 1999, F1 system 1994 vs 1997). — [Wikipedia: Automated manual transmission](https://en.wikipedia.org/wiki/Automated_manual_transmission)
- "During the 2010s, AMTs were largely replaced by the increasingly widespread dual-clutch transmission," though cheap AMTs remain in small cars in Europe and India. — [Wikipedia: Automated manual transmission](https://en.wikipedia.org/wiki/Automated_manual_transmission)
- Because a typical AMT has a single clutch, engine power is briefly interrupted during each gear change. — [Motor1: What is an automated manual transmission](https://motor1.com/features/815089/what-is-an-automated-manual-transmission-how-it-works/); owners report jerkiness especially 1st to 2nd, newer AMTs smoother — same source as summarised by search; see also [Jalopnik: single vs dual-clutch](https://jalopnik.com/2047813/difference-between-single-and-dual-clutch-transmission/)

**Sequential (racing, dog engagement)**
- Unsynchronized, uses dog clutches instead of synchromesh, giving faster shifts than a conventional manual. The lever ratchets a shift drum whose machined tracks move the selector forks; you can only go to the next or previous gear (no skipping, no wrong gear). Clutch only needed to start from rest. — [Wikipedia: Sequential manual transmission](https://en.wikipedia.org/wiki/Sequential_manual_transmission)
- Rare in road cars "due to the high rate of wear and abrupt shifting action." Race history: Porsche Type 360 Cisitalia (1946); paddle-shifted Ferrari 640 F1 (1990); Peugeot 905 (1990) first modern lever sequential; NASCAR Gen-7 5-speed sequential (2022). — [Wikipedia: Sequential manual transmission](https://en.wikipedia.org/wiki/Sequential_manual_transmission)

**CVT**
- A belt or chain runs between two variable-diameter pulleys made of cone halves; moving one pulley's halves together and the other's apart changes the ratio, with both adjusting together to keep belt tension. Lets the engine run at a constant speed while road speed varies; lower fuel use than conventional automatics; belt design about 88% efficient; higher-torque cars need a chain. First mass-production CVT car: 1958 DAF 600 (Variomatic). Subaru Justy ECVT (1987); Nissan Xtronic pulley CVTs from 2003; 2019 Toyota Corolla CVT adds a physical "launch gear" below 40 km/h. — [Wikipedia: Continuously variable transmission](https://en.wikipedia.org/wiki/Continuously_variable_transmission)
- No set number of gears; "infinite" ratios, smooth continuous acceleration without the jolt of a shift; harder to apply to powerful engines. — [Continuously Variable Transmission - Explained, Engineering Explained (YouTube, 2011)](https://www.youtube.com/watch?v=SQLeKdZWGI4)
- Belt is the weakest part and limits torque capacity; reverse is done with a planetary set and two clutch packs. — [Understanding CVT!, Sabin Civil Engineering (YouTube, 2016)](https://www.youtube.com/watch?v=PEq5_b4LWNY)

**Single-speed EV reduction gear and the Taycan two-speed**
- Taycan front axle: single-speed coaxial planetary gear, about 8:1. Rear axle: Porsche-developed two-speed on three shafts; two spur-gear stages give 2nd gear (~8:1) and a shiftable planetary set gives a very short 1st (~15:1). 1st is used mainly in Sport/Sport Plus (with Launch Control), held "for a relatively long time," then shifts to 2nd with overboost; 2nd gives efficiency and the 260 km/h top speed; rear wheel torque almost 12,000 Nm. — [Porsche Newsroom: The powertrain](https://newsroom.porsche.com/en/products/taycan/powertrain-18555.html)
- At its time of writing, Edmunds named the Taycan and Audi e-tron GT as the only EVs with two-speed transmissions. — [Edmunds: Do electric cars have transmissions?](https://edmunds.com/electric-car/articles/do-electric-cars-have-transmissions.html) (claim date-dependent; check before using as "only")

### Inferences
- A clean animation taxonomy: (a) who presses the clutch (driver: manual; computer: AMT, DCT; none/fluid: torque-converter auto; none: CVT, EV); (b) is drive cut during the shift (yes: manual, AMT, sequential-with-lift; no: DCT, torque-converter auto, CVT, EV single-speed has no shift).

### Gaps
- No Animagraffs or How a Car Works transcripts were pulled (time budget); torque-converter animation detail rests on Wikipedia only.
- No primary BMW or Lamborghini page fetched for SMG/ISR mechanics.

## 3. Sourced shift-time figures

### Takeaway
Published figures put good DCTs and race-mode AMTs at roughly 40–150 ms, ZF says DCTs generally 100–300 ms, and a human manual shift around half a second to a second; makers define "shift time" differently, so compare with care.

### Cited Findings
- Wikipedia's Shift time table (each row cited to its own source there): McLaren 675LT 7-speed SSG DCT 40 ms; Lamborghini Aventador ISR (AMT) 50 ms; Ferrari 430 Scuderia F1 (AMT) 60 ms; Maserati GranTurismo MC Stradale (AMT, Race) 60 ms; BMW M5 E60 SMG III (AMT) 65–250 ms; Ferrari FXX (AMT) 80 ms; Shelby GT500 Tremec DCT 80 ms; Bugatti Veyron DSG 100 ms; Mercedes-AMG GT SpeedShift DCT 100 ms; Lexus LC 500 Aisin 10-speed torque-converter auto 120 ms; Renault Clio RS 200 EDC DCT <120 ms (Race); Camaro ZL1 10L90 auto ~150 ms; Ferrari Enzo (AMT) 150 ms; Nissan GT-R DCT 150 ms (R mode); Lexus LFA ASG (AMT) 150 ms. The page also cites ZF for DCT shifts of 100–300 ms. — [Wikipedia: Shift time](https://en.wikipedia.org/wiki/Shift_time)
- Caveat: the Enzo 150 ms row is cited to a paultan.org article about VW DSG, which does not seem to match; the page's "average manual driver 500 ms–1 s" figure is marked citation needed. — [Wikipedia: Shift time](https://en.wikipedia.org/wiki/Shift_time)
- BMW SMG-III: 65 ms in its most aggressive mode. — [Wikipedia: Automated manual transmission](https://en.wikipedia.org/wiki/Automated_manual_transmission)
- Hyundai N DCT: under 200 ms, vs "half a second to a second" for a manual shift; Veloster N 0–100 km/h 5.6 s (DCT, launch control) vs 6.1 s (manual). — [Manual vs Dual Clutch, Engineering Explained (sponsored by Hyundai)](https://www.youtube.com/watch?v=oQQ3nfIf6EE)
- Sequential race box: "usually 5 milliseconds or less" — stated uncited on [Wikipedia: Sequential manual transmission](https://en.wikipedia.org/wiki/Sequential_manual_transmission). Treat as unverified.
- Porsche PDK: no official ms figure found on Porsche's own page ("a fraction of a second"). — [Porsche: What is PDK?](https://www.porsche.com/stories/innovation/what-is-pdk/). Forum claims (<100 ms PDK-S; 918 Spyder <50 ms in Race citing a service manual) are unverified — [Rennlist PDK-S vs PDK](https://rennlist.com/forums/991-gt3-gt3rs-and-911r/861154-pdk-s-vs-pdk.html); [Rennlist PDK: Turbo S vs GT3 vs 918](https://rennlist.com/forums/991-turbo/892180-pdk-turbo-s-vs-gt3-vs-918-a.html)

### Inferences
- Shift time alone understates the DCT's gain: a DCT keeps torque flowing during the shift, while an AMT with a similar ms figure still has a torque gap (see section 2).

### Gaps
- No official Porsche PDK or VW DSG millisecond figure found. The "5 ms sequential" number has no source.

## 4. Why gear counts grew (3/4 → 5/6 → 8–10 speeds) and trade-offs

### Takeaway
Automatics went from 2–4 speeds (1940s–80s) to 5 (1989), 6 (2002), 7 (2003), 8 (2007), 9 (2013) and 10 (2017) speeds, mainly so a wider overall ratio spread (strong launch plus low-rpm cruising) can be covered with small steps that keep the engine near its best rpm; the costs are weight, complexity and more shifts.

### Cited Findings
- Automatic timeline: GM Hydra-Matic (1939/1940 MY) 4 speeds, first mass-produced automatic; Buick Dynaflow (1948), Powerglide (1950) 2 speeds; 3-speeds dominant by the late 1960s; 4-speeds common in the 1980s; first 5-speed Jatco 5R01 (1989, Nissan); first 6-speed ZF 6HP26 (2002, BMW 7 Series E65); first 7-speed Mercedes 7G-Tronic (2003); first 8-speed Toyota AA80E (2007); first 9-speed ZF 9HP (2013); first 10-speed Toyota Direct Shift-10A (2017, Lexus LC). — [Wikipedia: Automatic transmission](https://en.wikipedia.org/wiki/Automatic_transmission)
- Manual timeline: Panhard et Levassor 3-speed (1891); 1952 Porsche 356 first with synchromesh on all forward gears; most boxes 3–4 speeds until the late 1970s; 5-speeds widespread in the 1980s; first 6-speed 1967 Alfa Romeo 33 Stradale, more in the early 1990s (1990 BMW 850i, 1992 Ferrari 456); first 7-speed manual 2012 Porsche 911 (991). Many automatics now have more ratios than their manual equivalents. — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- Synchromesh date conflict within Wikipedia: invented 1919 (Earl Avery Thompson), first production use given as both 1928 and 1929 Cadillac. — [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission)
- ZF 8HP: launch claim of about 6% fuel saving vs ZF's optimised second-generation 6-speed (about 14% vs a 5-speed); first-generation ratio spread 7.0, widened to about 7.8 in gen 2 (2015) and up to 8.6 in gen 3. Wikipedia's ZF 8HP article instead claims 12% less fuel than the 6HP — sources conflict. — [New Atlas: ZF develops 8-speed automatic](https://newatlas.com/zf-develops-8-speed-automatic-transmission-for-passenger-cars/7188/); [paultan.org: ZF new 8HP](https://paultan.org/2015/01/20/zf-showcases-new-8hp-8-speed-automatic-detroit/); [ZF transmission brochure 2017 (PDF)](https://www.zf.com/public/org/zf_pkw_getriebebroschuere2017_de_web_72250.pdf); [Wikipedia: ZF 8HP](https://en.wikipedia.org/wiki/ZF_8HP_transmission)
- An SAE paper argues the optimum ratio spread for fuel efficiency is about 8 to 9. — [SAE 2015-01-1087](https://saemobilus.sae.org/content/2015-01-1087) (from search snippet; full paper not read)
- More gears allow both a wider spread and closer steps: the Hyundai 8-speed DCT's gears 1–3 are shorter than the 6-speed manual's, yet 8th is taller than the manual's 6th; more gears keep rpm nearer peak power. Adding many gears to a manual is cumbersome, easy in a DCT. — [Manual vs Dual Clutch, Engineering Explained](https://www.youtube.com/watch?v=oQQ3nfIf6EE)
- Wide spread lets an automatic give both good acceleration and low-rpm cruising (Wikipedia does not explicitly tie gear count to fuel economy). — [Wikipedia: Automatic transmission](https://en.wikipedia.org/wiki/Automatic_transmission)

### Inferences
- Trade-offs for the page: more gears = more weight/cost/complexity and more frequent shifts (and in Forza, each shift costs a fraction of a second, see section 5); fewer gears = bigger rpm drops between gears.

### Gaps
- Heavy-truck 8–25 gear counts are noted in [Wikipedia: Manual transmission](https://en.wikipedia.org/wiki/Manual_transmission) but not otherwise researched. No independent (non-maker) measurement of the fuel gain per added gear found.

## 5. Forza Horizon: transmission settings, gear count, race transmission upgrade (FH6 vs FH5)

### Takeaway
Three shifting modes (Automatic, Manual, Manual with Clutch) are confirmed in FH6 by third-party guides and are long-standing across the series; FH6 upgrade tiers Stock/Street/Sport/Race, with Sport unlocking Final Drive and Race unlocking per-gear ratios and a 6–10 speed choice, come from FH6 guides, not official Playground/Forza support pages.

### Cited Findings
- FH6 offers Automatic, Manual and Manual with Clutch; Manual with Clutch adds a separate clutch input. Set under Settings → Transmission, then check shift/clutch bindings. — [mitchcactus.co: FH6 Manual vs Automatic](https://mitchcactus.co/blog/forza-horizon-6/forza-horizon-6-manual-vs-automatic-which-transmission-setting-should-you-use/) (third-party guide)
- FH6 reward bonus claimed: Automatic 0%, Manual +5%, Manual with clutch +10%. — [ludo.guide: FH6 gear shift assist](https://www.ludo.guide/guide/forza-horizon-6/gear-shift-assist) (single third-party site; verify in game)
- FH6 transmission tiers: Stock and Street have no gearbox tuning; Sport unlocks a Final Drive slider scaling all ratios together; Race unlocks individual gear ratios (usually ~2–8 PI more than Sport); drivetrain-swapped cars come with Race transmission; Race lets you choose 6 to 10 speeds; added gears add weight; extra gears help keep high-torque engines in the powerband "but each shift costs a fraction of a second"; raising Final Drive shortens every gear (acceleration up, top speed down). — [ForzaFire: FH6 Drivetrain Tuning Guide](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide) (third-party, FH6-specific)
- Another FH6 guide: Sport transmission is enough when stock spacing works and only final drive needs changing; Race when rpm falls sharply after shifts or one gear is much longer than the rest. — [mitchcactus.co: FH6 Drivetrain Tuning](https://mitchcactus.co/blog/forza-horizon-6/forza-horizon-6-drivetrain-tuning/)
- FH5 (not FH6): shifting is under the Difficulty tab with Automatic / Manual / Manual with Clutch; on controller, Manual shifts with A/B. — [WhatIfGaming guide (FH5)](https://whatifgaming.com/?p=106524). A GTPlanet user says FH5 "recognizes the clutch but I can still shift without it." — [GTPlanet thread](https://www.gtplanet.net/forum/threads/wheel-controller-on-xbox-with-the-clutch-required.415718) **FH5-only, unconfirmed for FH6.**
- Players have long asked for a "realistic transmission" mode that matches each car's real gearbox type (i.e. Forza shifting does not model DCT vs torque-converter behaviour per car). — [Forza forums: Realistic Transmission Mode matching car gearbox](https://forums.forza.net/t/realistic-transmission-mode-matching-car-gearbox/818564) (feature request; did not read whether it is FH6-era)
- A claim that FH6 uses a "smart clutch"/DCT-style shift for hypercars appears only on gamer.org and is unclear and uncorroborated. — [gamer.org FH6 hidden secrets](https://www.gamer.org/forza-horizon-6-hidden-secrets-easter-eggs-smart-clutch-and-map-details-you-probably-missed/) — do not use.

### Inferences
- Because Forza's Race transmission lets any car run 6–10 speeds regardless of its real gearbox, the wiki should label the real car's gearbox (type and gear count) separately from in-game upgrade options.

### Gaps
- No official Forza Support / forza.net page for FH6 found confirming the three modes, the upgrade tiers, or the 6–10 gear range; all FH6 details above are from third-party guides.
- Not confirmed whether FH6 shows gear count as a stat on the car/upgrade screen; no source found.
- Not confirmed whether Manual with Clutch is mechanically faster than Manual in FH6 (a long-held community belief for older Forza titles); no FH6 source found.
