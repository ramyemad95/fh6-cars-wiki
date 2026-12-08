# FH6 Tuning Menu Inventory (and changes vs FH5)

Research date: 2026-12-09. FH6 released 2026-05-19 ([KeenGamer, 2026-05-20](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)).

**Source-quality warning (read first):** I found NO official Playground Games / Forza support page that lists FH6 tuning pages, slider labels, units or ranges. Everything in the inventory below comes from third-party guides published 20-21 May 2026 (launch week). Where guides disagree, it is flagged. The most-cited "all sliders" guide (Destructoid) and the official support release-notes page returned HTTP 403 and could not be read. Treat every range/unlock below as "third-party, unverified in-game" until checked against the game.

## Which tuning pages exist in FH6?

### Takeaway
Third-party guides agree on the same ten-page layout that FH5 used: Tire Pressure, Gearing, Alignment, Anti-Roll Bars, Springs (incl. Ride Height), Damping, Aero, Brakes, Differential. No source mentions any new page (roll centre / geometry, launch control, etc.).

### Cited Findings
- KeenGamer's tuning table lists: Tire Pressure, Gearing, Alignment, Anti-Roll Bars, Springs, Ride Height, Damping, Aero, Brakes, Differential. Menu reached via Cars tab > select car > Upgrades & Tuning. (Ali Amir, 2026-05-20) — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- FH6Guide lists the tuning order: tire pressure, gearing, alignment (camber, toe, caster), anti-roll bars, springs & ride height, dampers (rebound, bump), aero (front/rear downforce), brakes (balance), differential, final drive. (updated 2026-05-21) — [FH6Guide (jiswarrior.github.io)](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- Search-result summary of the same KeenGamer guide: some tuning options are hidden on cars with stock suspension, stock differential or non-adjustable gearing. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- Destructoid published "Complete Forza Horizon 6 tuning guide: all sliders explained" (tires through differentials), but the page returned 403 and its contents could not be verified. — [Destructoid](https://destructoid.com/complete-forza-horizon-6-tuning-guide-all-sliders-explained)
- A targeted search for FH6 roll centre, suspension geometry, launch control or tyre-compound tuning returned no source that mentions them. — searches run 2026-12-09 (no hits; see Gaps)

### Inferences
- The FH6 tuning menu appears structurally unchanged from FH5 (same page set). No guide calls any page "new".

### Gaps
- No official (forza.net / support.forza.net) list of tuning pages was found.
- No in-game screenshots were checked to confirm exact page titles (e.g. "Tires" vs "Tire Pressure", "Alignment" vs "Alignment & Geometry").

## Per-setting labels, units and ranges

### Takeaway
Units follow the game's metric/imperial setting (psi/bar, kgf/mm or lb/in, cm/in). Hard ranges were found for only two things, both from one guide: ARB 1.00-65.00 and brake pressure 70-200 %. Spring and ride-height ranges depend on the car (and the part) and are shown per car.

### Cited Findings
**Tire Pressure**
- Front and Rear, in PSI (cold). Suggested road 27-30 psi. Drag: front 45-55, rear 15-22 (RWD) or 18-25 (AWD). Drift: rear 30-40. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- Front/Rear in PSI. Road suggested 28-32; no min/max given. — [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- No source gave the slider min/max or the bar equivalent.

**Gearing**
- Final Drive: one slider that scales all gears. Unlocked by Sport Transmission. — [ForzaFire Drivetrain guide, updated 2026-05-20](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Individual gear ratios: per gear, Race Transmission only. Race Transmission also lets you choose 6, 7, 8, 9 or 10 speeds; extra gears add weight and slightly lower PI. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Stock/Street transmission: no gearbox tuning. Clutch and Driveline upgrades have no tuning slider (they cut weight / rotating mass). — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- No units or ranges for ratios were given by any source.

**Alignment**
- Front/Rear Camber, degrees. Road suggestion: front -1.0 to -2.0, rear -0.5 to -1.0. Drift front -3.0 to -5.0. — [ForzaFire Platform & Handling, updated 2026-05-20](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Front/Rear Toe, degrees, default 0.0. No hard min/max given. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Front Caster, degrees, "range 5.0 to 7.0" per ForzaFire. Note: the page says the section has "four sliders" but lists five, so it may not be careful. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- KeenGamer gives caster suggestions of 5.0-7.0 by discipline but no units. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)

**Anti-Roll Bars**
- Front/Rear stiffness, unitless, about 1.00-65.00. Unlocked by Race ARBs; Street/Sport ARBs typically do not unlock it. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)

**Springs (and Ride Height)**
- Spring rate, Front/Rear, in kgf/mm or lb/in. The min/max is shown per car in the tune menu. ForzaFire gives targets as % of slider travel instead of absolute values. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Ride height, Front/Rear, in cm or in. No numeric range; given as % of slider travel. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- FH6Guide mentions a ride-height fix of "0.5cm", so cm is the metric unit. — [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)

**Damping**
- Rebound Stiffness and Bump Stiffness, Front/Rear. No units stated; example values: bump 5.0-5.5, rebound 7.0-9.2. — [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html); [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Suggested ratio: bump about 40-70 % of rebound per ForzaFire, about 2/3 per KeenGamer. — [ForzaFire](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide); [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)

**Aero**
- Front/Rear downforce. Requires adjustable aero parts. Suggestions are only qualitative (min/medium/high); no units or ranges. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds); [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)

**Brakes**
- Brake Balance: % front bias, 50 % = even. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide); [FH6Guide](https://jiswarrior.github.io/Forza-Horizon-6/tuning-guide.html)
- Brake Pressure: %, range 70-200 %, default 100 %. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)

**Differential**
- Acceleration (%): unlocked by Sport Differential. Shown for the driven axle(s): Rear for RWD, Front for FWD, Front and Rear for AWD. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Deceleration (%): unlocked by Race Differential. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Center Balance (%), AWD only: % of torque to the rear, 50 % = even. Unlocked by Race Differential. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Rally / Off-Road differentials exist on some chassis, with the same unlocks as Race. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)

**Units setting**
- A third-party FH6 telemetry tool says it reads the current car's tune only when the game's units are set to imperial. This implies FH6 has a metric/imperial units option. — search snippet for [GTPlanet "Wisp for FH6" thread](https://www.gtplanet.net/forum/threads/wisp-for-fh6-%E2%80%94-read-locked-tunes-build-your-own-hud-save-clips-analyze-your-laps.439677/) (thread not opened)

### Inferences
- Spring, ride-height, and probably ARB and damper ranges are per-car (and likely per-part), as in earlier Forza titles. ForzaFire explicitly says spring min/max "is shown per car".

### Gaps
- No source gave min/max for tire pressure, camber, toe, damping, aero, ride height or gear ratios.
- The ARB 1-65 and brake pressure 70-200 % ranges come from a single source and were not cross-checked.
- Whether bar / kPa are offered for tire pressure in FH6 was not confirmed.
- **FH5 equivalents were NOT verified in this pass.** I did not fetch an FH5 source, so no FH5 ranges are stated here. Do not fill these from memory.

## Which upgrades unlock which tuning options?

### Takeaway
Guides agree on the main unlocks: Race-tier (or Rally / Off-Road) Springs & Dampers unlock alignment, springs, ride height and damping. Race ARBs unlock ARB stiffness. Sport Transmission unlocks Final Drive and Race Transmission unlocks individual gears. Sport Differential unlocks accel lock; Race Differential adds decel lock and AWD centre balance. Race Brakes unlock balance and pressure. Adjustable aero unlocks downforce. Some guides disagree on details.

### Cited Findings
- Race, Rally or Off-Road Springs & Dampers unlock the full suite: camber, toe, caster, spring rate, ride height, damping. Sport "typically keeps alignment, springs, damping and ride height locked." Tiers are Stock, Street, Sport, Race, Rally, Off-Road. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- ForzaFire also says Street suspension "unlocks tire pressure only". This is doubtful: it implies tire pressure is locked on a stock car, and no other source says so. Verify in-game. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Race Suspension unlocks springs, ride height and alignment; Race ARBs unlock roll stiffness; Race Differential unlocks accel/decel lock; Transmission unlocks final drive or full gear ratios; adjustable aero adds downforce; Brakes upgrade unlocks balance and pressure. KeenGamer does not say what unlocks tire pressure or damping. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds)
- **Conflict:** KeenGamer attributes accel lock to Race Differential, while ForzaFire says Sport Differential unlocks Acceleration and Race adds Deceleration and Center. — [KeenGamer](https://keengamer.com/articles/guides/forza-horizon-6-tuning-guide-best-settings-for-all-car-builds) vs [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Sport Transmission unlocks Final Drive; Race Transmission unlocks individual gears and the gear count (6-10). — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Race Brakes unlock Brake Balance and Brake Pressure. — [ForzaFire Platform & Handling](https://www.forzafire.com/guides/forza-horizon-6-platform-and-handling-tuning-guide)
- Driveline and Clutch upgrades unlock no sliders. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)

### Inferences
- The unlock scheme as described matches the well-known Forza pattern; nothing indicates FH6 changed it (no official confirmation either way).

### Gaps
- No official source on unlock rules. Tire-pressure unlock conflict (always available vs Street suspension) unresolved.
- Whether Sport or Race Brakes unlock balance/pressure was not cross-checked; only ForzaFire names "Race Brakes".

## What did Playground Games / Microsoft officially say about tuning or physics?

### Takeaway
The only official tuning or physics change found in FH6 release notes is the Series 2 (2026-06-15) Drag Tire nerf. The Series 5 (2026-09-07) and Series 6 / Horizon Meets (2026-10-05) notes contain no tuning or physics items; Series 6 added new engine swaps for several existing cars.

### Cited Findings
- Series 2 update, 15 June 2026: the "Upgrades & Tuning" section adjusted Drag Tire physics. Drag Tires were "reducing Performance Index (PI) significantly" while still giving enough grip outside drag racing, which the team called "not the expected behavior". After the patch they have significantly reduced cornering. Existing tunes keep their PI class but handle differently. Non-drag leaderboard times set on Drag Tires will be reviewed and removed; drag leaderboards are unaffected. — [Nerdschalk patch summary (2026-06-16)](https://nerdschalk.com/forza-horizon-6-series-2-update-complete-patch-notes-fixes-and-improvements-horizon-play-xp-boost-drag-tire-fix-and-more/); [GamingBolt](https://gamingbolt.com/forza-horizon-6-gets-horizon-play-bug-fixes-drag-tire-balance-changes-in-latest-update). Official page: [support.forza.net Series 2 notes](https://support.forza.net/hc/en-us/articles/52554154006547-FH6-Release-Notes-June-15th-2026) (returned 403, so not read directly)
- The forza.net Series 2 news post highlights Drivatar difficulty balancing, Roads Driven %, and XP for levels 26-100, with no tuning items in the news body. — [forza.net Series 2 Release Notes](https://forza.net/news/forza-horizon-6-series-2-release-notes)
- Series 5 (British Automotive, 2026-09-07): no tuning/physics items. Car items are misplaced-wheels fix and PC rendering. — [forza.net](https://forza.net/news/forza-horizon-6-series-5-release-notes)
- Series 6 (Horizon Meets, 2026-10-05): "new engine swaps for several existing cars", a tire-scrub audio fix, and Drive Mode audio for some hypercars. No tuning or physics items. — [forza.net](https://forza.net/news/forza-horizon-6-series-6-release-notes)
- Community perception (not official): forum and Steam threads are split on whether FH6 handling is more arcade or more simulation than FH5. — [Forza forums thread](https://forums.forza.net/t/is-it-just-me-or-does-fh6-steering-feel-way-too-arcade-compared-to-fh5/827339); [Steam discussion](https://steamcommunity.com/app/2483190/discussions/0/805722062315404771/) (from search snippets; not opened)

### Inferences
- Playground has not publicly documented a tuning-menu overhaul for FH6. If there had been one, the launch coverage and release notes found here would likely mention it.

### Gaps
- No pre-launch developer blog/interview about FH6 physics or tuning was found in this pass (Xbox Wire, FH6 Direct not checked).
- The November 2026 update notes and any December notes were not read.

## Tuning-related changes from FH5 to FH6

### Takeaway
No source documents a new or removed tuning slider. The only claimed differences come from third-party sources: AWD differential page layout (disputed), a small PI cost on some Race Differentials, and "rebalanced part trees". Tune sharing still uses 9-digit share codes.

### Cited Findings
- ForzaFire says FH6 AWD cars show separate Front, Rear and Center sections on the Differential page and that "earlier games used a single Center value". This is likely wrong or overstated: earlier Forza games also had front/rear/centre AWD sliders. Unverified, treat with caution. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- ForzaFire says FH5 differential upgrades typically cost 0 PI, which is "still mostly true" in FH6, though some cars see a small PI rise from Race Differential. It also notes FH6 "rebalanced part trees" without details. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- ForzaFire claims FH6 PI classes differ (A caps at 700, S1 starts 701, vs FH5 A = 701-800). Single source, unverified. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Race Transmission allows choosing 6-10 gears in FH6, with extra gears adding weight and PI. Not stated whether this differs from FH5. — [ForzaFire Drivetrain](https://www.forzafire.com/guides/forza-horizon-6-drivetrain-tuning-guide)
- Tune sharing: tunes are shared and downloaded via share codes. forza.net's own community spotlight prints tune codes in the format "499 611 066" (9 digits). — [forza.net Community Creations Spotlight Oct 2026](https://forza.net/news/forza-horizon-6-community-spotlight-october-26) (from search snippet). A fan wiki says the codes are "9-digit alphanumeric"; the official example is numeric. — [FH6 fan wiki](https://forza-horizon-6-wiki.pages.dev/tunes)
- Setups are reportedly applied through a "Manage Setups" menu. — [FH6 fan wiki](https://forza-horizon-6-wiki.pages.dev/tunes); [MitchCactus](https://mitchcactus.co/blog/forza-horizon-6/how-to-share-tune-codes-in-forza-horizon-6/) (both third-party; not verified against the game)
- An FH6 suggestions board on the official forum contains requests such as power/torque graphs in the gearing applet. These are requests, not confirmed features. — [forums.forza.net FH6 Menus suggestions](https://forums.forza.net/c/suggestions/fh6-suggestions/fh6-menus-shub/280) (from search snippet)
- A low-authority blog claims FH6 grip is more gradual and brake bias matters more than in FH5. These are opinions, not documented changes. — [dtgre (2026-05)](https://www.dtgre.com/2026/05/why-fh5-builds-dont-work-in-fh6-tokyo-meta-explained.html)

### Inferences
- Best-supported conclusion: the FH6 tuning menu carries over FH5's parameters with no confirmed new pages (no roll centre, no launch control), and tune sharing still uses share codes. A hands-on in-game check is needed to confirm.

### Gaps
- No official FH5-vs-FH6 tuning comparison exists in the sources found. The Red Bull "FH6 vs FH5 upgrades" article returned empty content.
- Could not confirm whether any FH5 slider was removed or renamed.
- In-game verification (screenshots of each tuning page with a fully race-upgraded car, in both metric and imperial) is the recommended next step to fix exact labels and min/max.
