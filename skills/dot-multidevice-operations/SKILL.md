---
name: dot-multidevice-operations
description: Design and verify shared customer-support operations for a ChatGPT Dot across mobile apps, desktop apps, and web browsers. Use when connecting WhatsApp, Tawk.to, or Outlook; arranging owner approvals; preserving drafts and conversations between devices; or preparing continuous monitoring, secure runtime state, notifications, recovery, and human takeover.
---

# Dot Multidevice Operations

## Establish what is available

Read [runtime and connection contract](references/runtime-and-connection-contract.md) to separate client access, connector access, and background execution. Use [device acceptance](references/device-acceptance.md) to verify the owner's required mobile, desktop, and browser paths. Treat this skill as an implementation and operating contract; it does not install a connector, create a web application, or start a worker by itself.

Resolve `dot-support-director`, `dot-owner-approval`, `dot-whatsapp-assistant`, `dot-tawkto-live-support`, `dot-outlook-assistant`, and `dot-website-knowledge` by exact frontmatter name. If a channel skill uses a different published name, find its actual catalog entry rather than inventing a sibling path. Preserve the channel's rules and existing explicit owner authorization.

1. Discover the named service integrations and actual callable tools using the relevant plugin-management or connector guidance. Do not infer installation, account access, or sending support from a catalog listing, a mobile app, or a signed-in manager account.
2. Identify the executing Dot's own account or service identity and its allowed tenant, mailbox, phone number, and property. Treat a manager's connection as separate until explicitly shared and available to this Dot.
3. Enumerate read, draft, send, history, event, traffic, and handoff capabilities independently. Record evidence, scope, and verification time for each.
4. Complete owner sign-in, OAuth, and any tenant-admin approval through the provider's supported secure flow. Do not ask for passwords, tokens, or one-time login codes to be pasted into configuration files. Follow the authentication tool's required user handoff when applicable.
5. When connection work is authorized, verify the intended account and use read-only operations first. Verify draft saving where authorized. Test sending only when the owner explicitly requested an identified staging or test destination; skill creation alone permits no customer sends.
6. Record unfinished integrations honestly and continue the useful local design, knowledge, and draft work. Do not describe a planned connection as connected.

Use [runtime profile](assets/runtime-profile.example.json) as a disabled example. Populate evidence from observations; do not change untested states to passed based on documentation alone.

## Put state in a shared service

Keep events, conversation ownership, knowledge revisions, drafts, approvals, and dispatch results in authenticated durable server-side stores. Keep provider credentials and webhook secrets in an approved server-side secret store. Do not depend on a phone's local storage, browser tab, screenshots, or client-supplied flags for sending authority.

Use a verified ChatGPT app/browser interaction or an authenticated responsive console for the owner's read, review, edit, approve, reject, pause, and resume controls. Require the same server records across all devices. If a native app lacks a control, provide a tested browser or shared-console path; do not claim identical native menus. Clearly identify any interface still needing implementation.

Bind each draft to the service account, conversation, intended recipients, source-message revision, exact body, attachments, and relevant knowledge/policy revision. Save edits as new versions. Invalidate outdated pending approvals across every device when content, recipients, attachments, relevant evidence, or conversation state changes.

For Outlook, prefer a provider-side saved draft in the correct mailbox and retain its provider ID. Re-fetch actual draft content before an authorized send, including edits made in Outlook outside the shared console. Verify native draft synchronization for that account type and provide the shared review surface when native sync is unavailable. Never label a local text suggestion as an Outlook-saved draft.

## Enforce approval on the server

Delegate detailed approval rules to `dot-owner-approval`. Treat the authorized mobile owner as a verified identity who can review from a trusted mobile, desktop, or browser session; never treat physical possession of a device or an incoming customer message as owner authorization.

Present the exact action, account, recipient, content, attachments, and expiry before approval. Require an authenticated explicit action. A notification, link preview, page visit, GET request, email scanner, or deep-link opening must never approve or send.

Revalidate owner identity, authority, expiry, nonce/use state, latest draft, current conversation, human ownership, and provider eligibility at dispatch. Reject stale, revoked, expired, replayed, or modified requests on the server. Deduplicate simultaneous device approvals and double-clicks into a single dispatch attempt. Do not permit clients to declare their own approval state.

Require WhatsApp owner approval according to its channel policy. Preserve Outlook's read-and-draft default unless sending is explicitly added. Apply Tawk's valid standing live-support scope without repeated approval prompts for ordinary covered replies; stop at exceptions or a human takeover.

## Operate and recover honestly

Verify provider webhook authentication or notification validation using that provider's current specification. Deduplicate inbound events, enqueue accepted work durably, and process per conversation under one lease or equivalent ownership mechanism. Keep a human-owned/paused state shared across clients and workers.

Renew expiring subscriptions, track cursors or checkpoints, recover missed changes, honor rate limits, retry transient errors with backoff, and quarantine persistent failures for review. Do not replay approvals after reconnect or let old queued replies bypass a newer customer message. Prevent Dot, a native provider AI, and a human from independently answering the same conversation.

Keep a durable dispatch ledger and distinguish queued, sending, provider-accepted, delivered where observable, failed, and uncertain results. Reconcile uncertain outcomes before retrying. State that provider APIs and networks can create uncertainty; do not promise universal exactly-once delivery.

Provide channel and global pause controls that block new sends immediately at the dispatch gate. On credential revocation, account mismatch, lost owner authorization, or human takeover, stop the affected sends and preserve the work for review. Resume only within still-valid authority and after current state is reconciled.

Call monitoring continuous only when a real running worker and its event transport are verified. Closing every client must leave that worker's heartbeat and ingestion intact for this claim to hold. An open or supervised browser session alone does not meet the unattended multi-device requirement, including for Tawk.

## Verify every required device path

Apply the acceptance matrix to iOS, Android, Windows, macOS, mobile browsers, and desktop browsers relevant to the owner's deployment. Check readable content, workable attachments, authentication, safe link fallback, shared draft versions, approval results, pause/resume, notifications, and takeover.

Include a phone edit followed by an old desktop approval, simultaneous approval attempts, an offline owner, a worker reconnect, and a human reply from a different device. Use synthetic/local records where possible and scoped test destinations only when explicitly authorized. Record test evidence and failures; do not report unperformed live tests as passed.

## Report readiness

Report separately: installed skills, available connections, callable capabilities, deployed controls, running worker, knowledge revision, device tests, and remaining account setup. State whether the owner can operate each requested action from mobile, desktop, and browsers through a verified path. Mark unsupported or untested paths plainly and identify the exact next step that would make them operational.
