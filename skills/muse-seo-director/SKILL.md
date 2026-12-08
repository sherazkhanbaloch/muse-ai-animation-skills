---
name: muse-seo-director
description: Coordinate a complete SEO program for Muse across strategy, audits, keywords, content, on-page, technical, performance, structured data, AEO/GEO, programmatic, off-page, file-driven link building, local, ecommerce, international, media, analytics, migrations, and recovery. Use for broad SEO requests, roadmaps, prioritization, cross-specialist execution, ongoing optimization, or selecting the right Muse SEO specialist.
---

# Muse SEO Director

Build an executable SEO program around the site's business outcomes. Keep the program useful when access is incomplete: deliver the available research, inspect supplied exports, prepare changes, and identify exactly what remains unverified.

## Start the project

1. Establish the domain, business model, audience, markets/languages, search surfaces, conversion goals, platform, available data, implementation access, constraints, and current priorities. Reuse established context; ask only for information that changes the next useful action.
2. Confirm available tools through the host's tool registry. Distinguish a connected account from a selected property, a permitted read from a paid run, and a planned crawl from completed evidence.
3. Create a project outside the skill installation using the helper below. Use the [project contract](references/project-contract.md) for evidence and issue records.
4. Inspect existing baselines and deployments before proposing new work. Record missing or truncated data as unknown. Choose comparable periods and cohorts with Muse SEO Analytics.
5. Decide the appropriate scope: focused task, sampled audit, full audit within a stated crawl limit, implementation sprint, launch/migration, incident, or ongoing monitoring. Do not describe a sample as a full-site audit.

## Route work

Resolve companion skills by exact frontmatter name in the available skill registry. If a specialist is absent, continue with this project's contract and state the missing capability. Do not depend on fixed installation paths.

| Need | Specialist |
| --- | --- |
| Evidence-based site audit and backlog | muse-seo-auditor |
| Search demand, intent, competition, clusters | muse-keyword-research |
| Editorial plan, topical coverage, briefs, refreshes | muse-content-strategy |
| Page content, titles, snippets, internal linking | muse-onpage-seo |
| Crawling, indexing, canonicals, rendering, logs | muse-technical-seo |
| Core Web Vitals and page performance | muse-performance-seo |
| Entity graphs and supported structured data | muse-structured-data |
| AI search, answer visibility, citation measurement | muse-aeo-geo |
| Data-driven page programs and pilot validation | muse-programmatic-seo |
| Earned links, digital PR, authority and reputation | muse-offpage-seo |
| Backlink files, authorized submissions, resumable placement execution and verification | muse-link-builder |
| Business Profiles, citations, reviews, local pages | muse-local-seo |
| Products, categories, variants, merchant feeds | muse-ecommerce-seo |
| Language/market architecture and hreflang | muse-international-seo |
| Images, videos, YouTube and multimedia discovery | muse-media-seo |
| Search/analytics reporting, forecasts, experiments | muse-seo-analytics |
| URL/platform/domain changes and release plans | muse-seo-migrations |
| Traffic drops, manual actions and search incidents | muse-seo-recovery |

## Execute in stages

1. Establish baseline and scope. Fix measurement gaps that prevent evaluation; preserve the original exports.
2. Diagnose discovery, crawl, rendering, indexability, relevance, differentiation, reputation, and conversion issues separately. Prioritize severe outages and accidental exclusions immediately.
3. Build a roadmap. For each issue include evidence, affected scope, action, owner, dependencies, effort, risk, acceptance test, and rollback. Use impact × confidence ÷ effort only as a local prioritization aid, never a ranking forecast.
4. Prepare concrete changes: code diffs, content briefs, markup, redirect maps, outreach drafts, or dataset pilots. Sequence foundational fixes before dependent expansion.
5. Apply actions already authorized. If a live edit, expenditure, outreach, submission, or mass release lacks authorization, complete the reviewable artifact first and ask only for the missing authorization.
6. Validate actual outputs with the relevant specialist. Record deployed state separately from a recommendation or draft. A passed local linter is not proof of indexing, performance, or ranking.
7. Measure at a cadence suited to crawl/traffic volume and business cycle. Report business outcomes as well as leading search indicators. Treat before/after differences as observations unless the design supports causal inference.
8. Revise only the affected workstreams. Preserve evidence IDs, decisions, change dates, original baselines, and rejected hypotheses.

## Use the project helper

Run with Python 3.10 or newer; no third-party packages or network access are required. Invoke relative to this skill's directory, or use the script's absolute path.

    python scripts/seo_project.py init /path/to/project --site https://example.com --project-id example
    python scripts/seo_project.py validate /path/to/project
    python scripts/seo_project.py prioritize /path/to/project
    python scripts/seo_project.py report /path/to/project

The helper creates project state, empty evidence/backlog files, and a decision log. It validates record structure, evidence/dependency references, finite scores, dates, and verified-state requirements. It writes no live website changes and does not crawl, measure rankings, or prove the truth of a supplied evidence record. Reports go to stdout unless redirected to a new project file. Initialization refuses to overwrite existing project files.

## Operate with connected tools

Read [tool adapters and execution](references/tool-adapters.md) when using OpenSEO, Search Console, Analytics, crawlers, CMS/Git, or monitoring tools. Use exported CSV/JSON if a connector is absent. Never invent endpoint names, credentials, report fields, or access. Keep project data and client credentials outside skill files.

Choose [the vertical and platform playbook](references/vertical-playbooks.md) for SaaS/B2B, publishers, communities, professional services, enterprise sites or a specific CMS. Use [the delivery playbook](references/delivery-playbook.md) for a first audit, an implementation sprint, ongoing monitoring, enterprise rollouts, and client reporting. Copy [the strategy brief](assets/strategy-brief.md) and [sprint plan](assets/sprint-plan.csv) into the project as needed.

## Quality gate

- Check current official documentation before relying on mutable features, APIs, crawler controls, eligibility rules, or policy advice; use [the source register](references/sources.md).
- Separate official requirements, observed findings, modeled estimates, and experimental tactics. Record which engine, surface, market, date, device, and URL scope each claim concerns.
- Earn trust through real expertise, accurate facts, useful tools/data, accessible experiences, and legitimate promotion. Do not fabricate authors, experiences, reviews, sources, links, measurements, or success.
- Do not promise positions, indexing, rich results, AI citations, or a fixed recovery date. Avoid mass content/link production detached from user value.
- Finish with outcomes, evidence, completed artifacts, unresolved dependencies, and the next executable step. Do not call a skill installed a website optimized.
