# Workflows across Muse and Dot

Use the [agent entry points](../agents/README.md) to select a coordinator. The workflows below connect existing skills through explicit artifacts and evidence. They do not provision tools, launch background workers, or grant new action authority.

## Handoff contract

Every handoff should contain the project/task ID, source artifact versions, business objective, relevant facts with evidence, completed work, open questions, allowed actions, resource limits, private output destination, acceptance checks, and next owner or role.

Keep credentials and customer data outside this public repository. Resolve installed skills by frontmatter name. Share the smallest relevant context instead of exposing unrelated customer records or an entire private project.

| Boundary | Preserve |
| --- | --- |
| Creative to marketing | Actual media files, rights/usage, language, captions, factual descriptions, intended audience |
| Research to implementation | Evidence, affected URLs/templates, exact proposed changes, acceptance test, rollback |
| Content to promotion | Published or approved asset, supported claims, target URL, audience benefit, campaign scope |
| Knowledge to support | Approved domains, source dates, knowledge revision, contradictions, coverage limits |
| Draft to delivery | Exact recipient/account/payload, current authority, source context, ownership, idempotency record |

## Animation to media SEO

**Coordinator:** [Muse Animation Agent](../agents/muse-animation-agent.md), followed by [Muse SEO Agent](../agents/muse-seo-agent.md).

1. Produce the film through the seven animation skills. Preserve the production manifest, selected takes, audio, captions, and actual export metadata.
2. Complete media inspection and identify any preview or unfinished component before the marketing handoff.
3. Hand verified files, title/synopsis, audience, languages, rights, credits, transcript/captions, and intended publishing surfaces to [muse-media-seo](../skills/muse-media-seo/SKILL.md).
4. Use [muse-onpage-seo](../skills/muse-onpage-seo/SKILL.md) for a watch-page brief and [muse-structured-data](../skills/muse-structured-data/SKILL.md) for supported markup that matches visible content.
5. Prepare platform-specific descriptions, thumbnail briefs, captions, and discovery metadata from the actual film. Recheck current platform requirements through the specialists' source registers.
6. Publish or deploy only within the established account and action scope. Verify the real page, embedded media, captions, and deployed metadata before reporting completion.
7. Use [muse-seo-analytics](../skills/muse-seo-analytics/SKILL.md) for a measurement plan and actual reporting once data exists.

**Acceptance:** a verified media deliverable and a distinct release/discovery package. A drafted title or watch-page plan is not a published video; publishing does not prove indexing, impressions, or ranking.

**Example request:**

> Create the animated explainer described in my brief, then prepare its website and video-platform discovery package. Use the supplied audience, facts, and rights. Keep the film state and SEO evidence connected, and report which assets are rendered, which changes are prepared, and which are actually published within my authorized scope.

## Content strategy to link building

**Coordinator:** [Muse SEO Agent](../agents/muse-seo-agent.md), with [Muse Link Builder Agent](../agents/muse-link-builder-agent.md) for execution.

1. Use [muse-keyword-research](../skills/muse-keyword-research/SKILL.md) and [muse-content-strategy](../skills/muse-content-strategy/SKILL.md) to establish audience intent and a useful original asset.
2. Create or improve the asset with supported facts, sources, methodology, authorship, and a reader-focused destination. Confirm its real publication state.
3. Use [muse-offpage-seo](../skills/muse-offpage-seo/SKILL.md) to define a credible promotion proposition and qualify prospects.
4. Hand the opportunity file, target URLs, verified business facts, asset evidence, prior placements, suppressions, and action scope to Link Builder.
5. Import, deduplicate, inspect site rules, prepare exact actions, and execute eligible submissions or explicitly authorized correspondence through available tools.
6. Preserve action checkpoints and real receipts. Reconcile uncertain results before repeating an external action.
7. Verify public placements with dated source-page evidence; keep pending moderation and sent pitches separate from acquired links.
8. Measure actual referrals/conversions where analytics access exists. Do not infer that an observed ranking change was caused by acquired links.

**Acceptance:** an evidenced asset and promotion campaign with truthful per-opportunity states, inspectable placement evidence, costs actually incurred, and a resumable queue.

**Example request:**

> Use our approved research article and this opportunity spreadsheet to prepare a relevant promotion campaign. Execute the free resource submissions already authorized for these accounts, keep editorial messages as drafts until send authority exists, and report verified public links separately from requests awaiting review.

## Website knowledge to customer support

**Coordinator:** [Dot Support Agent](../agents/dot-support-agent.md).

1. Establish approved domains, business policies, products, languages, support hours, owner identity, and escalation routes through [dot-support-director](../skills/dot-support-director/SKILL.md).
2. Use [dot-website-knowledge](../skills/dot-website-knowledge/SKILL.md) to inventory accessible sources and produce a versioned knowledge set with freshness, coverage, and contradictions recorded.
3. Distinguish public product/policy facts from private customer account or order facts. Establish the appropriate authorized system for each.
4. Verify channel accounts and read/draft/send/event capabilities independently. Keep unsupported paths inactive while preparing useful drafts and configuration.
5. Process actual customer cases with current context, grounded replies, provider/account IDs, and shared ownership.
6. Apply WhatsApp's exact owner-approval workflow, Tawk.to's explicitly configured live-support scope, and Outlook's unsent-draft scope independently.
7. Save/read back Outlook drafts when supported, record actual WhatsApp/Tawk results when sending is authorized, and pause for human takeover.
8. Verify mobile, desktop, and web review paths through [dot-multidevice-operations](../skills/dot-multidevice-operations/SKILL.md). Claim continuous monitoring only after the worker and transport are actually running and checked.

**Acceptance:** sourced knowledge, grounded drafts, truthful channel results, shared approval/ownership state, and a readiness matrix identifying supported, unavailable, and untested device paths.

**Example request:**

> Build Dot's knowledge from our approved website and policies, then prepare replies for the supplied support cases. Verify available channel connections. Keep Outlook drafts unsent, present exact WhatsApp replies for owner approval, and use only our established Tawk.to live-support scope. Report missing knowledge and integration dependencies.

## SEO changes to refreshed support knowledge

When an SEO implementation changes public product descriptions, navigation, URLs, or policies, hand the actual changed URLs and deployment date to Dot Website Knowledge. Compare the public facts against the approved business source of truth; SEO copy is not permission to invent a new commercial policy.

Refresh the affected knowledge entries, preserve the prior revision, and identify stale drafts that depend on changed facts. Revalidate those drafts and any associated approval before delivery. Keep customer records outside SEO reports and public issue trackers.

## Completion and ongoing work

Finish each stage with observed results, artifacts, limitations, and a specific next action. Use existing authorization for that next action when it applies. Prepare reviewable changes before asking for a missing decision.

A due date or suggested cadence is not an active schedule. Configure recurring work only when requested and supported by a real scheduler/worker, then record scope, private state location, run health, and pause/resume controls. On a later session, resume those records rather than recreating completed assets or repeating uncertain actions.
