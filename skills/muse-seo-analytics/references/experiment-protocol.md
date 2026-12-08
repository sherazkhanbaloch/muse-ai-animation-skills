# Controlled SEO experiment protocol

This is a Muse research workflow, not a search-engine ranking rule.

## Preregister the question

Write one falsifiable hypothesis: changing a specific element for a defined set of pages will affect a specified outcome through a stated mechanism. Choose one primary metric and guardrails, a minimum effect worth implementing, an analysis window, and an explicit decision rule before viewing post-treatment results. Preserve the plan version and all deviations.

## Choose the unit and counterfactual

SEO changes are commonly exposed at the URL, template, or cluster level, not a randomized user session. Prefer random assignment across enough comparable page clusters when feasible. Match or stratify on template, baseline demand, traffic trend, intent, market, and device mix. Check that treatment and control have useful pre-period comparability.

Inspect interference: internal links, navigation, canonicals, shared templates, overlapping queries, and sitewide signals may affect controls. A split that changes the control through shared assets is not clean. If sitewide treatment prevents a credible control, use an interrupted time series or other observational design with explicit assumptions and weaker causal claims. Never cloak materially different content to bots and users for a test.

## Plan sufficient observation

Account for historical variability, seasonality, autocorrelation, treatment cluster count, crawl/discovery delay, and expected effect size. Establish sample-size/power needs using a suitable statistical method and actual baseline data; do not invent a universal number of days or sessions. Define exposure readiness separately from calendar launch. Freeze unrelated changes where practical and log unavoidable ones.

## Implement and validate

Prepare exact code/content changes, affected URL list, assignment record, rollback artifact, and guardrail thresholds. Check prior authorization; obtain only missing approval after making the work reviewable. Verify the treatment actually shipped, is visible in rendered output, and leaves controls unchanged. Record timing and crawl/index evidence as available.

## Analyze and decide

Compare the prespecified outcome against the credible counterfactual. Evaluate baseline imbalance, pre-trends, attrition, heterogeneous segments, contamination, and missing data. Show effect magnitude and uncertainty; avoid repeated significance checking or changing the primary metric after seeing results. Account for multiple comparisons when testing multiple hypotheses.

Use outcomes `adopt`, `reject`, `inconclusive`, or `invalid implementation`, with reasons. A statistically uncertain result is not automatically evidence of no effect. A significant result can still be too small or operationally risky to justify rollout. Document practical impact, guardrails, limitations, and rollout/rollback decision. Reuse the finding only within a defensible scope; one template's result is not a universal SEO law.
