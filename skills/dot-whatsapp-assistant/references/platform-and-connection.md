# WhatsApp platform and connection reference

Documentation checked: 2026-12-09. Recheck the official pages before configuring an integration; do not pin a remembered API version, price, or account-eligibility rule.

## Choose the connection from observed capabilities

| Account or route | Scope to establish | Dot operating mode |
| --- | --- | --- |
| Regular WhatsApp Messenger | Owner-linked official WhatsApp Web session with permitted browser control, or an actually supported personal-account connector | Read available messages, draft, and send exact owner-approved replies while the authorized session or connector is available |
| WhatsApp Business app | Owner-linked official Web session, verified connector, or eligible configured coexistence | Use the linked-client workflow or the configured API route; keep their transport rules distinct |
| WhatsApp Business Platform / Cloud API | Business account, phone-number asset, permissions, incoming events, retained history, send tool, status events | Use a persistent integration with a separate owner-approval gate |
| Manual export or pasted conversation | Included messages, timestamps, attachments, and gaps | Draft from the supplied snapshot; make no claim of live reading or sending |
| Linked official Web route | Actual permitted browser automation and an authenticated owner-selected session for regular or Business app | Operate the visible client under the same approval rules; stop on logout, unavailable session, or recipient ambiguity |

Meta documents Cloud API as a business-phone messaging API. See [WhatsApp Business Platform overview](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview/). Treat support for an arbitrary personal account as unverified until the selected connector demonstrates it. Discover optional providers from the current integration catalog; do not require a particular vendor or infer that a listing is a working connection.

Use [personal and business modes](personal-and-business-modes.md) for official linked-client setup, the read/draft/approved-send browser workflow, and the distinct account configuration examples. Manual exports supplement either mode but do not create live access.

## Understand history and coexistence

Eligible WhatsApp Business app coexistence can preserve app use while exposing API functionality. With the business's consent, it can synchronize up to six months of individual chat history; the documented synchronization excludes group history and has onboarding timing requirements. Check actual eligibility, device restrictions, consent, and successful completion before claiming history coverage. See [Onboard WhatsApp Business app users](https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users/).

Store the actual coverage start, known gaps, import origin, and event cursor. Do not represent missing messages as an empty conversation. Route edits, revocations, and business-app echoes into the same conversation state. Do not let an echo trigger a reply to the business's own message.

## Build Cloud API event ingestion only when deployment is requested

The WhatsApp-specific [webhook endpoint reference](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/create-webhook-endpoint/) specifies HTTPS, GET endpoint verification, HMAC-SHA256 POST validation, and retrying failed deliveries for up to seven days. It also states that historical webhook data cannot be fetched through an API.

Apply these deployment controls:

1. Validate the verification request and POST signature using secure configuration. Verify the signature against the original request body before trusting parsed fields.
2. Confirm the event belongs to an authorized account.
3. Persist each validated event durably before acknowledging successful receipt; then process it asynchronously.
4. Deduplicate with provider event/message identifiers and event type. Process every item in a batch and tolerate duplicate or out-of-order events.
5. Keep message content, status changes, errors, and administrative events distinct. Resolve ordering with provider timestamps and current authoritative state.
6. Monitor event lag and credential failures. Stop automatic send attempts when account access or approval checks are unavailable.

Use the WhatsApp-specific retry guidance; the generic Graph webhook guide may describe a different retry period. Treat retry timing as provider behavior, not a substitute for a durable application queue.

Current [WhatsApp webhook documentation](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/overview/) describes business-scoped user identifiers; some messages can omit phone-number fields. Preserve the returned identifier and use only the recipient form supported by the selected API version and connector.

## Check outgoing-message eligibility

For Cloud API, the [service-message documentation](https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages/) describes the 24-hour customer-service window, eligible template use outside it, and asynchronous delivery status. A successful API send response confirms acceptance, not delivery. Evaluate this window from verified provider events at transmission time. Do not extend it based on an owner approval or imported history. These API window/template checks are not requirements for ordinary Messenger or Business app/Web replies.

For business messaging, follow the current [WhatsApp Business Messaging Policy](https://whatsappbusiness.com/policy/) for customer permission, opt-outs, and human escalation. For all modes, honor recipient preferences and applicable platform rules independently of the mobile owner's approval. Retain a usable escalation route without making unsupported promises about response times.

## Operate across devices

Use one authoritative server-side record for each account, conversation, draft, approval, and send attempt. The native mobile app, desktop app, and browser are access surfaces; their availability does not establish automation capability.

For owner review from any supported device, expose an authenticated responsive interface with current conversation state, full payload preview, and explicit approve/edit/reject controls. Restrict the approval action to the verified mobile owner. Ensure device changes do not create duplicate drafts or approval tokens.

Prefer supported secure sign-in and session revocation. Redact customer details from lock-screen notifications and avoid placing approval tokens, credentials, or complete message contents in notification URLs. Require a fresh server-side eligibility check after a delayed or offline approval attempt.

Keep continuous webhook consumption and delivery reconciliation in the deployed integration. A skill file provides operating instructions; it does not supply hosting, native-app controls, or persistent execution.
