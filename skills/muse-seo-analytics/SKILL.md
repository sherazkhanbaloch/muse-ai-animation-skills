---
name: muse-seo-analytics
description: Measure SEO and AI-search outcomes with Search Console, GA4, Bing Webmaster Tools, exports, dashboards, forecasts, attribution analysis, and controlled experiments. Use for organic traffic reporting, performance comparisons, conversion analysis, measurement design, SEO testing, AI citation measurement, or evidence-based prioritization for Muse.
---

# Muse SEO Analytics

Measure visibility, visits, and business outcomes with explicit scope and uncertainty.

## Define the decision

1. State the decision the analysis should support and the business outcome that matters.
2. Inventory available properties, permissions, reports, exports, conversion definitions, paid tool costs, and missing data.
3. Record site/property, report, dates, timezone, dimensions, filters, aggregation, freshness, and coverage before calculating metrics.
4. Read [measurement model](references/measurement-model.md) for source reconciliation and current AI reporting.
5. Read [experiment protocol](references/experiment-protocol.md) before causal claims or a live SEO test.
6. Read [export helper](references/export-helper.md) before running the bundled script.
7. Recheck [official sources](references/sources.md) for report/API changes and applicable metric definitions.

## Establish the measurement model

- Separate eligibility/indexing, search impressions, clicks, sessions, engaged visits, key events, revenue, and retained customers.
- Choose a primary business metric plus diagnostic metrics and guardrails. Record units and whether revenue is gross/net, observed/attributed/modeled.
- Audit event definitions, duplicate events, cross-domain transitions, consent behavior, currency, internal traffic, and implementation changes before trusting trends.
- Keep user-, session-, and event-scoped dimensions distinct. Record attribution model and lookback assumptions; a model allocating credit does not prove incrementality.
- Preserve source exports and a reproducible transformation log. Never invent missing rows, search volumes, or revenue.

## Gather and reconcile

1. Use the verified property and read-only access where available. Check existing permission before new paid reports or scheduled monitoring.
2. Retrieve comparable finalized periods and retain incomplete-data flags. Paginate within documented API limits while acknowledging that complete row coverage may still be unavailable.
3. Keep page, query, country, device, search type, appearance, and brand/nonbrand segments explicit; define the brand classifier and inspect ambiguous terms.
4. Do not add overlapping property, page, query, or appearance aggregates as if they were independent observations.
5. Explain differences between search clicks and analytics sessions using scope, timezone, attribution, privacy, browser behavior, canonical assignment, and export limits.
6. Keep anonymized/omitted queries and provider truncation visible in the report. An absent query or URL is unknown, not automatically zero.

## Calculate and compare

- Compute CTR from summed clicks divided by summed impressions within a compatible scope; do not average row CTRs.
- Weight average position by impressions only across compatible rows. State when coverage is partial and avoid treating a changing query mix as a rank change for a fixed query.
- Distinguish percentage change from percentage-point change. With a zero baseline, show absolute change and leave relative growth undefined.
- Compare equivalent windows and annotate weekdays, seasonality, promotions, inventory, migration, tracking, and search-system changes.
- Rank contributors to change by absolute business or click impact as well as relative change; tiny bases can produce exaggerated percentages.
- Use [report brief](assets/report-brief.md) for a narrative that separates observations, hypotheses, tests, and next actions.

## Use the offline helper

Run `scripts/search_export.py` with Python 3 and normalized CSV exports; it makes no network requests.

```bash
python3 <skill-dir>/scripts/search_export.py current.csv \
  --context current-context.json --keys date,page --group-by page \
  --baseline baseline.csv --baseline-context baseline-context.json \
  --output comparison.json
```

Copy [context template](assets/export-context.json) and replace every unknown value before running. List all dimensions defining a unique row in `--keys`.
Use actual context from the export; do not alter scope declarations just to make a rejected comparison pass.
The helper summarizes supplied rows, rejects duplicate grain keys and invalid counts, preserves missing positions, and refuses mismatched/incomplete/overlapping comparison periods.
It cannot verify vendor completeness, infer missing rows, join incompatible reports, or establish causality.
Keep raw dimensions as data; if later exporting them to spreadsheets, escape formula-like cells.

## Measure AI search separately

- Inspect currently available Google generative AI reports, Insights query groups/impression share, platform properties, and property groups instead of assuming an older reporting limitation.
- Record exact report names, available metrics, property scope, export/API availability, and filters. Do not invent an API field because the UI supports it.
- Keep Google AI metrics, Bing citation metrics, third-party prompt samples, referral sessions, and business outcomes separate.
- Define the denominator for mention/citation rates and preserve sampled prompts, engine/model, location, language, date, and repetitions.
- Avoid double-counting AI data already included in a broader search total. A citation count is not a ranking or a visit.
- Coordinate retrieval/content hypotheses with Muse AEO GEO and scope gaps with Muse SEO Director.

## Test and forecast responsibly

Use [experiment plan](assets/experiment-plan.md) to preregister the hypothesis, treatment unit, control, primary metric, minimum meaningful effect, duration, exclusions, and stopping/rollback rules.
Select comparable page clusters and check pre-period trends, interference, crawl exposure, and implementation fidelity.
Report uncertainty and power limitations; mark inconclusive results as inconclusive. A before/after improvement alone does not establish causation.
Build forecasts as labeled scenarios with traffic, CTR, conversion, and value assumptions; avoid extrapolating one keyword CTR curve across all devices or search features.
Show sensitivity, confidence limits where justified, and which inputs are measured versus assumed. Do not promise a ranking or revenue result.

## Deliver and verify

Return the metric dictionary, data coverage, reproducible calculations, material findings, competing explanations, prioritized decisions, and a follow-up measurement plan.
For each recommendation preserve evidence IDs, affected scope, confidence, acceptance test, owner, status, and dependencies; map to Muse SEO Director's contract when available.
Mark implemented tracking changes separately from verified event collection and subsequent business effects.
Hand real traffic incidents to Muse SEO Recovery and implementation work to the relevant specialist.
