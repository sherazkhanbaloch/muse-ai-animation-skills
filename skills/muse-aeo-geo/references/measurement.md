# AI and answer visibility measurement

## Prompt panel

Build a representative task panel from real queries, customer questions, support logs and market research. Redact private data. Label exploratory prompts separately from the fixed measurement panel. Preserve exact wording, brand inclusion, locale, language, search mode, engine, model/version if exposed, date/time, account/personalization conditions, and repetition number. Model/API answers may differ from a consumer product's UI; state the actual surface tested.

Use multiple observations across time for unstable outputs. Set repetitions and sampling budget before seeing outcomes. An example design of several repeated runs is an operational choice, not a statistically universal minimum. Record failed or unavailable runs; do not turn them into negative citations or zeros. Repeated runs may be correlated, so do not automatically treat each as an independent user.

## Metrics

- Brand mention rate: completed eligible responses mentioning the verified entity divided by completed eligible responses. Include the numerator and denominator.
- Cited-response rate: completed eligible responses linking the target domain/page at least once divided by completed eligible responses. Deduplicate within a response.
- Citation correctness: reviewed citations that actually support the attributed claim divided by reviewed citations, with the review sample and rubric.
- Competitive visibility: comparable panel results for specified competitors, keeping brand-biased questions separate.
- Business outcome: referred visits, engaged actions and conversions with attribution/consent/referrer limitations stated.

Keep native impression share distinct from panel citation rate. Keep citations distinct from link clicks and recommendations. Domain matching must use normalized host boundaries, not a substring that includes lookalike domains. Verify redirects and actual cited content. Report engine/locale/task segments; avoid a composite rank that hides denominators.

## Native reports and current changes

Official Google documentation checked on 2026-12-09 describes Search generative AI clicks, impressions and CTR, with limits and differing page/property aggregation. Insights query groups and impression share provide additional context. Capture actual property availability, exported fields, filters and row limits; a feature in the UI may not be in a connector/API. Do not claim missing reports mean zero visibility. Do not assume page totals sum to a property total.

Sources: https://support.google.com/webmasters/answer/16984139 ; https://developers.google.com/search/docs/fundamentals/ai-optimization-guide ; https://developers.google.com/search/updates

Read engine report definitions at execution time. For Bing, use the current available AI reporting definitions; for other engines use authentic reports or labeled sampled observations. A referral-only analysis misses exposures without a click and traffic with lost referrers.

## Experiments

Specify a primary outcome, stable prompt/cohort panel, treatment, comparison, start/end criteria, materiality threshold, guardrails and stopping rule before release. Preserve other changes, model releases, seasonality, new competitors and source-index updates as confounders. Use enough traffic/time for the chosen decision; otherwise report an inconclusive result. Avoid repeatedly changing prompts until a favorable answer appears. Use Muse SEO Analytics for causal designs and uncertainty.
