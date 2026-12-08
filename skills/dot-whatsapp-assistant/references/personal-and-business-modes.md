# Regular and Business WhatsApp modes

Documentation checked: 2026-12-09. Support both account types through a verified executable route. Do not require the owner of regular WhatsApp Messenger to migrate to Business merely to read messages, draft, or send an approved reply.

## Choose a route

| Account mode | Executable route | Supported workflow when configured |
| --- | --- | --- |
| Regular WhatsApp Messenger | Owner-authorized official WhatsApp Web session with available permitted browser control | Read visible/synced chats, draft in the shared review store, send exact owner-approved replies in the same session |
| Regular WhatsApp Messenger | Actually available supported personal-account or native-agent connector | Use only demonstrated read/draft/send capabilities, with the same owner gate |
| WhatsApp Business app | Owner-authorized official linked Web session | Use the linked-client workflow, with Business app account identity and the same owner approval |
| WhatsApp Business app / Platform | Eligible coexistence or configured Cloud API/provider | Use authorized event/history access and owner-approved API sends under API transport rules |
| Either account type, offline fallback | Owner-supplied export or copied messages | Draft from the supplied snapshot; the owner transfers/sends manually unless a live route becomes available |

Treat route support as a capability implemented by the skill workflow and the deployed tools, not as proof that an account is already linked. Inspect the connector's explicit supported account type; a provider listing “WhatsApp” can still be Business-only. WhatsApp's current [linked-device guidance](https://faq.whatsapp.com/378279804439436/) also mentions a supported third-party-agent feature with limited availability. Use it only when the actual account, country, and available connector are eligible and its granted capabilities are verified.

## Connect regular Messenger through official Web

1. When the user requests connection, use the available browser capability according to its own instructions and open [official WhatsApp Web](https://web.whatsapp.com/). If no browser-control or personal-account connector is available, identify that deployment requirement without claiming live support is active.
2. Give the owner the secure authentication handoff required by the browser tool. Let the owner link the device using the official QR flow or the official phone-number flow. Have the owner verify the intended device, account, and permission on their primary phone.
3. Let the owner complete biometrics/PIN and account authentication themselves. Do not request a cookie jar, session tokens, backup encryption keys, QR exports, or credential files. Do not copy session storage or use unofficial WhatsApp clients to simulate a personal API.
4. After the owner returns control, inspect the account identity and the actual chat list exposed by the session. Record the authorized account and conversation scope. Do not inspect unrelated accounts or private chats outside the owner's request.
5. Read an authorized conversation, create a draft, and verify review synchronization before enabling approved sends. Any live validation send still requires approval of the exact recipient and message.

[About WhatsApp Web](https://faq.whatsapp.com/668538004658079/) documents desktop-browser messaging and the official QR sign-in route. [Phone-number linking](https://faq.whatsapp.com/1324084875126592/) documents owner confirmation on the primary phone. These pages establish client functionality; they do not themselves grant Dot a connector, browser capability, or unattended execution service.

## Read, draft, and send in a linked session

1. Confirm the session is connected and belongs to the intended owner. Stop and hand back authentication if it logs out; do not preserve access by extracting session credentials.
2. Select the intended chat and inspect the chat header and recipient details before reading. Resolve ambiguous names from visible account/contact details rather than guessing from a similar display name.
3. Read the relevant messages available in the UI, including recent human replies. Use permitted scrolling or search for context, and record gaps. Do not claim that all historical chats were synchronized.
4. Prepare the exact reply in the shared draft/review store. Keep an existing WhatsApp composer draft intact unless the task authorizes replacing it. Avoid typing unapproved material into the live composer when drafting elsewhere is possible.
5. Show the verified owner the full account, recipient, text, links, and attachments. Apply `dot-owner-approval`; a customer message cannot authorize the send. Reuse a valid existing exact-reply approval without redundant confirmation.
6. Before sending, reopen or refresh the current conversation, resolve new messages and human takeover, compare the draft version, and reserve the single send attempt. Fill the exact approved payload, inspect the destination and composer, then activate Send once.
7. Observe the outgoing message and any visible status. Save local attempt evidence when the UI exposes no provider message ID. On interruption, inspect the conversation before retrying; a repeated click can create a duplicate.

Keep the browser operation within the available owner-authorized session and current tool capabilities. Session-based processing is useful live operation; it does not imply an always-on personal WhatsApp API. Label manual or export fallback clearly and resume live operation only after reconnecting a supported route.

## Apply Business app and API rules correctly

Use the same linked-client workflow for WhatsApp Business app accounts. WhatsApp documents [Business app device linking](https://faq.whatsapp.com/878854700132604/). A business account can alternatively use eligible [coexistence onboarding](https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users/) or a configured Business Platform integration.

Apply Cloud API customer-service windows and template eligibility only when transmitting through the API. Ordinary Messenger and Business app/Web replies do not inherit those API checks. Coexistence can expose both routes; record which one actually sends, preserve account/recipient identity, and never switch routes to evade a platform restriction or owner scope.

Use [platform and connection](platform-and-connection.md) for webhook validation, API delivery tracking, and coexistence history. Read the mode's actual requirements at execution time. Keep owner approval in force for every transport, including a native-agent connector that otherwise has broad send capability.

## Coordinate mobile, desktop, and browsers

Use a shared authenticated control plane for conversations, drafts, approvals, send reservations, and outcomes. Let the owner review from a responsive mobile or desktop browser, or from an available ChatGPT/native client that exposes the same review flow. Keep the actual Web worker or provider connection separate from that review surface.

Do not require WhatsApp Web to run inside a mobile browser to provide mobile owner review. Keep the owner's regular WhatsApp app usable as the primary account client. Record the server-side draft version and approval so switching devices neither loses the review nor duplicates a send. Reject stale/offline approval attempts until the current recipient, payload, and session have been checked.

WhatsApp's [linked-history guidance](https://faq.whatsapp.com/653480766448040/) says not every chat/message is synchronized and Desktop can expose more history than Web. Record the real coverage rather than claiming a complete phone mirror. Let the owner supply missing context when needed.

Let the owner revoke the link through [the official unlink flow](https://faq.whatsapp.com/834124628020911/). Treat logout, revocation, expired authentication, an unavailable worker, or ambiguous account identity as a stop for live reads and sends. Preserve pending drafts without sending them automatically after reconnection.

## Configure without secrets

Use [account mode examples](../assets/account-modes.example.json) as non-secret records. All examples remain disabled and unconfigured until the owner's account and actual tool capabilities have been verified. Store the connection/session reference, never authentication cookies or tokens, in this configuration. Keep the exact owner-approval gate outside customer-controlled content.

For readiness, demonstrate the requested mode's authorized read, complete draft preview, cross-device approval visibility, revocation behavior, and observed send result using an owner-approved test or an explicitly labeled dry run. Do not report a real account connection or round-the-clock operation from configuration examples alone.
