# Catalog architecture and lifecycle decisions

## Page roles

Assign one primary role to each template. Categories help shoppers choose among a meaningful range; products explain and sell a specific item; variants represent actual selectable attributes; buying guides answer research questions. Overlapping terms may need both informational and transactional pages, with a clear internal relationship. Avoid generating near-duplicate combinations solely to target every query.

For facets, document demand evidence, inventory depth/stability, unique selection utility, navigation links, canonical intent, and lifecycle. A deliberately indexable facet should behave like a stable landing page. Unbounded sorting, tracking, session, or empty combinations need a coordinated crawl and indexing policy. Do not treat `robots.txt`, canonical, and `noindex` as interchangeable controls. Ask Muse Technical SEO for implementation decisions and diagnostics.

## Product variants

List group ID, individual item IDs, distinguishing attributes, URLs, selected state, and canonical strategy. For a single-page model, make variant-specific URLs reliably preselect the corresponding option while following the current group canonical guidance. For genuinely separate pages, assess independent usefulness and implement their relationships using the applicable documented pattern. A URL containing parameters is not automatically undesirable.

Test direct entry, refresh, internal navigation, links in feeds, and add-to-cart state for each selected variant. Compare initial and rendered content. Validate identifiers and imagery for combinations with different prices or stock. Do not canonicalize distinct product families together merely because their names are similar.

## Inventory and retirement

Use a decision record for each lifecycle class:

| State | Questions before choosing an action |
| --- | --- |
| Temporarily unavailable | Is return expected? Does the page still help buyers? Can alerts or real alternatives be offered? |
| Preorder/backorder | Can orders be accepted and the expected fulfillment date represented accurately? |
| Permanently retired with equivalent successor | Is the replacement substantively equivalent for the old intent and user expectations? |
| Permanently retired with support value | Do manuals, compatibility data, repairs, or historic specifications justify retaining the page? |
| No replacement or remaining utility | Should the resource be removed with the appropriate HTTP status and navigation cleanup? |

Choose the response based on user utility, not a blanket rule that every 404 is harmful. Preserve original URLs and rollback records for bulk changes. For seasonal collections, keep an evergreen destination when it still serves the recurring need; update facts instead of resetting dates cosmetically.

## Conversion and confidence

Use stock and margin only when provided by a trusted system. State whether revenue is gross, net of returns, attributed, modeled, or a forecast. A product page improvement may influence conversion and organic discovery differently. Document those mechanisms separately and validate the purchase journey after each relevant change.
