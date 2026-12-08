# Programmatic system design

## Pipeline

Separate ingestion, normalization, validation, eligibility selection, rendering, review, release and observation. Keep raw inputs immutable and transformations versioned. Use stable keys; do not build identity from a mutable display name. Normalize casing, units, currency, locale and timezones deliberately. Retain source and date per claim when a page combines feeds.

Make the generator deterministic for identical data/template versions. Escape text and attribute values, allow only appropriate URL schemes, validate slugs, and avoid executing source HTML or spreadsheet formulas. Keep credentials outside generated files. Use bounded jobs and manifests; do not equate completed generation with publication.

## URL and index design

Choose one stable canonical URL per distinct entity/task/locale. Review whether alternate sorts, filters and combinations deserve indexing; control unnecessary URL spaces at their source. Use crawlable hubs and links suited to visitors. Do not create an all-to-all link graph solely to distribute ranking signals. Keep sitemap eligibility and lastmod tied to the chosen canonical, indexable, meaningful page state.

Treat pagination, search results, filters, translations, downloadable data and entity detail pages separately. Coordinate technical rules before generating. If a URL must leave the index, use the intended status/directive with crawler access as necessary rather than assuming robots disallow removes it.

## Unique utility

Write a one-sentence value explanation for each page family and confirm it on actual records. Examples include genuinely available inventory with relevant filters, original data comparisons, meaningful integration instructions, or accurate location-specific services. A unique title plus rearranged boilerplate is not proof of unique utility. Review near-duplicates manually; a similarity score is a screening heuristic, not a search-engine threshold.

## Maintenance economics

Estimate source refresh costs, editorial effort, support burden, crawl/render load, conversion opportunity and retirement frequency. Choose a pilot size the team can review. The maximum page count is constrained by valid useful data and maintenance capacity; the raw number of keywords does not set it.
