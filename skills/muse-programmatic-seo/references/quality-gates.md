# Quality and rollout gates

## Gate A: provenance and intent

Document the data origin, reuse basis, owner, refresh method, intended task, factual coverage and why the proposed URLs differ. Obtain actual evidence for service areas, compatibility, availability and comparisons. Use a single useful overview instead of sparse permutations when appropriate.

## Gate B: record eligibility

Check mandatory facts, allowed values, units, dates, stable IDs, URL collisions and unexpected nulls. Treat unknown and zero distinctly. Quarantine unreliable records and record why. Identify exact duplicates automatically; review similar outputs and outliers. A required-field check cannot determine truth or usefulness.

## Gate C: template and page review

Inspect representative and adversarial records in the actual rendering environment. Verify main content, interaction, accessible media, internal navigation, mobile layout, performance, canonical/directives/status, structured data and conversion path. Require visible copy to reflect real data. Preserve reviewer evidence, template version and known issues.

## Gate D: controlled release

Define batch size, eligible URL manifest, selected reviewers, existing authority, deployment owner, monitoring, pause trigger and rollback. Release a bounded pilot. Keep unpublished records out of public sitemaps and navigation. Protect staging; noindex alone does not keep data private. Do not broadly remove noindex or robots rules without checking the actual environment.

## Gate E: expansion and lifecycle

Evaluate representative indexed/excluded cohorts, engagement and conversion usefulness, performance and maintenance cost. Distinguish insufficient observation time from failure. Expand incrementally; maintain stop conditions for bad data, empty pages, duplication, crawl waste, customer confusion and policy concerns. Re-evaluate retired/merged/stale entities using semantic relevance.

## Official sources

Checked 2026-12-09; reread before policy-dependent decisions.

- Scaled content and doorway abuse: https://developers.google.com/search/docs/essentials/spam-policies
- Automated content accuracy and value: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Faceted URL management: https://developers.google.com/crawling/docs/faceted-navigation
- Large/frequently updated site crawl management: https://developers.google.com/crawling/docs/crawl-budget
- Technical eligibility is not an indexing guarantee: https://developers.google.com/search/docs/essentials/technical

The gates and helper thresholds are Muse's operational safeguards, not proprietary Google ranking factors or a guarantee of search performance.
