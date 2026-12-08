# Hreflang implementation and launch

## Build the mapping before the markup

Create one row per locale URL with a stable equivalence-set ID, language, region, fully qualified URL, canonical target, publication state, and intended fallback. Inspect content equivalence directly for representative sets. A shared product identifier is useful but does not prove the pages satisfy the same task.

Use the current official supported-code guidance. A region does not replace a language, and common abbreviations may not be valid values. Treat generic-language versions and `x-default` as deliberate choices, not mandatory additions to every set.

## Choose a representation

HTML, HTTP headers, and sitemap annotations are available approaches. Pick the one the publishing system can maintain reliably. If more than one is present, compare them for conflicts; redundant implementations add maintenance work rather than a ranking advantage.

Generate annotations from the authoritative mapping, then inspect the delivered page/header/sitemap. Verify self-reference and reciprocal relationships as applicable. A valid-looking spreadsheet cannot prove the live output is correct.

## Audit a set

Check:

1. Does each alternate represent the same useful task in its assigned locale?
2. Is the URL absolute, valid, and the intended destination?
3. Is the locale value supported and appropriate to the actual language/market?
4. Are expected self and return links present?
5. Are annotations internally consistent across implementations?
6. Does the response or rendered page introduce a redirect, error, block, noindex, or conflicting canonical?
7. Does the language switch allow a person to reach the intended equivalent?
8. Are retired or untranslated URLs removed or remapped deliberately?

Separate malformed annotations from content, availability, and canonical problems. Diagnose scope before proposing a global template change.

## Canonical interaction

Do not apply an indiscriminate canonical to the default language across all translations. Consider genuinely duplicated same-language regional pages under current official guidance, while preserving useful regional destinations and coherent alternate relationships. Record the intended canonical and the observed selected canonical separately when inspection data exists.

## Release safely

Sample home/category/detail/editorial pages, long titles, missing translations, unavailable products, and redirects. Preserve a before-state of locale URLs, mappings, robots/index directives, and sitemaps. Define a rollback for the changed component rather than undoing unrelated releases.

After deployment, inspect actual output and mark implemented only for deployed changes. Mark verified only after acceptance evidence. Then monitor compatible country/locale cohorts over an appropriate period. A correct annotation is an implementation result; correct search landing behavior is a separate observed outcome.
