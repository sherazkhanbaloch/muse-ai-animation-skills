# Engine controls and source register

Checked 2026-12-09. These controls change quickly. Reopen the exact provider documentation before preparing or applying a live configuration. Preserve the user's separate preferences for search discovery, training and user-requested access.

| Surface | Current operational distinction | Official source |
| --- | --- | --- |
| Google generative search | Check indexed/snippet eligibility and the Search Console inclusion control; inspect parent/child inheritance. Do not infer the setting without property access. | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide ; https://support.google.com/webmasters/answer/16908024 |
| Google control families | Search generative AI inclusion, Google-Extended, GoogleOther, snippet controls and noindex have different purposes. Choose the mechanism for the owner's intended use, using current documentation. | https://developers.google.com/search/docs/fundamentals/gen-ai-controls |
| Bing/Copilot | Apply Bing discovery/indexing/content guidance and inspect current grounding/preview directives; Google directive semantics are not a substitute. | https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a |
| ChatGPT search | OAI-SearchBot manages automatic search crawling; GPTBot addresses training. ChatGPT-User performs user-triggered actions and does not control search eligibility. | https://developers.openai.com/api/docs/bots |
| Perplexity | PerplexityBot is the search crawler; Perplexity-User handles user-triggered fetching. Verify each against its own current published identity information. | https://docs.perplexity.ai/docs/resources/perplexity-crawlers |
| Claude search | Claude-SearchBot, Claude-User and ClaudeBot have distinct search, user-request and training roles. Check the current preference-signal rollout and provider rules instead of generalizing another provider's behavior. | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler |
| Changed URLs | IndexNow notifies participating engines about additions, updates and deletions. Receipt is not an indexing guarantee. Verify ownership, eligible host, current protocol and existing authorization before submission. | https://www.indexnow.org/documentation ; https://www.indexnow.org/en_gb/faq |

Google's current guide does not require special AI markup or llms.txt and does not treat llms.txt as a visibility/ranking benefit. Maintain such files only for a known consumer or another documented purpose. Do not assume this statement describes every engine or tool.

## Control change procedure

1. Record the desired owner policy and current effective setting per host/path/property.
2. Read the official source and capture its date and relevant rule. Inspect robots/headers/meta plus CDN/server evidence when available.
3. Produce the minimal configuration diff, affected scope, expected effect and rollback. Keep training policy separate from search policy.
4. Apply already-authorized changes, or present the concrete diff for the missing authorization.
5. Verify the deployed configuration and eventual provider behavior separately. Account for caching and reporting latency without promising a fixed propagation time.

Do not treat merely changing a user-agent header as proof of bot access. Do not copy broad WAF bypass examples without reviewing security ownership and the exact identity/path scope.
