# Technical diagnosis playbook

## Decision table

| Symptom | Establish first | Candidate investigation | Evidence that distinguishes causes |
|---|---|---|---|
| URL absent from a crawl | How the crawl was seeded and scoped | Orphan, blocked path, rendered-only link, excluded parameter | CMS/sitemap inventory plus source and rendered link checks |
| Discovered but not indexed | Whether the URL merits independent indexing | Crawl scheduling, site load, URL duplication, low distinctive value | Inspection state, logs, final response, similar pages |
| Crawled but not indexed | Actual crawled version and canonical selection | Duplicate, soft 404, content/rendering quality, intent mismatch | Inspection, fetched body, selected canonical, template sample |
| Indexable but not ranking | Relevant query/market and measurement basis | Relevance, competition, demand, quality, SERP changes | Segmented performance and current results; no automatic technical diagnosis |
| Sudden broad exclusion | Exact onset and deployment history | Robots/noindex/canonical/WAF/config regression | Before/after configuration and representative live requests |
| Traffic decline with stable indexing | Affected segments and source consistency | Demand, CTR, ranking, SERP or analytics change | Query/page/device/country decomposition |

These are diagnostic branches, not definitive interpretations of a Search Console label.

## URL intent matrix

- **Primary page:** accessible content, intended indexable, consistent preferred URL signals, reachable links.
- **Duplicate alternate:** choose a strategy that matches whether visitors still need this URL; consolidate signals or redirect a redundant route.
- **Excluded public page:** allow the relevant crawler to observe the noindex directive; do not simultaneously hide that directive behind robots.txt.
- **Private content:** enforce authentication/authorization. Robots.txt and noindex do not secure data.
- **Moved page:** select a relevant successor and test permanent redirects when the move is permanent.
- **Gone page:** return an appropriate missing-resource response when no relevant successor exists.

Do not deploy contradictory exclusions as a generic defensive bundle. A canonical, noindex, disallow, and redirect all mean different things.

## Ticket definition

For each ticket capture the configuration owner, affected template, representative URL, before/after behavior, potential blast radius, rollout cohort, test commands/tool steps, expected observations, rollback artifact, and monitoring period.

An acceptance test should be falsifiable: for example, a direct request returns 200, the rendered main article is present without interaction, canonical points to the intended URL, and no robots exclusion remains. Keep Google-index checks in a separate follow-up because recrawling may lag deployment.

## Evidence handling

Record source HTML and rendered HTML separately. For authenticated reports record property, data range, filters, dimensions, export limits, and access date. Treat `site:` searches as spot checks, not exhaustive index counts. Do not infer a site-wide percentage from an undocumented convenience sample.

Official behavior references: [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), and [search stages](https://developers.google.com/search/docs/fundamentals/how-search-works). All workflow prioritization and ticket design above are Muse operating heuristics.
