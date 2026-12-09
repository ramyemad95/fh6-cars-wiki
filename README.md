# FH6 Cars Wiki

Real-world specs for every car in Forza Horizon 6 (689 cars), each figure tied to a source.

**Live:** https://ramyemad95.github.io/fh6-cars-wiki/ — redeployed automatically on every push to `main`
(the workflow validates the records, rebuilds the page and publishes it).

Unofficial fan project, not affiliated with Microsoft, Playground Games or any car maker.

Open the site (or `site/index.html` locally) to browse every car as a card with its FH6 image, PI class and rarity.
Filter by class and rarity, then in two panels: **Car filters** (maker, decade, country, kind of car, drivetrain,
game-vs-real power gap) and **Engine filters** (engine type, cylinders, aspiration, fuel, engine size in cc, power, torque,
the revs where peak power arrives, power-to-weight, engine position).
The **Engines** section explains each of the 18 kinds of engine in the game with a running drawing, the standout real cars
for that engine and the best ones to try in the game; every car page links to its engine, and an engine page opened from a car starts every section from that car (its cylinder
size, horsepower, power lab, maker comparison and place in the race), with the smallest and biggest still shown. Each engine page also has a
revs slider with a rev counter (its pink band is where the real cars of that type make peak power), a "How big is it?"
section (the litre figure animated with that engine's cylinder count, in soda cans, with its real smallest and biggest), a
a "How strong is it?" horsepower section (a turning crank, horses of 100 hp, kW, and torque at the peak-power revs
where the source gives one figure; hybrids are marked as combined output), a "Same engine, different power" section (engine families such as the
RB26DETT, VR38DETT or HEMI found by name in several real cars' sourced engine descriptions, with their outputs side by side,
and the sourced reasons one engine can be rated differently: boost, revs, cams, intake and exhaust, compression, the ECU,
market rules, how power is measured), a Power lab (start from a real car's sourced power and move boost, breathing,
revs and compression to see the horsepower change live; a simplified physics model, labelled as such, diesels and hybrids
left out), Maker vs maker (any two real cars of that engine type side by side from their sourced specs, with the
differences spelled out), a power-per-tonne race of its real cars, how the cars of that type breathe, power over the years, the most power per litre, where the engine
sits, the legendary engines of that type, and cars that borrow another maker's engine (a hand-checked list).
The **Legends** section lists famous engines (2JZ, RB26DETT, VTEC, HEMI…), each holding only the cars whose sourced engine
description names it, plus themed collections (rev kings, torque monsters, bargain rockets…) built from stated rules over the
sourced figures.
**Family trees** line up the cars that share a nameplate (Skyline & GT-R, 911, Mustang…) or replaced one another
(Gallardo → Huracán → Temerario), with a chart of real power over the years and the change from one road car to the next.
**Turbo & air** races the kinds of aspiration against each other and animates how each one breathes (natural, supercharger,
turbo, twin-turbo, hybrid, electric); the response curves are illustrations, not measurements.
**Drivetrain & gears** shows how power reaches the road in three animated parts: which wheels drive (RWD, FWD, AWD,
with the usual tendency when you add power out of a corner), where the engine sits (front, mid, rear, with the game's own
front-weight figure on a seesaw) and the gearbox (manual, automatic, dual-clutch, automated manual, sequential, CVT,
single-speed, revved through the gears, plus the gear count over the decades from the sourced gearboxes). Each part lists
the cars in the game built that way, and each car page links to it. The gearbox type is read from each car's sourced
transmission (the one listed first when a car had two); the research is in `reports/Drivetrain layout and gearbox explained.md`.
**Tuning** explains every slider in the FH6 tuning menu with a drawing you can move, what raising or lowering it does, what
FH6 tuners say (disputes labelled, sources linked) and starting points per discipline. Playground has published no official
slider guide, so numbers are community starting points; the research is in `reports/FH6 tuning parameters explained.md`. Click a car to see
the real car first (power, torque, weight, 0–100, top speed), then its full real-world specs with a confidence colour per
figure, a real-vs-game comparison, what makes it special, and its sources at the bottom. Figures shown on cards that come from the game rather than a real source are marked "(game)".

Three more sections sit next to the car list:
- **Compare & drag race**: two or three cars side by side as bars of their real figures, plus a drag race run in real
  time on their sourced 0–60 mph (or 0–100 km/h) times next to the game's 0–60 times.
- **Game vs real**: the cars whose in-game power is furthest above or below the real car's.
- **Records**: the extremes among real cars, counting only verified figures.
- **Makers**: all 95 makers with when and where they were founded, who founded them, who owns them today, the chain
  of owners over the years, and a few milestones. Each car page says who owned its maker when the car was built
  (when the sources give the years).
- **Designers**: the people and design houses credited with each car, linked to every car they shaped.

**Getting around:** the sections are grouped as *Find a car*, *How cars work* (Engines, Turbo & air, Drivetrain & gears, Tuning) and *History and people* (Legends, Family trees, Makers, Designers); on a phone
they sit behind a Sections button at the top. Every section and every page you open is its own step in the browser
history, so Back returns to the last thing you saw (and to where you had scrolled), Close returns to the section you
started from, and a shared link opens over the car list. Long engine pages start with an "On this page" list.

Each car page also shows **what it costs**: the price when new (list price, in the period currency) and the latest
known real price (a completed auction sale, a price guide, or the maker's current list price). Prices are never
converted between currencies, and asking prices in classifieds are never used. Where no source credits a designer or gives
a price, the page says so instead of guessing.

Car images are the FH6 gallery images from the Forza Wiki (CC BY-SA), loaded from its CDN; `data/images.json` maps each
car to its image (`scripts/fetch_images.py` rebuilds it).

## Layout
- `RESEARCH.md` — the research rules (sources, verification levels, record format).
- `data/source_fh6_cars.wiki` — the Forza Wiki car list as downloaded (roster source).
- `data/roster.json`, `data/baseline.json` — the 689 cars with in-game data from the Forza Wiki (game data, not real-world).
- `data/wiki_pages.json` — Forza Wiki page text for every car (not in the repo; regenerate with `scripts/fetch_pages.py`).
- `data/batches.json` — the 7 research batches (one session each).
- `data/cars/NNN.json` — one researched record per car.
- `DESIGN_RESEARCH.md`, `DESIGN_AGENT.md` — rules and batch brief for the designer, price and maker research.
- `data/design/NNN.json` — designers and prices per car; `data/makers/<slug>.json` — one record per maker
  (`data/makers_map.json` maps the game's make names to makers).
- `site/template.html` → `site/index.html` — the wiki page (data embedded, works offline).

## Commands
```bash
python3 -I scripts/progress.py              # research progress per batch
python3 -I scripts/validate.py data/cars    # check every record against the rules
python3 -I scripts/validate_design.py data/design data/makers   # check designer, price and maker records
python3 -I scripts/build_site.py            # rebuild site/index.html from the records
```
Rebuilding the roster from the Forza Wiki: `scripts/parse_roster.py`, `scripts/fetch_pages.py`, `scripts/build_baseline.py`.
