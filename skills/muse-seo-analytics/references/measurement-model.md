# Measurement model and report reconciliation

## Source map

| Source | Useful for | Limits to preserve |
| --- | --- | --- |
| Google Search Console | Search visibility and clicks within the selected property/report | Aggregation, canonical attribution, privacy omissions, row limits, freshness, report-specific definitions |
| GA4 or another analytics system | On-site behavior and modeled/attributed business outcomes | Consent, collection loss, identities, channel definitions, attribution, timezone and currency |
| Bing Webmaster Tools | Bing search, crawl/index information, and supported AI reports | Surface-specific metrics, report scope, reporting history and sampling |
| Server/CDN logs | Actual requests and technical patterns | Bot verification, caches, proxy fields, retention, privacy and absence of user intent |
| Third-party rank/citation tools | A repeatable sample of selected queries/prompts | Location/device/model/prompt variation, sample bias, vendor coverage and cost |

Use a metric dictionary: name, definition, source field, scope, unit, dimensions, period, aggregation, inclusion/exclusion rule, and caveats. Avoid joining person-level data unnecessarily. Keep personal information out of SEO evidence bundles.

## Reconcile before interpreting

Search Console table rows and chart totals may differ because of aggregation and omitted or limited rows. Page-level and property-level impressions are not interchangeable; do not add them. The Search Analytics API returns a bounded set of rows, not a promise of every observation. Aggregate CTR from underlying counts. Compute weighted position only within one compatible metric definition and report its impression coverage.

GA4 sessions, users, and search clicks answer different questions. Confirm the traffic dimension's scope and acquisition definition, and retain the chosen attribution model. Modeled or fractional credit can be valid while still not showing the incremental effect of an SEO change. Audit event changes and reporting identity before interpreting a sudden discontinuity.

## Current AI reporting

Google's December 1, 2026 release notes and current optimization guide describe clicks and CTR in generative AI performance reports, AI query groups and impression share in Insights, platform-property reporting, and property groups. Inspect the actual property and current export/API documentation before using these fields. Some help pages or stored exports may describe older functionality; do not let an old impression-only assumption override observed current availability.

Record whether a figure is a broad search total, an AI subset, a topic/query-group measure, or a property-group rollup. Do not sum overlapping views. Keep group/topic denominators explicit and avoid presenting impression share as market-wide share of all AI engines.

Bing's AI Performance documentation describes citation counts, cited-page activity, and sampled grounding queries across supported experiences. These observations do not establish position, authority, or the role of a page inside an individual answer. Keep current report definitions with each export and separate citations from referral clicks.

For third-party experiments, fix a prompt set and report repetitions, model/engine, language, location, date, sampling method, and denominator. A few manual answers are an exploratory sample, not a population estimate. Keep no-observation and unknown distinct.

## Report useful decisions

Show the largest absolute contributions first, followed by segmented diagnoses and the evidence needed to test them. Explain whether the result is a measured change, a plausible mechanism, or a recommendation. Preserve failed checks and missing access. Do not label a dashboard refresh or a submitted tracking change as verified measurement.
