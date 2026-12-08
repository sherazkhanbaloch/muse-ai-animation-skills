# Link assessment and risk decisions

## Audit sequence

1. Establish the reason for the audit: routine opportunity research, a reported manual action, a previous paid-link campaign, an acquisition, or unexplained traffic changes.
2. Preserve raw exports and provider/date/coverage information. Normalize hostnames for counting but retain original URLs and anchors for investigation.
3. Sample by target page, referring domain, anchor pattern, first-seen period, link type, and provider risk label. Inspect outliers rather than trusting an aggregate label.
4. Record live evidence: source content, exact target, editorial context, `rel` attributes, accessibility, redirect chain, and whether the placement is controlled by the business.
5. Classify each case as legitimate, opportunity, needs investigation, known policy violation, or unavailable. Keep confidence and evidence IDs.

## Interpret carefully

A low authority score, unusual country domain, foreign language, sitewide link, or large number of links is not sufficient proof of harm. A lost link in a vendor index may reflect incomplete crawling. Check whether apparent exact-match anchors are naturally product names. Distinguish a hacked source from a legitimate page and avoid treating its current content as the historical record without evidence.

For paid placements, Google prefers `sponsored`; `nofollow` remains an accepted qualification. Use `ugc` where appropriate for user-generated links. These attributes do not substitute for honest disclosure or a useful placement. Do not invent authority scores, private traffic data, or whether a search engine ignores a link.

## Escalate disavowal sparingly

Do not create or upload a disavow file because a tool flags toxicity, a competitor has more links, or traffic fell. Establish a substantial artificial-link issue and a relevant manual action or a well-supported risk of one. Review the current official criteria and involve the site owner. Investigate previous agency activity and preserve any existing disavow file.

Where removal or qualification is appropriate, prepare specific requests. Sending those requests requires existing explicit authorization. If disavowal is justified, prepare an evidence-backed diff, property scope, existing-list preservation, and rollback plan; obtain any missing approval before submission. A replacement upload supersedes the previous list. Coordinate with Muse SEO Recovery.

## Acceptance tests

For reclamation, verify the final intended destination and live source link. For qualification, inspect rendered markup rather than relying on a publisher's promise. For a risk case, show the precise evidence and why a proposed action addresses it. Document what remains unknown; no tool can certify that every external link is safe or harmful.
