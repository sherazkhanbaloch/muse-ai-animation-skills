# Traffic-drop triage

## Investigation order

1. Validate the reported metric and compare independent signals. A tracking discontinuity requires a different fix from lost search impressions.
2. Check availability and critical purchase/contact paths. Stabilize an actual outage or active compromise through the authorized incident process.
3. Scope the change by time, URL/template, market, device, query class, and search surface. Keep unaffected controls.
4. Review recent changes and inspect representative live/indexed evidence. Check whether a shared implementation explains the pattern.
5. Inspect platform notices and official system-status/update information.
6. Test demand, presentation, competitive, and content hypotheses using comparable periods and primary evidence.

This order prioritizes diagnosable operational failures; it is not a claim that every traffic loss has one root cause.

## Build a falsifiable hypothesis ledger

For each hypothesis, state the observed pattern, evidence supporting it, evidence against it, a discriminating test, test coverage, expected observation if true, owner, and current status. Prefer tests that could disprove your explanation. Do not make a diagnosis stronger merely by repeating the same observation from several dashboards.

A live page with an accidental exclusion directive is concrete evidence. The timing of an update is contextual evidence. A vendor's authority score is a provider metric. A sitewide content-quality explanation needs broader review than one disliked paragraph. Keep these evidential levels separate.

## Segment carefully

Use comparable finalized periods and retain source limitations. Split web, images, videos, news, Discover, and available generative AI reports only when the underlying report supports that distinction. Record branded-query classification and query omissions. Segment page cohorts by launch date, template, locale, and inventory where relevant.

Use demand evidence to distinguish fewer searches from weaker visibility. Use click/impression/query mix to evaluate presentation changes. Inspect representative current search results in the relevant locale without treating one personalized observation as a full ranking history.

## Severity and escalation

Treat site unavailability, active compromise, widespread transactional failure, or an accidental sitewide exclusion as urgent. Establish an owner and a rollback/containment path. For an incomplete data period or mild unexplained volatility, preserve evidence and schedule the appropriate analysis only if requested/authorized; do not invent a recurring monitoring task.

Avoid broad content deletion, URL changes, disavow submissions, or mass redirects during triage unless the evidence and existing authorization justify those specific actions. A reversible patch with clear verification often resolves the incident faster than a general SEO overhaul.
