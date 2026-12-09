# Links Library

One database, one row per link the member uses in content and calls to action: their website pages, landing pages, guides, home searches, home value page, booking page, and social profiles. Any industry. Saved as `links_library_db_id` in the Master Profile Page IDs. The template ships it. Setup and the workspace check create it for older workspaces with the member's OK, using this layout.

## Layout
| Property | Type | Options or example |
|---|---|---|
| Name | title | Search homes for sale in Katy, TX |
| URL | url | The page, saved search, or booking link |
| Link Type | select | Property search (IDX), Landing page, Lead magnet guide, Book a call, Home value, Website page, Social profile, Other |
| Area | select | Katy (real estate; options from the member's areas) |
| Offer or Guide | select | Buyer guide, Seller guide, Relocation guide, Military guide (created as used) |
| Use For | multi-select | YouTube description, Captions, End screen, Pinned comment, Email |
| Channel | select | The brand the link belongs to (empty means every brand) |
| Status | select | Active, Retired |
| Notes | text | Anything a role should know ("only for buyers relocating from out of state") |

## Filling it
- When the member says "add my links" (or setup reaches links): ask one link at a time with its type, area, and what it is for. Save each row only after the member says it looks right. Never invent a URL and never guess one from the member's website.
- **IDX and saved-search links keep their settings.** Ask the member to copy the search from their IDX site after setting it up the way they want it (the area, price range, home type, and sort by newest listings), and save that whole URL exactly. Those settings are in the link itself, so the link always shows today's listings. Never shorten it, strip its parameters, or rebuild it. When tracking is added, keep every existing parameter and add ours after them with `&` (only use `?` when the link has none).
- Real estate setup asks for the common ones: an IDX search for each area, the home value page, the book-a-consultation page, and any guides (buyer, seller, relocation, military). Skip what they don't have.
- Other industries get the same database with their own links (booking page, lead magnet, offer pages).
- A link that stops working, or that the member replaces, is set to Retired. Never delete a row.

## Using it
- Pick the Active link whose Link Type, Area, and Offer or Guide fit the piece, for the right Channel. Use For says where it goes.
- One ask per spot: the description can list a few links, a caption gets one, the end screen gets the book-a-call or home search link.
- If no row fits, write the need in Needs from member ("a Katy home search link for this video's description") and leave the spot for the member. Never put a placeholder URL in anything that will be posted.
- **Tracking.** Every link a content role uses gets the member's tracking parameters, so they can see which video or post a lead came from. They live in the preferences file as `tracking_params` (Hi5 starter set: `source={platform}; type={long-form|short-form}; video={id}; campaign={slug}`). Members can rename them or use any form they like (classic `utm_` names, their CRM's own fields). Fill each value in for the piece. A video or post ID that doesn't exist yet (a YouTube description is written before upload) is left out, and the campaign slug identifies the piece; never post a placeholder.
