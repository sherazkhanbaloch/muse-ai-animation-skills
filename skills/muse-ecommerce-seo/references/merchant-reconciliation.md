# Merchant data reconciliation

## Build one comparison row per item and market

Capture the authoritative item ID, product group, variant attributes, locale, currency, source timestamp, feed timestamp, landing URL, structured data snapshot, and checkout result. Compare price, availability, selected variant, images, shipping, and returns. Sample high-traffic items, all template families, discount states, and edge cases; escalate to full validation when a shared transformation is faulty.

Stable identifiers let a catalog be updated consistently. Do not fabricate GTINs or supply an identifier belonging to another item. Verify country/category requirements in the current product specification. Generated text and imagery have specific merchant rules that can change; confirm the actual required metadata/fields before exporting AI-created assets.

## Resolve the correct layer

A feed value, visible landing-page value, markup value, and checkout value can disagree for different reasons: stale inventory cache, currency formatting, variant preselection, tax treatment, regional eligibility, timezone, campaign activation, or a transformation bug. Reproduce the exact market and item state before choosing the fix. Update the source or pipeline that should own the field, then verify all dependent representations.

Merchant listing structured data is not interchangeable with product-snippet markup, and category lists are not single purchasable products. Use Muse Structured Data for the specific feature and entity model. Use the official merchant diagnostics to establish whether a submitted item is accepted, limited, pending, or disapproved; do not infer success from a syntactically valid file.

## Release record

Prepare a small representative validation batch, expected item changes, data owner, rollback version, and monitoring criteria. Record the exact country, currency, language, feed/source name, and timestamp. Confirm existing authorization before changing feed schedules or submitting bulk updates. Keep the before/after evidence even if automatic item updates mask a source mismatch.

After release, test live landing URLs and checkout, inspect source processing and diagnostics, and verify intended stock transitions. Record propagation delays as pending rather than inventing a completed fix. Search/indexing outcomes require separate observation and may lag operational data updates.
