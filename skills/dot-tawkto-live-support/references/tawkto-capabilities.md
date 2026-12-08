# Tawk.to capability and integration reference

Verified against official provider pages on **2026-12-09**. Recheck the cited documentation before implementation because endpoints, plans, and client features can change. Treat the operational requirements below as skill design choices, not claims that Tawk supplies a Dot connector.

## Choose a transport

| Surface | Documented purpose | Verification boundary |
| --- | --- | --- |
| Agent dashboard | Observe visitors and handle conversations | Verify authenticated property access and the exact UI controls; bounded browser access is not an unattended runtime. |
| Website JavaScript API | Control the visitor widget and listen for widget events | Do not treat visitor callbacks or input prefilling as an agent read/send service. |
| Webhooks | Notify an external endpoint of supported event types | Do not assume a complete stream of every live visitor message. |
| REST API | Automate documented account data and management operations | Verify current access, methods, scopes, and live capabilities individually. |
| Native AI Assist | Run Tawk's hosted support agent with supplied knowledge and tools | Distinguish this agent from an external Dot transport and verify deployment channel scope. |

### Dashboard and traffic

Use Active > Visitors and filter the intended property. Tawk distinguishes unanswered, served, active, and idle visitors. A session can show visited pages; merely opening it does not send a message. Joining and sending starts the agent interaction. Consent settings, exclusions, and monitoring sleep behavior affect what is visible. Do not infer complete site analytics from this view. [Monitoring website visitors and chat sessions](https://help.tawk.to/article/understanding-visitor-monitoring-and-chat-sessions).

Read the actual incoming-chat state, select the property, and join the intended conversation before responding. Refresh observed UI rather than relying on remembered selectors. [Answering an incoming chat](https://help.tawk.to/article/how-to-answer-an-incoming-chat).

### JavaScript API

Use the JavaScript API for supported website widget behavior. `setChatInputMessage` puts text in the visitor's input for that visitor to review and send. Message callbacks do not establish an authenticated server-side agent-send API. Never manufacture `sendMessage`, a private websocket protocol, or hidden dashboard endpoints from assumptions. [JavaScript API reference](https://developer.tawk.to/jsapi/).

### Webhooks

The public webhook documentation lists chat start, chat end, new transcript, and ticket creation events. Verify `X-Tawk-Signature` with the documented HMAC-SHA1 method over the actual payload bytes and the configured secret; use a constant-time comparison. Deduplicate retries using `X-Hook-Event-Id`, store accepted work durably, and acknowledge promptly. Provider retries can continue for twelve hours, with a thirty-second response timeout. Keep secrets server-side. [Webhook protocol](https://developer.tawk.to/webhooks/).

Treat transcript events as records of concluded chats rather than every-message delivery. A chat-start event is not a continuous conversation stream. Recheck current event timing and available types when setting up the endpoint. [Creating and managing webhooks](https://help.tawk.to/article/creating-and-managing-webhooks).

### REST API

Official help describes the REST API as alpha with API-key access available on request. It lists transcript/ticket export, metrics, contacts, property administration, widgets, knowledge-base management, and webhooks. Its overview does not verify live agent sending or a live visitor stream. Use only methods actually documented for the approved account. Inspect current scopes, request limits, and `Retry-After`; do not poll rapidly to imitate a missing stream. [REST API overview](https://help.tawk.to/article/rest-api). Follow its linked [method documentation](https://docs.tawk.to/) when accessible; those method pages could not be verified during this skill's research.

### Native AI Assist

Use AI Assist as Tawk's hosted responder when the owner selects that deployment. The setup wizard can activate AI Assist, so inspect deployment state before configuration. Verify which channels the agent will answer and keep unsupported channels disabled. [Getting started with AI Assist](https://help.tawk.to/article/getting-started-with-ai-assist).

Custom API integrations let AI Assist call business endpoints, such as catalog or order lookups, using a declared schema and authentication. They do not by themselves expose an incoming API through which Dot can send arbitrary agent messages. Limit integration access to the minimum required records and actions. [Custom API integration](https://help.tawk.to/article/how-to-set-up-a-custom-api-integration-with-apollo-ai).

## Meet the device requirement

Tawk advertises native iOS, Android, macOS, and Windows clients for customer chat. Use these as human operating surfaces where appropriate; their existence does not grant Dot native-app control. [Live chat product](https://www.tawk.to/products/live-chat/).

The iOS guide documents opening active chats through Monitoring, joining, typing, and sending. Use current mobile controls rather than desktop instructions. [Responding on iOS](https://help.tawk.to/article/how-to-respond-to-an-incoming-chat-on-ios). The Android guide confirms chat handling and property access in the mobile app. [Android account and agent access](https://help.tawk.to/article/inviting-and-managing-agents-on-android).

Verify notifications on each actual device. Push delivery depends on OS permissions, notification settings, connectivity, and background restrictions. A notification is an alert, never an approval or evidence that a send occurred. [Testing mobile notifications](https://help.tawk.to/article/how-to-test-push-notifications-on-the-tawkto-app).

Keep native-client feature parity separate from shared operational access: Tawk currently limits knowledge-base setup to web or Windows/macOS desktop clients, not the iOS/Android app. Route unsupported administration through a verified browser or authorized backend. Do not promise all native menus on every device. [Knowledge-base setup](https://help.tawk.to/article/setting-up-your-knowledge-base).

For external Dot automation, require one durable server-side queue, owner identity, draft store, conversation ownership record, and send ledger. Expose those controls through an authenticated responsive interface or a verified ChatGPT/client surface. Confirm availability on the intended mobile browser, desktop browser, and apps before calling the requirement complete. Label this custom integration work as unimplemented until built and tested.

## Supply knowledge and verify handoff

AI Assist accepts website text, FAQs, documents, knowledge-base articles, and other configured sources. Website ingestion can miss images, visual elements, and some tables. Do not call a URL submission a complete website read. Use the website knowledge skill's URL inventory, freshness rules, and coverage report. [AI Assist data sources](https://help.tawk.to/article/understanding-ai-assist%E2%80%99s-data-sources).

Configure the actual transfer mechanism as well as the wording. AI Assist's preview can show response text without performing the transfer. If no agent accepts a transfer, a visitor-facing transfer notice does not guarantee a ticket or a later team reminder. Configure an explicit offline fallback and verify it with an authorized test. [Escalation instructions](https://help.tawk.to/article/using-base-prompt-instructions-for-escalation) and [transfer shortcuts](https://help.tawk.to/article/how-to-train-apollo-ai-to-transfer-chats-to-human-agents).

## Adapter acceptance evidence

Require evidence of correct property isolation, current visitor observations, live message retrieval, a single authorized send, confirmed human takeover, reconnect recovery, and device handoff. Record unsupported operations explicitly. Use a controlled environment or an expressly authorized test customer; creating a skill does not authorize a real customer message.

If only webhooks and the website JavaScript API are available, mark unattended Dot live replies as blocked until a supported agent transport exists. Continue with knowledge preparation, drafts, reporting, and the native AI Assist alternative where desired.
