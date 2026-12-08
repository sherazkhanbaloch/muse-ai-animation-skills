# Clustering and URL mapping

## Work in two passes

First group the semantic task: what does the searcher need to accomplish, for whom, in what market, and in what format? Then verify important groups against current result pages. Similar wording can imply different tasks, and different wording can imply one task.

Use a shared result URL as supporting evidence, not a required condition. Preserve the sampled result count and normalization rule. Do not strip meaningful query parameters or collapse separate local pages when comparing result URLs. Decide thresholds for the dataset, label them heuristics, and manually review the boundary cases.

## Mapping rules

- Prefer one durable primary page for a coherent task; include secondary phrases naturally where useful.
- Give supporting pages distinct tasks, such as a purchasing guide versus a specification reference.
- Keep product/category, local/national, novice/expert, and transactional/informational needs separate when the evidence warrants it.
- Match the URL plan to navigation and editorial ownership; avoid creating an orphaned collection of keyword pages.
- Retain a suitable existing URL when improving content; a new slug alone is not a reason to migrate.

## Cannibalization investigation

Create a query-by-page table with the same market, device, search type, and periods. Inspect actual pages and declared/selected canonicals when available. Look for competing intent, alternating landing URLs, weak differentiation, fragmented supporting links, and negative business outcomes. Multiple URLs appearing for a query is an investigation trigger, not a diagnosis.

Choose a response:

| Observation | Candidate response | Evidence needed before execution |
| --- | --- | --- |
| Different useful tasks | Keep and clarify navigation/context | Page-level purpose and audience distinction |
| Same task, complementary material | Consolidate into the best destination | Content inventory, link/traffic value, redirect plan |
| Same task, one outdated page | Update or retire with an appropriate destination | User need, historical value, relevant replacement |
| Distinct products or local offers | Preserve useful differentiation | Real offering and market differences |
| Technical duplicates | Route to technical SEO | Canonical/indexing/crawl evidence |

For consolidation, provide the retained URL, material to preserve, old URLs, internal links to update, proposed redirects, acceptance checks, and rollback. Do not delete or redirect merely because a keyword tool flags overlap.

## Acceptance checks

Verify every priority cluster has a documented intent, market, page type, target URL or explicit gap, source, and next action. Verify no recommended URL is assigned contradictory primary purposes without a deliberate explanation. Record uncertainty rather than forcing an arbitrary assignment.
