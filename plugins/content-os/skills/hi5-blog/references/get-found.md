# Get found: FAQ, SEO, AEO and GEO for every post

Every post is written to be found three ways: Google and Bing search (SEO), answer boxes and voice answers (AEO), and AI assistants such as ChatGPT, Gemini, Perplexity and Google's AI answers (GEO). The same work serves all three: answer real questions clearly, name the place, show sources, and mark it up.

## 1. The FAQ (never generic)

- 4 to 6 questions about THIS post's topic and THIS place. "What is the cost of living in Katy, TX compared to Houston?" yes. "How do I buy a home?" no.
- Take them from real questions, in this order:
  1. Google "People also ask" for the post's search term plus the place (../../hi5-content-plan/references/research.md, Step 3). Search it fresh when you can.
  2. The questions people ask AI: ask the question the way a person would type it into ChatGPT ("Is Katy TX a good place to live with a long commute to downtown Houston?") and note the follow-ups it suggests.
  3. Comments on the member's video and competitors' videos on the topic.
  4. The member's own client questions, when they share them.
- Each answer: the direct answer in the first sentence (40 to 60 words in all), the place named, a number with its source where there is one. Then a link to the section or page that goes deeper.
- Never a question the post doesn't answer, and never a made-up statistic. A fact you can't source is left out.
- Fair Housing applies to every question and answer: places and homes, never who lives there. School facts with a source are fine; never rate or judge schools or safety.

## 2. The on-page checklist (Claude does all of this; the member only pastes)

| Item | Rule |
|---|---|
| SEO title (title tag) | 50 to 60 characters. Search term near the front, the place named. Can differ from the H1. |
| H1 | One per post. Reads naturally, includes the search term. |
| Meta description | 150 to 160 characters. The answer in short, the place, a reason to click. |
| Slug | Short, lowercase, hyphens, search term and place (`cost-of-living-katy-tx`). No dates. |
| Headings | H2s phrased the way people ask ("How much are property taxes in Katy?"), H3s under them. |
| First 100 words | The search term and the place, and the direct answer to the main question. |
| Answer blocks | Under each H2, a 1 to 2 sentence direct answer first, then the detail. AI tools quote these. |
| Facts and sources | Each number has its source named and linked (county, Census, Niche, Zillow, the city). AI tools favor sourced pages. |
| Local signals | City, neighborhoods, county, nearby landmarks and roads named where they fit. |
| Author | The member's name and a one-line bio with their market and years, at the end. Builds trust (E-E-A-T). |
| Images | 1 to 3, file names with words (`katy-tx-new-construction.jpg`), alt text that describes the picture in plain words with the place. Compressed. |
| Internal links | 2 to 4 (see SKILL.md). |
| External links | 1 to 3 to the sources. |
| Updated date | Shown on the post. When an area post is refreshed, update the date and the facts. |

## 3. Schema (JSON-LD, in the file's fenced block)

Use what fits the post, all in one `@graph`:
- `BlogPosting`: headline, description, datePublished, dateModified, author (Person, with the member's name and site), publisher, image, mainEntityOfPage.
- `FAQPage`: every FAQ question and answer, word for word as on the page. (Google shows FAQ rich results only for a few kinds of sites now, but the markup still helps search engines and AI tools read the answers.)
- `VideoObject` when a video is embedded: name, description, thumbnailUrl, uploadDate, embedUrl, contentUrl (the YouTube link).
- `RealEstateAgent` for real estate members, or `LocalBusiness` (or its closest type) for other industries: name, url, telephone, address or areaServed, sameAs (their profiles). Only details from the preferences file or the Compliance page. Never invent an address or phone.
- `BreadcrumbList` when the site uses breadcrumbs.

Mark any value you don't have as `[confirm: ...]` instead of guessing. Tell the member to test it once in Google's Rich Results Test or the Schema Markup Validator.

## 4. Site setup check (once, before the first post; again in catch-up)

Ask one at a time, save each answer in the preferences file's Blog section, and walk through any "no" step by step:

1. **Google Search Console** (`site_gsc`): tells Google the site exists and shows which searches find it. Steps: go to search.google.com/search-console, add the site (a Domain property if they can add a DNS record, else a URL prefix property), verify it the way the screen offers, then submit the sitemap.
2. **Sitemap** (`site_sitemap`): find it (often `/sitemap.xml` or `/sitemap_index.xml`; open it in the browser to check). Submit it in Search Console under Sitemaps, and in Bing.
3. **Bing Webmaster Tools** (`site_bing`): Bing's index is also used by other search engines and AI tools. Steps: go to bing.com/webmasters, sign in, and use "Import from Google Search Console" (fastest), or add the site and verify. Submit the sitemap. Turn on IndexNow if their platform offers it.
4. **Google Analytics** (`site_ga`): shows who visits and what they read. Steps: create a GA4 property at analytics.google.com, copy the Measurement ID (starts with G-), and add it where their platform takes it. If it's already on the site, only confirm the ID.
5. **Google Business Profile** (`site_gbp`, local businesses): link the website on the profile.

Rules:
- Never say where a setting lives on their platform unless the member shows you the screen or you can see it in the browser. Say "look for a tracking code or analytics setting in your site's settings" instead.
- Claude can do these steps in the browser with the member watching, only when they ask, and never types a password. Verification and DNS changes are the member's to approve.
- After setup: once a post is live, suggest "Request indexing" for its URL in Search Console, and submit it in Bing.
- Every 3 months (with the content check-in), offer a quick look at Search Console: top searches, pages that show up but don't get clicks (fix the title and meta description), and posts to refresh.
