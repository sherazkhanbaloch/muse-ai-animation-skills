# Crawl, rendering, and URL-space operations

## Large-site sampling

Stratify by business importance and implementation behavior. Include at least one normal, empty, removed, newly published, slow, parameterized, and paginated case for each relevant template. Choose sample size based on population heterogeneity and risk; no fixed sample proves all URLs correct. Reuse existing authorized exports before commissioning a new paid crawl.

Join crawl records with server logs using normalized host and path rules that preserve meaningful case, query values, encodings, and locale segments. Do not casually strip every parameter. Verify crawler identity using the provider's current documented method before attributing log traffic to a search engine. Store aggregate findings when raw logs include user identifiers.

Track useful URL discovery, fetch status, resource load, recrawl frequency, and crawl concentration. A high count of crawler requests is not a success metric by itself. Date-filter comparisons and deployment annotations make wasted fetches and delayed discovery easier to interpret.

## JavaScript test matrix

| Case | Observe |
|---|---|
| Direct deep link | Status, body, title, links, hydration errors |
| API failure or missing entity | Accurate missing/error status and user-visible fallback |
| Slow script or resource | Essential content availability and render completion |
| Consent dialog | Whether content/resources remain inaccessible without interaction |
| Client navigation | URL, metadata, history, canonical and structured-data updates |
| Initial versus rendered directives | Inconsistent robots/canonical changes |

Inspect both versions; prefer predictable server behavior where feasible. Server rendering can improve reliability but is not a universal ranking requirement. Google's JavaScript documentation warns against relying on script removal of an initial noindex. [Source](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

## Facets and pagination

Create an explicit indexable facet allowlist based on independent demand, real inventory, and useful content. Keep the remaining URL space bounded. A robots block reduces crawling but does not by itself deindex existing URLs; sequence cleanup according to actual indexed state and business intent. Use consistent parameter conventions and constrain duplicate or nonsensical combinations. Test empty-result and nonexistent-pagination states. [Facet guidance](https://developers.google.com/crawling/docs/faceted-navigation)

Give distinct paginated content stable discoverable URLs with ordinary links. A load-more control is not sufficient evidence of discoverability. Avoid treating every later page as a duplicate of page one when its items differ. Verify important items are reachable independently of a particular viewport. [Pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)

## Sitemaps and submitted URLs

Reconcile intended indexable URLs, actual URL responses, canonical selection, and modification dates. Split by useful operational segments when that helps diagnosis. Validate the current protocol limits before generation; do not submit staging/private/excluded URLs. A sitemap is discovery input, not proof of indexing, and omitting a URL does not remove it from search. [Sitemap overview](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)

## Release verification

Record the expected response matrix before changing robots, routing, canonical templates, or caching. Check cached and uncached responses and more than one template. Keep an easily reversible previous configuration. Route a production-wide indexing or access regression to the incident owner immediately, and avoid bundling unrelated optimization changes into the fix.
