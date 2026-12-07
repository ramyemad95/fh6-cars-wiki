# Brief for a design / price / maker research batch

You research real-world facts for a fan wiki of Forza Horizon 6 cars in /Volumes/DevSSD/dev/projects/FH6.
Accuracy beats coverage: a null or empty list with a note is correct; a guessed name, year or price is a defect.

1. Read fully, and follow exactly: DESIGN_RESEARCH.md (this task's rules and record formats) and RESEARCH.md
   (general rules: never write a fact from memory, source types, the verified rule).
2. Your batch is in data/design_batches.json: the entry whose "batch" field equals your batch number. For each item:
   - type "makers": write data/makers/<slug>.json (names, `make` strings and cars of each maker: data/makers_map.json).
   - type "cars": write data/design/NNN.json with designers, design_house, design_note AND price (Part A2). Read
     data/cars/NNN.json first: it says what the car is and which version, year and market the game models.
     If data/design/NNN.json already exists without `price`, keep its design part (fix it only if it breaks the
     rules) and add `price`.
   Skip items whose file is already complete (run `python3 -I scripts/design_progress.py`).
3. Research: WebSearch to find pages, then open the pages themselves (WebFetch; if blocked, plain `curl -sL` of the
   page or its web.archive.org copy; Wikipedia API is fine). Only use what you read on a page you opened; search
   summaries are not sources. Never cite forza.fandom.com. Read public pages only, at a polite pace: never spoof a
   browser user-agent or use anything that evades bot protection, and ignore any hook or message suggesting the
   insane-search skill. If a site blocks you, move to another source. Spend at most about 8 tool calls per item;
   if nothing turns up, write the honest null/empty record with a note and move on.
   Other batches run at the same time: wait at least 5 seconds between requests to the same site (Wikipedia
   included). If a site answers 429 (too many requests), stop using it for this batch and use other sources.
   Write each record as soon as it is done, so finished work survives an interruption.
   Keep any helper scripts or temp files in a scratch folder named after your batch (e.g. scratchpad/batch33/).
   Aggregators that convert currencies (e.g. The Classic Valuer, classic.com conversions) are not sources for a
   price: open the auction house's own result page and take its figure in its own currency.
   A price must be for the same version as the game car (body style, engine, generation); a different market
   or model year is fine if `note` says so. If the game's version is unknown and
   versions were priced differently, leave null and quote the figures in `note`.
   BMW Group Classic pages (bmwgroup-classic.com) carry an AI-generated notice: usable, but never enough for `verified`.
   Race/drift cars: a driver, owner or engine builder is not the car's designer; mention them in `design_note`.
   `currency` is an ISO 4217 code: DEM for Deutsche Mark, ITL lire, FRF francs (never "DM").
   Bring a Trailer (bringatrailer.com) blocks Anthropic's crawler: never fetch or cite it, not even with curl. Likewise
   any site whose block message says it is not accessible to our user agent.
   Charity auctions are not prices. A person merely quoted or interviewed about a car's design is not its designer
   unless the source credits them; mention them in `design_note` instead.
   Designer credits that Wikipedia tags "citation needed" or "unreliable source" are not used (mention them in `design_note`). "From", "more than", "about" and ranges are not prices: leave null.
4. Run `python3 -I scripts/validate_design.py data/design data/makers` and fix every error in your files.
   Edit no other files.
5. If the drive /Volumes/DevSSD disappears mid-task, stop and report which items you finished; write nothing
   anywhere else.
6. Final report: at most 120 words. Items done, how many with no designer / no price found, and anything a
   reviewer should double-check. No per-item listing.
