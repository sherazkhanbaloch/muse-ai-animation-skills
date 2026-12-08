# Local catalog contract

Use schema_version 1.0 and the bundled example shape. This helper supports flat records and conservative lowercase ASCII single-segment slugs; adapt the implementation deliberately for a different routing/i18n system. It is a pilot-quality tool, not a CMS or complete renderer.

## Catalog

- site_origin: absolute HTTP(S) origin with no path beyond slash, credentials, query or fragment.
- url_prefix: an absolute path composed of lowercase ASCII letter/digit/hyphen segments, or slash for the root.
- max_age_days: nonnegative integer. This is the project's data freshness policy, not a search rule.
- required_fields: distinct names that must have meaningful values inside each facts object.
- provenance: name, source_ref, reuse_basis, owner and refresh_method. Missing provenance creates release blockers.
- template: version, reviewed (boolean), review_evidence (text or null). Review is a recorded declaration, not an automated assessment.
- records: a nonempty list of objects.

## Record

Use id, slug, title, summary, unique_value, facts, source_refs, updated_at, and review. Fields title/summary/unique_value need real nonempty text; facts is an object. Source references must be nonempty HTTP(S) URLs without credentials. updated_at is an ISO date and cannot be later than --as-of. Missing required facts, stale data, and duplicate combined summary/value text are release blockers; malformed values, IDs/slugs, URL collisions and invalid dates are structural errors.

Review has status draft, approved or rejected, plus reviewer, reviewed_at and evidence_ref. An approved record must name a reviewer, date and evidence reference. Review dates cannot be future-dated or older than updated_at. The helper cannot prove the review happened; retain actual evidence in the project. Rejected/draft records remain blocked for release.

## Commands and limits

validate returns JSON with errors, release_blockers, warnings, record counts and ready_for_editorial_release. It exits 2 for unreadable/malformed input, 1 for structural errors, and 0 for structurally valid input. With --ready, release blockers also produce exit 1. A passing --ready result verifies declarations only and does not authorize or perform publication.

preview requires structurally valid input, permits draft records, escapes all values, adds noindex, and renders at most --limit pages (default 5, maximum 50). It refuses a nonempty destination. Output is a new local directory containing an index and numbered HTML previews. Do not deploy these preview files as production pages. The CLI never requests URLs or downloads sources.
