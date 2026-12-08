---
name: muse-seo-auditor
description: Audit website SEO using reproducible evidence, scoped crawling, search data, representative page checks, and prioritized implementation tickets. Use for complete SEO audits, quick site reviews, prelaunch assessments, competitor gap diagnostics, health checks, or validating a delivered SEO audit across technical, content, links, local, ecommerce, and AI visibility.
---

# Muse SEO Auditor

Deliver a diagnosis that another person can reproduce and act on. Establish coverage before judging the site. Use Muse SEO Director for program coordination and its project contract when available; this skill can also produce a standalone audit.

## Establish the audit contract

- Record domain/properties, business goals, markets, platform, audit purpose, source access, excluded areas, and maximum crawl/sample scope.
- Inventory supplied exports before requesting new work. Preserve original files, filters, timezones, date windows, crawl start/end, and row/URL counts.
- Distinguish public page evidence from verified-property information. Without Search Console or equivalent data, do not claim actual Google index status, search traffic, penalties, or full keyword coverage.
- Start immediately with available evidence; ask for only the missing data that blocks the next consequential conclusion.
- Copy [audit scope](assets/audit-scope.md), [URL sampling](assets/url-sample.csv), and [finding record](assets/finding-template.json).

## Build representative coverage

Use [the evidence protocol](references/evidence-protocol.md). Inventory URLs from the site's navigation, sitemaps, CMS/export, crawl, search landing pages, backlinks and logs where available. Record the provenance and date of each inventory. Union and deduplicate carefully; preserve original URLs and explain normalization rules.

Stratify by template, market/language, traffic/value band, indexability, age, depth and unusual states. Include zero-traffic pages and orphan candidates rather than only winners. Check key commercial pages directly. For JavaScript sites compare original HTML, rendered content and actual user interaction where needed. Record failed requests, denied access, crawl limits and inaccessible areas.

A small public sample supports a sampled audit. Do not extrapolate exact site-wide counts from it. A site: query is neither an index inventory nor a precise page count.

## Run the diagnostic passes

Use [the audit matrix](references/audit-matrix.md) to select checks and specialists. For each finding separate mechanism, observed evidence, business implication, uncertain alternatives, and the next test.

1. Verify site/property and measurement context; reconcile current dates, deployment changes and business seasonality.
2. Inspect discovery and access: URLs, links, robots, network/server status, sitemap inventory and crawler restrictions.
3. Inspect rendering and indexability: content availability, directives, declared/selected canonicals, duplicate families, crawl/index evidence.
4. Review information architecture, intent coverage, differentiated content, titles/snippets/headings, internal links and orphan candidates.
5. Assess representative page experience, accessible content, mobile behavior and field performance where available.
6. Review entity/structured-data consistency and applicable rich-result eligibility, with current feature documentation.
7. Add relevant local, ecommerce, international and media passes; mark irrelevant domains not applicable with a reason.
8. Assess legitimate external reputation/link opportunities and engine-specific answer/AI visibility using their own sources and methods.
9. Reconcile findings across passes. A blocked crawl may explain a noindex check that could not run; a declared canonical is not evidence that the engine selected it.
10. Produce recommendations with tests. Do not automatically delete content, disavow links, replace robots rules, bulk redirect pages, or alter live systems as part of diagnosis.

## Turn findings into work

Create an issue ID, workstream, title, affected URLs/templates, evidence IDs, impact 1–5, confidence 0–1, effort estimate, risk, owner, status, recommended action, acceptance test, rollback, and dependencies. Use the shared Muse project contract when the director is installed.

Validate a serious issue with a second relevant source or direct reproduction when practical. If evidence conflicts, preserve both observations and explain possible timing/scope differences. Rank critical availability, security and accidental exclusion incidents before normal optimization work. Use a documented scoring heuristic for remaining work and show uncertainty.

Group template-level fixes once and attach representative URLs plus affected-count methodology. Avoid a thousand duplicate tickets or claiming each linter warning has equal business impact. Never treat title length, meta-description length, word count, keyword density, or a proprietary health score as universal search-engine pass/fail rules.

## Deliver and verify

Produce [the audit report](assets/audit-report.md), the finding register, the reproducible evidence appendix, and a sequenced implementation queue. Lead with the material business risks and opportunities. State which checks completed, failed, were sampled or remain blocked.

After an approved fix, rerun its acceptance test against the deployed scope and retain new evidence. Mark implemented and verified separately. Track recrawl/indexing changes and business outcomes later without promising a fixed timeline.

Read [official sources](references/sources.md) before mutable technical or feature claims. Cite sources for policy/feature guidance and actual page/export evidence for this site's findings. An audit report's existence is not evidence of improved rankings.
