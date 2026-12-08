# Migration runbook

## Define scope and risk

A domain move, path redesign, CMS replacement, and hosting move produce different failure modes. Document what actually changes and preserve everything else when practical. Avoid combining a major content rewrite, URL overhaul, analytics redesign, and infrastructure move without enough evidence and rollback capacity to diagnose the result.

The phased workflow below is Muse's operating method. It is not an engine guarantee.

## Readiness gates

| Gate | Concrete evidence |
|---|---|
| Inventory | Sources, coverage limitations, valuable legacy URLs, template segmentation |
| Mapping | Relevant successors, intentional removals, resolved conflicts and loops |
| Destination | Real content, correct statuses/directives, tested journeys and metadata |
| Release | Versioned artifacts, owner, launch window, authorization, rollback |
| Observation | Working analytics/logs/inspection access and agreed incident thresholds |

Test patterns with the actual routing engine. CSV rows do not model regex ordering, rewrites, edge rules, trailing-slash normalization, or encoded path handling completely. A seemingly valid map can be implemented incorrectly.

## Rollback design

Define symptoms that justify rollback or hotfix: critical journeys broken, widespread 5xx, redirect loops, wrong-site redirects, or accidental broad exclusion. Record which configuration version to restore and who can restore it. A rollback of application files may not restore DNS, data writes, caches, or content; account for these separately.

Do not automatically reverse a move for normal ranking volatility. First distinguish accessibility/configuration incidents from lagging crawl/index signals and unrelated demand changes. Repeated direction changes can complicate diagnosis and URL processing.

## Engine-specific actions

For permanent URL changes, Google's guide recommends permanent server-side redirects where possible, relevant destinations, and avoiding chains. It recommends retaining redirects generally at least a year. Change of Address is for appropriate domain/subdomain moves, not every path or protocol change. Verify current applicability, including site variants, when preparing a submission. [Migration guide](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

Avoid a homepage fallback for unrelated removed pages; choose a meaningful successor or a genuine missing-resource outcome. Reconcile new canonicals and indexing settings with the new URL structure. A live check should inspect both HTTP behavior and the actual destination content.

## Monitoring design

Choose representative critical URLs for frequent status/content checks. Segment analytics by old/new URL family, country, device, template, branded/nonbranded queries where data allows, and conversion type. Annotate launch time, staggered releases, promotions, seasonality, tracking changes, and outages. Compare actual destination indexing and selected canonical evidence when available; do not rely on a single `site:` query.

Retain old-domain ownership, HTTPS certificates, and operational redirects while still needed. Audit legacy links after scheduled infrastructure changes so a completed migration is not accidentally undone later.
