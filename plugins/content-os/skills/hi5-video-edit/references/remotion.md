# Data videos in Remotion

For market reports, listing batches, and any repeat video filled from a sheet. The skill ships a starting template: `assets/remotion-data-video/` (a market report and a listing card, with made-up "Demo Realty" data).

## 1. Make the project (once per member)

In `Content/Brand/Video Look/` (so every report reuses it):

```
npx --yes create-video@latest --yes --blank --skills remotion-videos
```

Then delete `remotion-videos/src/Composition.tsx`, copy the files from `<skill>/assets/remotion-data-video/src/` into `remotion-videos/src/`, and copy the member's colors and fonts from their look into `src/look.ts`. To load web fonts, add `@remotion/google-fonts` and load them in `look.ts` (see Remotion's fonts skill). Listing photos go in `remotion-videos/public/listings/`. `--skills` also installs Remotion's own skills for Claude; read them before changing a template.

## 2. The data

- **Market report:** the member gives an MLS export or a sheet. Claude turns it into `data/market-YYYY-MM.json` in the shape of `src/demo-market.json`: area name, month, source name, and the stats rows (label, value, format, change). Set `changeLabel` to what the change compares against (default "from last year"); never show a change the data does not give. Show the member the numbers that go on screen and wait for OK.
- **Listing batch:** one row per listing (address or area, price, beds, baths, square feet, status, photo paths from the member's folder) in the shape of `src/demo-listings.json`. Only facts from the member's listing data.
- Every number comes from the member's own data. Never look up or guess market numbers. Missing ones get [confirm: ...] and the video waits.

## 3. Preview, then render

```
npx remotion studio                      (opens the preview in the browser)
npx remotion render MarketReport "../../Content/[Channel]/[Video Title]/Export/[Video Title] - Final.mp4" --props="data/market-2026-11.json"
npx remotion render ListingCard out/listing-1.mp4 --props="data/listing-1.json"
```

Run each command from the `remotion-videos` folder. The member reviews in the preview and OKs before any render. For a batch, render one, get the OK, then render the rest.

## 4. Rules on screen

- Source and date range on screen ("Source: [member's MLS name], Nov 2026") and the member's disclosure line on the end.
- Facts only: no predictions ("prices will rise"), no "best time to buy", no investment or results claims.
- Fair Housing: areas by place name or ZIP as a location, never who lives there, no school or safety ratings (district names and sourced awards are fine), no "family-friendly" or "exclusive".
- Whether the member's MLS allows its numbers in public videos is the member's call; if they are unsure, ask them to check with their broker before publishing.
