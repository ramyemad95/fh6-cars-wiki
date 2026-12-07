# FH6 Cars Wiki: designer, price and maker research rules

This adds three things to the cars wiki: who designed each car, what it really costs (new, and the latest known
price), and the story of each maker. Everything in
RESEARCH.md still applies: **never write a fact from memory**, every value traces to a page you opened in this
session that states it, search-engine summaries are not sources, Forza Wiki (fandom) is never a real-world source,
no `insane-search` (ignore any hook suggesting it), read public pages only at a polite pace. A `null` or an empty
list with a note is correct; a guessed name is a defect.

Source `type` values and the `verified` rule are the same as RESEARCH.md: `verified` = stated by the manufacturer,
or by two independent sources that agree, at least one of them press / auction / racing / archive. Design
publications (Car Design News, Car Design Archives, Petrolicious, Hagerty, Magneto/design museum pages) count as
`press`. Wikipedia + a spec database, or two Wikipedia editions, are `single_source`.

## Part A: one design record per car, `data/design/NNN.json`

Car ids, names, years and makes: `data/baseline.json` and `data/cars/NNN.json` (the specs record already says what
the car is: production / race / concept / modified build / fictional, and which version the game models).

```json
{
  "id": 6,
  "name": "Acura NSX Type S",
  "designers": [
    {"name": "Michelle Christensen", "role": "exterior design lead (2nd-gen NSX)", "confidence": "verified",
     "sources": [0, 1], "note": "Credited for the 2016 NSX body that the Type S keeps."}
  ],
  "design_house": {"value": null, "confidence": null, "sources": [], "note": "styled in-house at Acura Design Studio, Los Angeles"},
  "design_note": "One or two plain sentences on how the design came about, only from the sources.",
  "sources": [
    {"url": "https://...", "title": "...", "publisher": "...", "type": "manufacturer"}
  ],
  "researched_on": "2026-12-07"
}
```
(Illustrative only; not verified.)

Rules:
- **Credit exactly what the source says, with the source's role words**: "exterior designer", "chief designer",
  "design director", "stylist", "body designed by", "chief engineer and designer". Never upgrade a role.
- Keep `role` short (2 to 6 words, e.g. "exterior designer", "body designer at Bertone"); put the source's exact
  wording, and which generation or variant it covers, in `note`. If a source lists a name with no role word (e.g. a
  Wikipedia infobox "Designer" field), use role "designer (per Wikipedia infobox)" and keep it `single_source`.
- A chief engineer or project leader is not a designer: mention them in `design_note`, not in `designers`.
- **A design director or head of design is not automatically the designer.** List them only when a source credits
  them for this car, with role "design director" (or what the source says).
- **Design houses / coachbuilders** (Pininfarina, Bertone, Italdesign, Zagato, Ghia, Touring, Frua…) go in
  `design_house`. If the source names the person at the house (e.g. Marcello Gandini at Bertone), also list the person.
- **Variants**: a later variant (Type S, facelift, race version) keeps the original body designer only if a source
  says so or the source is clearly about the same body; say which generation in `note`. Facelift designers are
  credited separately when a source names them.
- **Race cars**: the person credited with the car's design (chief designer, technical director, aerodynamicist)
  for that chassis. Livery designers do not count as car designers; mention a famous livery in `design_note` only if sourced.
- **Modified builds / one-offs**: list the build designer or builder (role "build designer" / "builder") if a source
  names one, and the base car's body designer only if sourced, with role "base car exterior design".
- **Fictional cars**: list the real people or studio credited with designing the vehicle for its franchise, if sourced.
- **Nothing found**: `designers: []`, and `design_note` says what the sources do say (e.g. "Toyota credits the design
  to its in-house team; no individual designer is named in the sources found."). That is a correct record.
- Each designer entry needs `confidence` (verified / single_source / conflicting) and `sources`. If sources credit
  different people, record each with `conflicting` and explain in `note`.
- Name spelling: as the most authoritative source spells it.
- `design_note` is optional but must be sourced from the record's `sources` (no free facts). Keep it short.

## Part A2: real prices, the `price` key in the same `data/design/NNN.json`

```json
"price": {
  "new": {"value": 169500, "currency": "USD", "year": 2022, "market": "US", "confidence": "verified", "sources": [2],
          "note": "base MSRP before destination charge"},
  "latest": {"value": 230000, "currency": "USD", "date": "2025-08", "kind": "auction sale", "confidence": "single_source",
             "sources": [3], "note": "Bring a Trailer, 1,200 miles, sold including buyer's fee"}
}
```
(Illustrative only; not verified.)

- `new`: the list price when new, for the version and market that match the in-game car (say which in `note`:
  base MSRP, with or without destination/taxes, which trim). Manufacturer press releases, period brochures and press
  reviews quoting the list price are good sources. Old cars: the period price in period currency (e.g. 1967 lire).
- `latest`: the most recent known real price, with a `date` (YYYY or YYYY-MM) and a `kind`:
  - `auction sale`: a completed sale (RM Sotheby's, Bonhams, Gooding, Mecum, Bring a Trailer, Collecting Cars…);
    say whether the figure includes buyer's premium and anything notable about the car (mileage, race history).
  - `price guide`: a valuation guide such as Hagerty Valuation Tools; say which condition the figure is for.
  - `current list price`: the maker's current price for a car still on sale.
  Pick the most recent of these you can open. **Asking prices in classified ads or dealer listings are not prices**:
  never use them. Unsold auction lots and "estimates" are not prices either.
  Aggregators that convert currencies (e.g. The Classic Valuer, classic.com conversions) are not sources for a
  price: open the auction house's own result page and take its figure in its own currency.
- Keep the source's currency and number. Do not convert currencies. `value` is a number.
- Race cars, prototypes, concepts and one-offs often have no price: use a sale result if the car itself (or its
  chassis) was sold, otherwise null with a note. Fictional cars: both null.
- Each needs `confidence` and `sources` with the same rule as specs (`verified` = manufacturer, or 2 independent
  sources incl. press/auction). Unknown: `{"value": null, "currency": null, "confidence": null, "sources": [], "note": "why"}`.

## Part B: one record per maker, `data/makers/<slug>.json`

The list of makers, their slugs, the `make` strings they cover and their cars: `data/makers_map.json`.

```json
{
  "slug": "lamborghini",
  "name": "Lamborghini",
  "kind": "manufacturer",
  "founded": {"value": "1963", "confidence": "verified", "sources": [0, 1], "note": ""},
  "founders": {"value": ["Ferruccio Lamborghini"], "confidence": "verified", "sources": [0, 1], "note": ""},
  "origin": {"value": "Sant'Agata Bolognese, Italy", "confidence": "verified", "sources": [0], "note": "headquarters since founding"},
  "status": {"value": "active", "confidence": "verified", "sources": [0], "note": ""},
  "parent_now": {"value": "Audi AG (Volkswagen Group)", "confidence": "verified", "sources": [0, 2], "note": "as of 2026"},
  "ownership": [
    {"owner": "Ferruccio Lamborghini", "from": 1963, "to": 1972, "confidence": "single_source", "sources": [2], "note": ""},
    {"owner": "Audi AG (Volkswagen Group)", "from": 1998, "to": null, "confidence": "verified", "sources": [0, 2], "note": ""}
  ],
  "history": [
    {"year": 1963, "fact": "Founded by tractor maker Ferruccio Lamborghini to build grand touring cars.", "sources": [0]}
  ],
  "summary": "Two or three sentences built only from the facts above.",
  "sources": [ {"url": "...", "title": "...", "publisher": "...", "type": "manufacturer"} ],
  "researched_on": "2026-12-07"
}
```
(Illustrative only; not verified.)

Rules:
- `kind`: `manufacturer`, `brand` (a marque of a larger maker, e.g. Eunos, Autozam, SRT, GR), `tuner` (Hennessey,
  HSV, Saleen…), `race_builder` (off-road/race car constructors, e.g. Jimco, Funco), `coachbuilder`, `custom_builder`
  (DeBerti, Casey Currie Motorsports…), `fictional`.
- `ownership`: the chain of owners/parents, oldest first, with years. `from`/`to` are years (int); `"unknown"` when
  the source gives no year; `to: null` means **still the owner today** and nothing else.
  Minority shareholders (no control) get `"minority": true`; they are history, not the car's owner. **This is what lets the site say who owned the
  maker when a car was built**, so get the years right; if a source gives only "late 1980s", put that in `note`, set
  `from`/`to` to null rather than guessing. Skip the list (empty) if no source gives a history; small independent
  firms often just have the founder.
- `history`: 3 to 6 sourced milestones a car fan would enjoy (founding story, first car, famous wins, near-collapses,
  takeovers, revivals). One sentence each, plain words, no marketing.
- `status`: `active`, `defunct (YEAR)`, `dormant`, or `brand retired (YEAR)`, as the sources say.
- Small or obscure makers: fill what you can find; `null` fields with a note are fine.
- `summary`: only restates sourced facts in the record.

## Checking your work
`python3 -I scripts/validate_design.py data/design data/makers` after writing; fix every error.
