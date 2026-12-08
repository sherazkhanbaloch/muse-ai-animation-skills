---
name: muse-aeo-geo
description: Improve and measure answer-engine optimization and generative-engine optimization for Google AI search, Bing/Copilot, ChatGPT search, Perplexity, Claude search, featured answers, and other retrieval-backed experiences. Use for AEO, GEO, AI visibility audits, citation/mention research, crawler controls, answer-focused content, entity consistency, or engine-specific AI-search measurement.
---

# Muse AEO and GEO

Build discoverable, accurate material that helps people resolve real questions. Evaluate each engine and surface separately. Treat proposed citation tactics as hypotheses unless an official source or a controlled observation supports them.

## Define the target

1. Record domain/brand aliases, products/entities, audiences, countries/languages, priority tasks, target engines/modes, and commercial goals.
2. Separate ordinary search results, featured answers, generative search citations, brand mentions, recommendations, referral visits and conversions. Define which outcome matters before choosing metrics.
3. Capture a baseline using available engine reports plus a fixed prompt panel. Do not invent demand, citation frequency or competitor traffic when a tool is absent.
4. Read [current engine controls](references/engine-controls.md), [measurement design](references/measurement.md), and [answer content workflow](references/answer-content.md) as the task requires. Recheck their official sources before live changes.

## Audit discovery and controls

Check public reachability, original/rendered textual content, internal discovery, status, indexability, canonicals, snippet restrictions, robots directives, CDN/WAF behavior, and relevant provider inclusion settings. Record observed timestamps and page/property scope.

Separate search crawling, user-requested fetching, model training, and agentic browsing. An allow rule for a training bot is not a requirement to gain search citations. A robots rule is not authorization for a bot to access protected content. Inspect owner preferences and do not replace them merely to pursue visibility.

For Google, check the actual Search Console Search generative AI setting and its parent-property inheritance where accessible. For other engines, use their current documented bots and controls. Verify bot identity through official methods/IP information when diagnosing logs; a user-agent string alone can be spoofed. Prepare a narrow change and rollback if access is unintentionally blocked; do not broadly disable security controls.

## Build useful answer coverage

- Map genuine user questions by intent and task stage to existing canonical pages. Distinguish research, comparison, transaction, troubleshooting, local and post-purchase needs.
- Check the current result/answer context. Record sources cited and what evidence or unique utility they provide. Do not rewrite competing pages or manufacture unsupported claims.
- Present a direct, qualified answer where it improves comprehension, followed by the evidence, conditions, method, dates, examples and next action needed to use it.
- Add original research, first-hand demonstrations, accurate product/service facts, useful data/tools, and identifiable accountable authors/reviewers where appropriate.
- Keep entity names, product attributes, contact information, definitions, units and dates consistent across the website and legitimately maintained profiles/feeds.
- Use readable structure, descriptive headings, comparison tables and accessible media when they serve users. Do not impose universal answer lengths, sentence counts, keyword density, or a special AI-writing formula.
- Use structured data only for truthful supported entities/features. Coordinate with Muse Structured Data, On-page SEO, Content Strategy, Local SEO and Ecommerce SEO as needed.

## Measure and improve

Copy [the prompt panel](assets/prompt-panel.csv), [observation log](assets/ai-observations.jsonl), [experiment plan](assets/aeo-experiment.md), and [control inventory](assets/control-inventory.csv).

Predefine prompts, sampling dates, repetitions, languages, locations, modes and evaluation rules. Preserve full prompts and raw response evidence, retrieval/citation URLs, tool failures and missing outputs. Record a sample mention rate, cited-response rate, citation correctness, referral/conversion outcomes, and confidence limits where appropriate. Deduplicate citations within each response and use explicit denominators. Do not average incompatible engines into a fictional universal AI rank.

Use current native reports where available and state what the actual account/export exposes. Search Console's generative AI reports and observed prompt-panel results have different populations and definitions. Report them separately. Do not infer all AI traffic from referral strings or a zero-click outcome from missing referral data.

Select a focused improvement, preserve an unaffected comparison cohort where possible, and annotate the release. Repeat a stable panel while separately exploring new prompts. Describe association and uncertainty rather than claiming a single content edit caused model preference. Send metric interpretation and experiment design to Muse SEO Analytics.

## Completion standard

Return engine-specific findings, evidence and coverage, factual/content gaps, proposed changes, control decisions, expected mechanism, acceptance tests, rollout scope and measurement plan. Use the director's issue/evidence contract if available.

Never guarantee citation, placement, grounding, or recommendation. Do not stuff hidden instructions into pages, manipulate AI outputs with prompt injection, buy fake mentions, fabricate comparisons/reviews, or claim llms.txt universally improves search rankings. Optional machine-readable files require a documented consumer and purpose; they are not a substitute for accurate accessible content.
