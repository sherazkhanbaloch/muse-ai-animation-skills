---
name: muse-seo-recovery
description: Diagnose and recover from organic traffic drops, deindexing, failed SEO releases, ranking volatility, manual actions, hacked or spammed content, and algorithm-related concerns. Use for an SEO incident, sudden losses, search penalties, unexplained visibility changes, or an evidence-based recovery plan for Muse.
---

# Muse SEO Recovery

Stabilize real failures, identify the scope of loss, and test explanations before making broad changes.

## Open an incident record

1. Record the first observed change, affected business outcome, severity, exact properties, markets, page groups, and available data.
2. Preserve raw exports, screenshots, relevant logs, and recent deployments before changing the site.
3. Read [triage decision tree](references/triage.md) for the investigation order and evidence matrix.
4. Read [remediation and review](references/remediation.md) for technical recovery, content reassessment, manual actions, and security handling.
5. Recheck current [official sources](references/sources.md) and the actual platform notices; never infer a manual action from a third-party score.
6. Use [incident record](assets/incident-record.md) and [hypothesis ledger](assets/hypotheses.csv).

## Stabilize urgent failures

- Check whether customers can access the site and complete critical actions. Treat an outage, active compromise, or broad accidental exclusion as an operational incident.
- Check existing authority and the relevant rollback/runbook. Prepare the precise reversible fix and use authorization already granted.
- Avoid mixing unrelated optimizations into emergency recovery. Preserve a before/after artifact and the exact rollout time.
- Escalate active compromise to the authorized security/site owner. Do not inspect credentials, publish exploit details, or claim eradication from a superficial SEO check.
- Keep urgent factual updates separate from speculative explanations of rankings.

## Verify the signal

1. Compare search-source clicks/impressions with analytics visits and business outcomes. Confirm that tracking or consent changes did not create a measurement-only drop.
2. Check data freshness, selected property, report, timezone, filters, search type, aggregation, and incomplete days.
3. Segment brand/nonbrand, template, query intent, country, device, new/existing URLs, and search surfaces where supported.
4. Compare meaningful equivalent windows and seasonality. Do not conclude a penalty from a normal weekly dip or a recent partial day.
5. Use Muse SEO Analytics for reproducible calculations and current Google/Bing AI-report distinctions.

## Inspect technical and indexing causes

- Compare relevant releases, CMS/plugins, infrastructure, DNS/CDN, redirects, canonicals, robots directives, authentication, and rendering changes to the onset.
- Inspect affected and unaffected representative URLs using live HTTP/rendered evidence and available search-console reports.
- Separate submitted, crawled, indexed, selected canonical, eligible, and ranked states; a sitemap submission or live test does not prove index inclusion.
- Check server errors, blocked resources, wrong canonicals, accidental `noindex`, broken internal links, empty templates, and migration mapping.
- Quantify affected templates/URLs from evidence rather than extrapolating one page to the whole site without a shared cause.
- Hand implementation details to Muse Technical SEO or Muse SEO Migrations with a concrete diagnosis and acceptance checks.

## Test competing explanations

| Signal | Investigate before concluding |
| --- | --- |
| Analytics sessions fell while search clicks stayed stable | Tagging, consent, redirects, attribution, or landing-page behavior |
| Impressions fell across a template after a release | Indexability, canonical, content/rendering, internal discovery, or demand changes |
| Clicks fell with stable impressions | Query/device mix, result presentation, competitors, feature changes, and CTR |
| Demand fell across relevant queries/competitors | Seasonality, market demand, events, and changing terminology |
| Large sustained ranking losses | Technical failures, content usefulness, competition, policy issues, and confirmed system updates |
| A Manual Actions or Security Issues notice exists | The exact reported scope and the official remediation process |
| Vendor backlink scores changed | Provider methodology/coverage and live evidence; not automatic harm |

## Assess policy and algorithm concerns

1. Check actual Manual Actions and Security Issues reports when access exists; label missing access honestly.
2. Verify announced search-system updates and their rollout dates from official sources. Temporal overlap supports a hypothesis, not a causal diagnosis.
3. For update-related analysis, follow current guidance on waiting for rollout completion and a suitable finalized comparison window.
4. Evaluate affected content against the user's intent and the site's actual original contribution, accuracy, maintenance, and trustworthy presentation.
5. Avoid cosmetic mass rewrites, arbitrary word-count changes, date refreshing, or deleting sections solely because traffic dipped.
6. Do not invent an E-E-A-T score or claim every loss is a penalty. Record counter-evidence and alternative explanations.
7. Route known artificial-link issues to Muse Off-Page SEO; do not default to disavowal.

## Remediate and verify

- Prioritize the smallest change that addresses the evidenced failure; state the mechanism and expected operational result.
- Record the affected scope, implementation owner, dependencies, acceptance tests, rollback conditions, and monitoring window.
- For manual actions, remediate the actual policy violations across the relevant scope and prepare a factual reconsideration record; submit only within authorization.
- For security issues, verify authorized containment and remediation with the responsible team before requesting review.
- Preserve completed fixes and monitor crawl/index/ranking/business outcomes separately. Technical correctness can be verified before traffic recovery.
- Do not promise reinstatement, timing, ranking recovery, or return to a historical traffic level.

## Deliver a recovery decision

Return confirmed failures, unresolved hypotheses, counter-evidence, immediate actions, staged improvements, and what additional evidence would change the diagnosis.
Keep `proposed`, `implemented`, and `verified` statuses distinct. Record post-change evidence IDs for completed acceptance tests.
Map the incident into Muse SEO Director's contract when present and coordinate the relevant specialists by skill name.
Close an operational incident only against its recorded acceptance criteria; leave long-term search outcomes under observation rather than calling them guaranteed.
