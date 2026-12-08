# Approval and dispatch contract

## Responsibilities

The skill defines review behavior. A production connector or application must enforce authentication, authorization, current state and dispatch on the server. A JSON file supplied by a customer or an assistant is not a trusted approval record. Do not expose a direct send route that bypasses the configured owner gate.

Use the existing owner-authenticated ChatGPT conversation when its permissions support the action. For an external console, use the deployment's secure authentication and account-role mapping. Notifications should reveal minimal customer content; require an authenticated review before action. Opening a URL must be read-only. Protect approval mutations against replay and cross-site submission using the application's supported controls.

## Immutable action envelope

The bundled fingerprint helper uses a deliberately narrow versioned JSON envelope:

| Field | Meaning |
| --- | --- |
| schema_version | `1`; change the version when the shape changes |
| channel | whatsapp, tawkto or outlook |
| account_ref | Actual authorized sending account reference |
| conversation_ref | Actual provider conversation or application-mapped thread |
| recipient_refs | Complete ordered set of actual recipient identifiers |
| reply_to_ref | Actual source message reference, or null |
| draft_ref / draft_version | Immutable draft identity and positive integer revision |
| context_anchor_ref | Conversation state or source message used to compose the reply |
| rendered_payload | Fully materialized content and side-effect-bearing provider fields |
| attachment_manifest | Immutable attachment references, byte hashes and display metadata |

Represent exact decimal values as strings with explicit units/currencies. Do not include access tokens, cookies or private signing keys. Preserve text exactly, including newlines and Unicode. The helper sorts JSON object keys but does not normalize strings or reorder arrays. Its serialization is an application-specific scheme, not a claim to implement a universal canonical JSON standard.

The dispatch adapter must prove that account, actual recipients and reply target in the outgoing provider request match the envelope. Bind all provider-visible content including template IDs/language/parameters, link previews, buttons, signatures and attachments. Do not add a footer or tracking URL after review. Any adapter transformation that changes visible content requires a newly rendered review.

For uploaded media, preserve the exact authorized bytes or use an immutable provider reference with verified content. A mutable download URL is insufficient attachment binding. Re-fetching different bytes after approval requires a new version.

## Trusted approval record

Store these fields in the application's authoritative ledger:

- Approval ID, verified owner/principal, role/account mapping and trusted decision-event reference.
- Envelope reference, exact version and fingerprint; signature or protected server record as appropriate to the deployment.
- Decision (`approved`, `rejected` or `revoked`), decision timestamp, configured expiry and policy version.
- Explicit batch-item bindings, if the owner approves multiple visible messages together.
- Dispatch claim key, consumption state, provider message ID and outcome.

Reject client-supplied claims of approver identity or approval state. The application must authenticate the event, verify the approver's rights and enforce the current record. A digest detects changes; it does not establish origin or consent. Use one authoritative implementation of the fingerprint algorithm across clients and workers.

## State transitions

Use draft states such as `prepared -> awaiting_approval -> approved -> dispatch_claimed -> accepted/failed/unknown`. Delivery/read are independent provider events. Editing yields a new draft version and invalidates the old approval for that changed version. Rejection and revocation stop pending dispatches.

Use a transactional dispatch claim and per-conversation ownership check so two devices or workers do not send the same approval twice. Durable dispatch state must survive restarts. Do not promise exactly-once delivery merely because the application uses a lock; a provider timeout can leave the external result uncertain.

On an unknown result, retain the claim, inspect provider evidence and reconcile status. Release or retry only when the actual provider behavior makes that safe; use provider idempotency features only when documented. Do not invent a WhatsApp idempotency header.

## Cross-device rules

Display the same version, recipient and status to all authenticated owner clients. Edit on mobile must invalidate an older browser review. Simultaneous approve clicks must map to a single server-side claim. Expired sessions must reauthenticate. An offline view must be visibly stale and cannot authorize from cached state alone. Human takeover must update the shared conversation state before any queued agent response proceeds.

## Local helper verification

Run `python3 scripts/test_payload_digest.py` from this skill directory. The tests exercise ordering stability, changed recipients/content/attachments, duplicate JSON keys and malformed values. They do not test owner authentication, provider connections, device interfaces or a production dispatch gate. Those require the deployment acceptance checks in `dot-multidevice-operations`.

## WhatsApp transport eligibility

Support regular Messenger through an owner-authorized linked Web session or a verified personal-account connector, and Business through its linked-client or eligible API route. Apply customer-service-window and template rules to the Business Platform/API transport only. Recheck account identity, connection scope, owner approval and the actual transport before dispatch; do not change routes to evade a provider restriction or the owner's scope.
