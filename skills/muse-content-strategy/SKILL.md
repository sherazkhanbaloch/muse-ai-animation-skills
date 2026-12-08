---
name: muse-content-strategy
description: Plan and produce useful SEO content systems for Muse, including topical architecture, editorial roadmaps, briefs, expertise and trust evidence, content audits, refreshes, consolidation, and News or Discover readiness. Use for content strategy, SEO writing briefs, editorial quality, content pruning decisions, or maintaining a search-driven content portfolio.
---

# Muse Content Strategy

Build an editorial system around useful audience tasks and verifiable original value.

## Frame the editorial job

1. Establish audience, business objective, offer, markets, brand voice, content ownership, and conversion path.
2. Read available keyword maps, first-party audience research, site inventory, and performance exports.
3. Record the coverage and limits of those inputs; do not invent audience research or performance data.
4. Identify subject-matter expertise, original data, product access, testing ability, and review capacity.
5. Choose a deliverable: portfolio audit, architecture, roadmap, brief, article draft, refresh, or consolidation plan.

Read [editorial-system.md](references/editorial-system.md) for prioritization and content production.
Read [quality-and-lifecycle.md](references/quality-and-lifecycle.md) for evidence, maintenance, and publishing gates.
Check [sources.md](references/sources.md) before relying on mutable search-feature guidance.

## Design the portfolio

- Group content by audience tasks and meaningful entities; use topic hubs only when they improve navigation.
- Define each page's purpose, primary audience, intent, format, desired action, and relationship to other pages.
- Map discovery, evaluation, purchase, onboarding, and support needs where they fit the business.
- Distinguish genuine content gaps from variants already satisfied by a strong page.
- Plan internal links as useful next steps, not a quota or an attempt to manufacture a topic score.
- Include utilities, examples, research, documentation, comparisons, or media when they serve the task better than an article.
- Test whether the content would remain useful if search traffic disappeared.

## Audit before expanding

1. Inventory URLs, purpose, owner, status, publication/update dates, and current evidence.
2. Join available performance using matching properties, periods, markets, devices, and URL rules.
3. Review representative pages directly for accuracy, usefulness, originality, usability, and overlap.
4. Choose `keep`, `refresh`, `expand`, `differentiate`, `consolidate_candidate`, `retire_candidate`, or `new`.
5. Explain the user benefit, evidence, dependencies, and risk for each proposed action.
6. Do not remove content solely for low traffic, age, word count, or a tool-generated quality score.
7. Preserve content that supports customers, accessibility, legal obligations, links, or conversion paths even when direct search demand is small.

Use [content-inventory.csv](assets/content-inventory.csv) to record these decisions.
Pass redirects, canonical changes, and removals to the technical or migration workflow before execution.

## Produce an executable brief

- Define the audience task and the decision the page should enable.
- Specify the original contribution, evidence required, and what must be independently checked.
- Supply a proposed structure with the purpose of each section; let useful coverage determine length.
- Identify required examples, comparisons, images, data, sources, product facts, and expert review.
- Name the author/reviewer only when real and confirmed; never create fictional expertise or firsthand testing.
- Propose title, description, internal-link destinations, and a suitable call to action without keyword stuffing.
- List scope exclusions, unresolved questions, update triggers, and acceptance checks.

Start from [content-brief.md](assets/content-brief.md).
Use [editorial-roadmap.csv](assets/editorial-roadmap.csv) for sequencing and dependencies.

## Draft and review

Write an answer that satisfies the task early, then supply context and evidence in a useful order.
Attribute factual claims and keep claims proportional to the available evidence.
Use AI assistance for research support, structure, editing, or transformation while verifying resulting facts and citations.
Do not pretend that generated text is original reporting, a product test, an interview, or professional review.
Treat E-E-A-T as a quality lens; do not manufacture a numeric Google E-E-A-T score or promise it is a direct ranking factor.
For high-impact medical, legal, financial, or safety content, identify the required qualified review and avoid unsupported advice.
Keep the actual page, metadata, image text, and structured data factually consistent.

## Apply publication-specific branches

For news, retain accurate bylines, dates, ownership/contact information, corrections, and sponsorship disclosure.
For Discover, check current eligibility and image guidance; distinguish eligibility from likely or observed distribution.
For reviews and comparisons, document selection criteria, access, limitations, commercial relationships, and actual testing method.
For user-generated content, define moderation, spam handling, and how useful contributions become discoverable.
For large generated page families, route dataset and template quality to `muse-programmatic-seo`.

## Maintain and measure

Assign review dates or factual change triggers according to risk and volatility, not a universal refresh schedule.
Update dates when the material change warrants it; preserve publication history and meaningful corrections.
Record actual publication/change timestamps and the before/after artifact.
Evaluate qualified outcomes and task completion alongside search metrics; compare like-for-like periods and acknowledge confounding changes.
Use `muse-seo-analytics` for measurement and experiments, `muse-aeo-geo` for AI-answer visibility, and `muse-onpage-seo` for implementation details.

## Deliver and close

Return the content decision, evidence, prioritized roadmap, ready-to-use briefs or drafts, and unresolved dependencies.
Record accepted actions, affected URLs/templates, acceptance tests, rollback, and verification evidence.
Resolve `muse-seo-director` by name for the shared project contract when present; work independently otherwise.
Honor existing authorization; prepare concrete changes before requesting any missing permission to publish or remove content.
Never mark content published, reviewed by an expert, or effective until the corresponding action and evidence exist.
