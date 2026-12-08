# Runtime and connection contract

Treat this document as a design specification for an implementation that must be supplied and verified. The internal records and operations below are proposed integration contracts, not native provider schemas or proof that a runtime exists. Official provider facts were checked on **2026-12-09**.

## Distinguish the layers

| Layer | Establish with evidence | Do not infer |
| --- | --- | --- |
| Owner client | A working authenticated mobile, desktop, or browser path | Installing a client gives Dot access to that client's data. |
| Dot connector | Callable operations for the correct account and resources | Listing an app proves it is connected or supports sends. |
| Continuous runtime | An active worker, durable queue, valid event delivery, and health evidence | A saved skill or open browser remains active after the task ends. |
| Knowledge service | Approved content, source provenance, revisions, and retrieval | Crawling a URL proves complete current product knowledge. |
| Approval service | Authenticated owner decision and server-side enforcement | A push notification, customer reply, or URL click is approval. |

Discover connections for the executing Dot. Ask for access only after checking what is available to that identity and whether an existing request already covers it. Use the provider's account and tenant selectors; do not silently choose the manager's personal account or a similarly named mailbox/property.

## Describe an adapter explicitly

Define internal operations for identity/capability inspection, conversation retrieval, event subscription, draft persistence, and authorized dispatch. Add visitor observation and human handoff only for channels that support them. Map each operation to an actual documented connector tool or provider method and record its evidence. The operation names are internal design labels, not endpoints to call by guesswork.

Include account scope, resource boundaries, permission scopes, supported media, supported history, rate-limit behavior, event semantics, draft location, and confirmation semantics. Keep unresolved mappings marked unverified. Prefer narrowly scoped delegated access where suitable; obtain tenant-admin consent through the supported flow when necessary.

For Tawk, use the current alpha API documentation to verify each method rather than assuming the API exposes live send or traffic. The public overview describes access on request and several management/data operations. The visitor widget API and lifecycle/transcript webhooks alone do not establish a full agent transport. [Tawk REST overview](https://help.tawk.to/article/rest-api), [JavaScript API](https://developer.tawk.to/jsapi/), and [webhooks](https://developer.tawk.to/webhooks/).

## Keep shared records

| Record | Required content |
| --- | --- |
| Connection | Executing identity, provider, tenant/account/resource IDs, capabilities and evidence, secret reference, health, last verification |
| Event | Provider event ID where available, account scope, conversation ID, event kind, source message/revision, received/occurred times, protected payload reference |
| Conversation | Current message revision, assigned responder, human-owned/paused flag, lease version, customer verification status |
| Knowledge | Source URLs or system references, extraction time, relevant policy/product revisions, freshness state, coverage gaps |
| Draft | Draft ID/revision, provider draft ID if applicable, source-message revision, exact recipients/body/attachments, evidence revision, status |
| Approval | Verified owner, permitted account/action, exact draft binding, grant time, expiry, revocation/use state, audit reference |
| Dispatch | Unique operation ID, draft/approval binding, lease/version, attempt history, provider result, acceptance/delivery evidence, uncertainty state |

Use access controls and retention appropriate to each record. Separate customer-private data from public product knowledge. Keep tokens, signing keys, refresh credentials, and raw authorization headers out of logs, client storage, URLs, source control, and copied support transcripts.

## Make review consistent across devices

Use one authenticated review service, whether exposed through a verified ChatGPT interaction or an implemented responsive console. Show the current version and exact recipient/content on every screen. Make drafts readable without horizontal scrolling, keep attachments inspectable, and offer a normal authenticated browser fallback when an app deep link fails.

Treat client notifications as navigation only. Reopen current server state after authentication; do not trust content embedded in a notification as the latest draft. Use explicit authenticated state-changing actions with session, CSRF/origin, replay, and authorization controls suitable for the chosen application. A GET request must be read-only.

When a draft changes on any device or inside the provider's own editor, advance its version and invalidate approvals for the prior content. Re-fetch the provider draft before dispatch. If change detection is uncertain, stop automatic dispatch until the exact current content can be reviewed and bound.

Microsoft Graph `createReply` creates a reply draft and leaves sending to a separate operation. It supports later draft updates. Keep draft creation distinct from send authority. [Graph createReply](https://learn.microsoft.com/en-us/graph/api/message-createreply).

Microsoft documents cross-device draft sync for Office 365 and Outlook.com across Outlook mobile, PC, Mac, and web, with different behavior for some other account types. Verify the real account's behavior and folder rather than promising universal sync. [Outlook draft syncing](https://support.microsoft.com/en-us/outlook/does-your-app-support-draft-syncing).

## Gate dispatch atomically

At the dispatch boundary, validate account, owner/action authority, draft revision, latest conversation, approved recipients and attachments, relevant knowledge freshness, provider eligibility, lease ownership, expiry, revocation, and previous attempts. Acquire the dispatch claim and consume or reserve the approval with a transaction or equivalent atomic mechanism.

Treat two devices approving the same revision as one decision and one dispatch claim. Reject client attempts to change a recipient, substitute content, reuse an approval, or assert a sent status. Follow the owner-approval skill for the complete approval binding.

If a provider request returns ambiguously, preserve an uncertain state and reconcile before retrying. If provider history cannot resolve whether it sent, surface the uncertainty for review. Do not convert an unknown result into failed just to retry, and do not claim guaranteed exactly-once delivery without actual provider semantics.

A human takeover changes the conversation's shared responder state and invalidates Dot's send lease. The final gate must observe that state even if a worker prepared the reply earlier. Pause native AI responders for the same conversation where supported; otherwise require a deployment arrangement that prevents competing responders.

## Operate event processing

Authenticate each provider's events with its documented mechanism; do not assume every provider uses the same HMAC or notification token. Validate account/resource scope, event size, freshness where provided, and supported event type. Store accepted work durably, acknowledge within provider requirements, and deduplicate retries.

Maintain a per-conversation processing lease, retry/backoff policy, rate-limit handling, failed-event queue, and checkpoint/cursor where supported. Recover missed events from provider history or a documented synchronization method. Recheck current messages and approvals after any outage instead of sending an old backlog blindly.

For Microsoft Graph notifications, track subscription expiry and renewal, reauthorization, removed subscriptions, and missed notifications. Microsoft documents recovery by recreating subscriptions or resynchronizing affected resources as appropriate. [Outlook notification overview](https://learn.microsoft.com/en-us/graph/outlook-change-notifications-overview) and [notification lifecycle](https://learn.microsoft.com/graph/change-notifications-lifecycle-events).

Publish worker health, last event time, queue lag, renewal health, paused status, and recent failures to authorized owner controls. Closing a client is compatible with continued monitoring only if this deployed server runtime remains healthy and ingesting. Record a controlled observation of this behavior before claiming it works.

## Stop and resume safely

Provide per-channel and global send-pause switches checked by every dispatcher. Preserve drafts and pending issues while paused. Immediately halt affected dispatch after access revocation, property/mailbox mismatch, expired authorization, or human takeover.

On recovery, reconcile provider state, renew valid connections, refresh stale knowledge, discard stale approvals, and reacquire conversation ownership. Do not resume sending merely because a device comes back online or a notification is delivered late.

Retain operator-visible evidence of what was configured, what passed acceptance, and what is actually running. Keep configuration examples disabled and capabilities unverified until that evidence exists.
