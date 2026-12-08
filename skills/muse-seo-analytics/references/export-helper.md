# Search export helper contract

Use `scripts/search_export.py` with Python 3 standard library. It reads CSV and JSON locally and writes JSON; it does not fetch, crawl, edit a site, or send data anywhere.

## Inputs

CSV requires `clicks`, `impressions`, and all row-grain dimensions declared with `--keys`. Optional `position` supports compatible web-search exports. Headers are case-insensitive; spaces become underscores. Common `Top pages`, `Top queries`, `Pages`, `Queries`, `Dates`, and average-position aliases are normalized. Other vendor headers require explicit preprocessing into the contract; never guess a metric's meaning.

Supply all dimensions that make a row unique, such as `date,page,query,device,country`. Duplicate keys are rejected rather than double-counted. An empty export is rejected instead of being labeled zero traffic. `--group-by` is a subset of those dimensions, such as `page`; omit it for an all-row summary. Do not feed chart totals together with their component rows or combine overlapping report tabs.

Clicks and impressions must be nonnegative whole counts; blanks, `-`, `~`, or unknown values are rejected. Missing position is preserved as unknown. Localized decimal separators are not guessed. Valid comma thousands separators are accepted in CSV-quoted numbers. A value that a provider exported as zero despite showing unavailable in the UI cannot be recovered by this tool; inspect the original reporting context.

The context JSON must declare provider, property, report, search_type, aggregation, timezone, filters, coverage, start_date, end_date, and complete. Dates use ISO format. `complete` indicates finalized reporting dates, not necessarily all-row coverage; use `coverage` to describe a row-limited subset. Replace the nulls in the asset template using real export metadata.

## Outputs

The totals and groups contain summed counts, recomputed CTR (fraction 0–1), and impression-weighted position. `position` is null when any positive-impression rows lack position. `known_position_weighted_mean` is the mean of only the known subset and `position_coverage` is its impression share; do not relabel that subset as a complete average. No-impression CTR and position are null, not zero.

With baseline input, context scopes must match, periods must be finalized, equal-length, and non-overlapping. The helper does not establish seasonality equivalence or experimental validity. Dimensions present in only one export have null comparisons; their absence is not imputed as zero. Relative change from a zero baseline is null; CTR percentage-point change is reported separately.

The tool refuses to overwrite an existing output unless `--overwrite` is explicitly supplied. It produces no spreadsheet formulas. If converting raw string dimensions to CSV/XLSX later, escape values beginning with formula-triggering characters according to the destination's behavior.

## Example

```bash
python3 <skill-dir>/scripts/search_export.py pages.csv \
  --context pages-context.json --keys page --group-by page \
  --output pages-summary.json
```

Use the comparison example in SKILL.md for paired periods. An error is a request to repair evidence or inputs, not to loosen declarations until a desired result appears.
