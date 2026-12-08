# Market and architecture decisions

## Establish a useful locale

Record the actual audience, offer, delivery/support ability, language, and country. Distinguish a language version serving speakers globally from a version with a real country-specific purpose. Research local queries and page expectations; preserve uncertainty when local data or expertise is unavailable.

A translated label does not make an otherwise unchanged page useful in a new market. Localize the facts needed for the task: terminology, product availability, support channels, prices, units, examples, forms, and contractual information as applicable. Have the relevant owner review regulated or contractual content rather than inventing local requirements.

## Choose an architecture

| Choice | Evaluate | Operational question |
| --- | --- | --- |
| Country domain | Local identity, domain rules, ownership, separate operations | Can the team maintain each property reliably? |
| Subdomain | Technical separation, hosting, ownership boundaries | Who maintains links, releases, and measurement across properties? |
| Subdirectory | Shared infrastructure and release process | Can the CMS express locale data and navigation consistently? |

Treat architecture as a tradeoff, not a universal ranking prescription. Avoid migrating a healthy site merely because another structure seems more fashionable. If change is justified, inventory old URLs and preserve user paths through an explicit migration plan.

## Design alternate states

Keep missing translations out of alternate sets until the appropriate equivalent exists. Choose whether a temporary page should remain unavailable, provide a useful general-language option, or show a clear localized explanation. Do not silently pretend a source-language page is translated.

Plan unavailable regional products independently from the language mapping. An out-of-stock state is different from a permanently absent market offer. Preserve useful customer information when warranted, and coordinate indexing decisions with ecommerce and technical SEO.

## Navigation and accessibility

Let people find and select an appropriate version. Avoid making a locale available only through cookies, session state, or forced geolocation. Keep equivalent-page switching where possible; use an honest fallback when an equivalent does not exist.

Check page language attributes for assistive technology, text direction for right-to-left content, and mixed-script numbers/product names. These checks support usability; they are not substitutes for the URL and alternate map.

## Local evidence

Record source, date, location, language, and device for SERP observations and metrics. Do not compare countries using unadjusted totals as though population, demand, competition, and commercial coverage were equal. Build separate assumptions and useful outcomes for each market.
