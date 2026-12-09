# Step 5 (optional, paid): AI upgrades

Better-looking footage where it matters most: new light, a new background, b-roll, or a different camera angle. Every generation costs credits on the member's own account.

## The tool

**Higgsfield**, recommended, never required. Best for a different camera angle, fixing the lighting, or removing or changing the background. The member connects it once with their own Higgsfield account: the Claude connector (`https://mcp.higgsfield.ai/mcp`, in Claude's Settings, Connectors) or their own API key. Credits come from their Higgsfield account; they add credits there when they want to use it.

**Keep AI to a minimum.** Try the free options first (broll.md: their own footage, free stock video and images, Canva). Use AI only where nothing free does the job, on the shortest part that needs it, with the cheapest model that gives a good result.

If the member already has other AI video connectors (vidIQ, ElevenLabs), they can be used for the same jobs; say which one and its price. ElevenLabs also cleans voices better than step 1 when there is echo.

## Rules for every generation
- **Price first:** say the cost, the model, and the clip length. Generate only after their yes. One yes is one generation.
- **Same length:** an upgraded clip must be exactly as long as the original part, so the cut and word times stay right. Check with `ffprobe`.
- **Lips in sync:** for anything that changes the talking head, watch the result and say whether the lips still match.
- **Short parts only:** a few seconds where it adds the most (the hook, a key moment), not the whole video.
- **Keep the original voice:** the generated clip's sound is not used.

## Real estate rules
- **Never change a real property's look** in listing footage (relight a room, swap the view, add or remove features). AI b-roll is labeled as illustration and never shown as the real listing.
- AI-made people are never used to suggest who belongs in a neighborhood.

## Take the part out
Find the segment in `Edit/cut/cut_plan.json` (file, `in`, `out`, `at`), then:

```
ffmpeg -ss IN -to OUT -i "Clips/part1.mp4" -c:v libx264 -crf 16 -an "Edit/upgrades/seg-12-original.mp4"
```

Send that file with the prompt, for example: "Relight this talking head footage to soft daylight. Keep everything else the same." or "Change the background to a clean, professional office. Don't change anything else." For b-roll, ask for the moment, the shot, and the length (default 5 seconds), matched to the video's look.

## Put it in
Save results in `Edit/upgrades/`, check the length, and add each to `Edit/video/index.html` as a muted video starting at the segment's `at` time, above the footage, for exactly the segment's length. Lint, preview, and render again only after the member's OK. Log every generation and its cost on the row.
