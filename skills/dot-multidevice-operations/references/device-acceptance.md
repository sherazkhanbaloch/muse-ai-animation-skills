# Device acceptance and operational evidence

Use this matrix to verify the user's requirement that all support options are operable from mobile, desktop, and web browsers. These are acceptance requirements, not performed test results. Start every status as **not tested**. Record the account, client/OS version, time, method, and evidence for each result.

## Cover the actual owner surfaces

| Surface | Required owner experience | Initial status |
| --- | --- | --- |
| iPhone/iPad | Read context and drafts; edit; approve/reject where authorized; see results; pause or request takeover through a verified app or secure browser path | Not tested |
| Android phone/tablet | The same shared operations through a verified app or secure browser path | Not tested |
| Windows desktop | The same operations through a verified desktop app or browser path | Not tested |
| macOS desktop | The same operations through a verified desktop app or browser path | Not tested |
| Mobile browsers | Responsive authenticated review with readable content, attachments, safe controls, and link fallback | Not tested |
| Desktop browsers | Shared state, correct identity, full review, edits, approval results, and pause/takeover controls | Not tested |

Test the browsers the owner will actually use; do not infer Chrome, Edge, Firefox, and Safari parity from one test. When a native client lacks a feature, verify a browser or common-console route and state the route explicitly. Provider administrative functions may require a particular client; distinguish setup limitations from everyday support control.

Tawk documents iOS/Android/Windows/macOS chat clients but limits native mobile knowledge-base setup. This is why the contract requires verified alternative paths rather than identical native menus. Sources checked **2026-12-09**: [Tawk live chat](https://www.tawk.to/products/live-chat/) and [knowledge-base setup](https://help.tawk.to/article/setting-up-your-knowledge-base).

## Verify each channel's requested actions

| Channel | Actions to prove | Authority constraint |
| --- | --- | --- |
| WhatsApp | Read allowed messages, draft, review, edit, owner approval, confirmed result | Require the verified mobile owner's authorization under the WhatsApp and owner-approval skills. |
| Tawk.to | See actual property traffic, read current chats, draft/respond, human takeover | Use a verified agent transport and valid live-support scope; browser-only sessions do not prove unattended operation. |
| Outlook | Read the intended mailbox, create a real reply draft, find/edit it from required clients | Keep read-and-draft mode; sending needs separately established explicit authority. |
| Website knowledge | View source coverage, refresh status, and the knowledge revision used by a reply | Do not expose customer-private records or imply every page was ingested. |
| Owner control | Approve/reject where applicable, pause/resume, and see pending/uncertain actions | Enforce all authority on the shared server; never trust a device-local approval flag. |

Use synthetic fixtures or controlled test accounts for concurrency and failure cases. Read and draft operations require the normal task scope. A live test message requires explicit authorization for the exact staging/test destination; it must not be sent to a real customer merely to check connectivity.

## Exercise critical shared-state cases

| Case | Required result | Initial status |
| --- | --- | --- |
| Phone edit after desktop preview | Desktop approval for the old content is rejected; both devices display the new revision. | Not tested |
| Change recipient or attachment | Prior approval is invalidated and the exact new action is shown. | Not tested |
| Relevant product/policy change | Stale reply evidence is detected before dispatch and refreshed/reviewed as required. | Not tested |
| New customer message before send | Prepared response is re-evaluated; obsolete approval cannot send blindly. | Not tested |
| Same approval on two devices | One server decision/dispatch claim; the other sees the current result without another send. | Not tested |
| Double-click or replay | No extra dispatch; expired, consumed, or replayed authority is rejected. | Not tested |
| Open notification or scanned link | Read-only navigation; no approval and no message sent. | Not tested |
| Owner offline | Drafts/events wait as allowed; missing required approval never becomes automatic sending. | Not tested |
| Return online | Re-fetch current state; do not replay stale approvals or duplicate queued work. | Not tested |
| Close every browser and lock phone | If continuous operation is claimed, the independent worker remains healthy and processes an authorized test event; otherwise report monitoring stopped. | Not tested |
| Human takeover from another device | Pending Dot dispatch is blocked; all surfaces show human ownership. | Not tested |
| Disconnect credentials | New actions stop for that account; the owner sees the actual reconnect requirement. | Not tested |
| Webhook retry or duplicate event | One work item/decision is processed for that provider event. | Not tested |
| Missed subscription/event gap | Renewal or recovery resynchronizes state and rejects obsolete sends. | Not tested |
| Provider send timeout | State remains uncertain until reconciled; no blind automatic resend. | Not tested |
| Global/channel pause | New dispatches are blocked server-side across all clients and workers. | Not tested |
| Native Outlook edit | Shared review re-fetches the provider draft and invalidates stale content bindings. | Not tested |
| Broken app deep link | A normal authenticated browser fallback reaches current shared state. | Not tested |
| Session expires | Reauthentication is required; no sensitive action continues on an expired client session. | Not tested |

## Record a useful result

For each row, record `passed`, `failed`, `blocked`, or `not_tested`, the observed behavior, evidence reference, and exact remaining issue. A documentation claim may establish that a provider supports a feature; it does not establish this account, connector, or device has been tested.

Report operational readiness only for actions and device paths with evidence. Keep installed skills, configured integrations, deployed runtime, and tested client operations as separate status fields. If continuous Tawk transport is unavailable, state that gap even when native Tawk apps work for the owner.
