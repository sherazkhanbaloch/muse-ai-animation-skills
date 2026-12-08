# Entity graph and validation decisions

## Fact binding

Maintain a property-source map before generating JSON-LD. For each property identify the source of truth, visible supporting content, update owner, and missing-data behavior. Prefer omission of a non-required unknown property to invention. If a required fact is missing, mark eligibility blocked and obtain the fact or change the proposed feature.

Stable IDs help the site describe the same entity consistently. Keep meaningful distinctions: a branch is not the parent organization, an article is not its author, and a product group is not every individual variant. Use a known canonical page URL where it actually identifies the page; do not rewrite every entity ID during a cosmetic URL edit without considering downstream references.

The bundled graph intentionally uses example.org and fictional names. It demonstrates relationships only, not a complete set of requirements for a specific search feature.

## Conflicts

Inspect every JSON-LD block and any Microdata/RDFa. A CMS plugin, commerce extension, and hand-coded component may publish conflicting price, identity, canonical, or review values. Document the authoritative source and remove or repair the contradiction. Multiple blocks or repeated IDs can be valid; duplication alone is not sufficient evidence of a defect.

## Validation matrix

| Layer | Can establish | Cannot establish alone |
|---|---|---|
| JSON parser/local helper | Parse integrity and selected shape risks | Full JSON-LD/Schema.org semantics |
| Schema.org validator | Vocabulary/graph interpretation | Google feature eligibility |
| Rich Results Test | Technical eligibility for supported features | Factual truth or guaranteed display |
| Visible content review | Claim consistency and provenance | Actual indexing or appearance |
| Production inspection/reporting | Real deployed output and observed outcomes | A causal ranking gain from markup alone |

Google's general guidelines require useful, truthful, accessible markup matching the content and relevant feature rules. Even correctly tested markup is not guaranteed to appear. [Guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

## Reviews and discontinued features

Never fabricate ratings, aggregate totals, experience, or review provenance. Check review eligibility for the subject and publisher relationship; local-business/organization self-serving review restrictions require special attention. [Review guidance](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)

Check the feature gallery at implementation time. Google's changelog states FAQ rich results stopped appearing on May 7, 2026 and their documentation was removed in June 2026. A valid `FAQPage` vocabulary type does not restore that retired feature. [Updates](https://developers.google.com/search/updates)

## Safe serialization

Use the framework's secure structured-data rendering pattern. Serialize objects rather than concatenating user strings. Escape characters that can terminate a script element in the HTML embedding context; valid standalone JSON is not sufficient protection for unsafe HTML embedding. Keep helper output as data, never executable code.

## Change acceptance

Require the intended graph in production, content agreement, no conflicting generators, current feature checks, representative template states, and a known owner for changing data. Record warnings and unknowns explicitly instead of declaring a blanket schema pass.
