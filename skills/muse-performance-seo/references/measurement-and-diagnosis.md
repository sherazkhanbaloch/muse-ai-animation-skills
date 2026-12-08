# Measurement and diagnosis

## Field and lab questions

Use field data to ask what real users experienced in a defined population. Use lab traces to reproduce a problem and identify the work causing it. Neither replaces the other. Compare URL data with URL data and origin data with origin data; preserve fallback labels and missing-data states.

Google's current Web Vitals guidance uses LCP, INP, and CLS with good thresholds of 2.5 seconds, 200 milliseconds, and 0.1 respectively, assessed at the 75th percentile. A standard page-load Lighthouse run does not measure field INP; TBT can be a related diagnostic proxy. [Web Vitals](https://web.dev/articles/vitals)

Choose testing environments that match affected users. Record cold/warm cache, device emulation, CPU/network throttling, location, extension interference, and whether a consent or login state changes the page. A single score should not determine a deployment decision.

## Bottleneck worksheet

| Observed symptom | Useful next evidence | Common candidate changes to evaluate |
|---|---|---|
| Late first byte | Backend timing, redirects, cache hit rate | Query/cache/application/CDN changes |
| Late critical image | Network discovery and priority trace | Earlier discovery, responsive sizing, critical priority |
| Resource ready but element late | Main-thread and render trace | Reduce blocking CSS/JS, stabilize rendering |
| Slow interaction | Event timing and long task attribution | Split work, defer noncritical tasks, reduce layout churn |
| Layout movement | Layout-shift attribution over full journey | Reserve space, stabilize injected UI/fonts |

This table is a diagnostic heuristic. Confirm the cause in the target stack; do not apply every possible optimization to every site.

## Change design

Favor changes with a clear target, bounded affected area, and observable acceptance test. For a new image pipeline, compare real output dimensions, visible quality, cache headers, source-set selection, and LCP timing. For a JS change, compare interaction traces and functionality. For a font change, test representative scripts and layout widths.

Do not rewrite an entire stack solely because a synthetic report assigns a low score. A targeted backend or resource fix may address the actual bottleneck. Conversely, repeated client architecture bottlenecks can justify larger changes when the evidence and business case support them.

## Reporting

State the metric, unit, percentile, population, period, source, uncertainty, and data type together. Report a field pass only for the available relevant dataset. If a page has insufficient CrUX data, use authorized RUM or transparent lab evidence and preserve that limitation. A metric improvement supports a UX conclusion; revenue or ranking causality requires separate evidence.
