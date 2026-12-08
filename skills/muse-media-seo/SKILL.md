---
name: muse-media-seo
description: Prepare and audit image, video, and platform-content discovery for Muse, including Google Images, video watch pages, thumbnails, captions, transcripts, media metadata, YouTube search and discovery, and social/video platform reporting. Use for image SEO, video SEO, YouTube optimization, media launch packages, or diagnosing media discoverability.
---

# Muse Media SEO

Make useful media understandable, accessible, discoverable, and measurable on its intended surface.

## Define the asset and surface

1. Identify the media file, topic, audience, language, owner, rights, business goal, and intended publication destinations.
2. Distinguish website media, a dedicated watch page, a video-platform upload, and embedded third-party media.
3. Inspect the actual asset or a reliable transcript and frame description; never invent what a video or image contains.
4. Record which files, URLs, player behavior, accounts, and analytics are available.
5. Choose an audit, upload package, watch-page plan, image optimization plan, or performance diagnosis.

Read [web-media.md](references/web-media.md) for website images and video eligibility.
Read [platform-discovery.md](references/platform-discovery.md) for YouTube and platform measurement.
Recheck [sources.md](references/sources.md) for current requirements and reporting availability.

## Optimize website images

- Choose relevant, useful images with clear provenance and rights for the intended use.
- Use descriptive filenames and nearby context without stuffing keywords.
- Inspect actual image dimensions, format, compression, responsive behavior, and layout stability.
- Keep discoverable HTML image references and a usable fallback source where appropriate.
- Write alternative text for meaning or function, matching the actual image and surrounding task.
- Avoid repeating a long caption verbatim in alt text; provide a separate detailed explanation for complex visual information.
- Use empty alt text for purely decorative images when appropriate to the accessibility implementation.
- Verify CDN/image access, stable URLs, and relevant crawl controls.
- Consider image sitemaps for discovery gaps and structured image licensing information when supported by real rights data.
- Send loading, responsive delivery, and layout issues to `muse-performance-seo`.

## Prepare website video discovery

1. Identify whether video is the main purpose of the page and choose a useful dedicated watch page when justified.
2. Inspect the embedded player in rendered output and confirm that discovery does not rely entirely on a user interaction.
3. Verify the actual watch-page indexability and player/media accessibility through available tools.
4. Provide accurate, consistent titles, descriptions, thumbnail references, duration, dates, captions, and transcript information.
5. Use stable thumbnail and media references where required by the intended feature.
6. Check the current video eligibility guide before claiming any feature requirement is satisfied.
7. Route `VideoObject`, video sitemap, and key-moment implementation to the appropriate structured-data or technical skill.
8. Keep visible content and metadata consistent; do not add fictitious upload dates, chapter times, or media URLs.

Treat watch-page indexing and video indexing as separate checks.
Do not promise video indexing from valid markup alone.
For third-party embeds, distinguish the publisher's page from the platform's own page and measure each where access permits.

## Prepare a platform upload package

- Research the audience question and platform context; do not assume web search demand equals platform demand.
- Produce a truthful title, description, thumbnail concept, accurate captions, language settings, and useful chapters when supported.
- Choose title and thumbnail together to set an expectation that the media actually fulfills.
- Add relevant series/playlists and next actions when they help the viewer.
- Avoid misleading clickbait, irrelevant tags, fabricated engagement, or mass comment/link schemes.
- Check current platform rules and account capabilities before recommending upload options.
- Prepare the package first; publish only within authority already given.

Use [media-inventory.csv](assets/media-inventory.csv) to track files and destinations.
Use [video-launch-brief.md](assets/video-launch-brief.md) for an actionable publication package.
Use [media-qa.csv](assets/media-qa.csv) for evidence and acceptance checks.

## Diagnose performance

Separate discovery impressions, clicks, starts, views, watch time, retention, and business outcomes.
Use each provider's definitions and preserve source, period, surface, country, language, device, and audience cohort.
Distinguish YouTube Search, suggested/recommended distribution, browse surfaces, and external referrals when the data permits.
Use Search Console platform properties for supported social/video accounts when available and authorized; these describe Google discovery, not all in-platform viewing.
Inspect current Search Console generative AI reports or property groups only when present and relevant; do not assume access or feature rollout.
Change one important packaging hypothesis at a time when practical, then inspect compatible cohorts and retention as well as CTR.
Do not infer causation from a single before/after spike.

## Coordinate production and SEO

Use `muse-keyword-research` for intent and `muse-content-strategy` for editorial purpose.
Use `muse-onpage-seo` for landing-page copy, `muse-structured-data` for markup, and `muse-seo-analytics` for measurement.
For new animated media, hand a clear creative brief to the installed Muse animation skills; do not claim this skill renders video.
Resolve companions by frontmatter name, never installation IDs.
Use the `muse-seo-director` project contract when available and keep a self-contained evidence trail otherwise.

## Completion gate

Return exact inspected assets, findings, ready-to-use metadata, implementation dependencies, and verification evidence.
Separate drafts, uploaded media, published pages, indexed media, and measured results.
List missing player, account, file, or reporting access without fabricating a check.
Keep rights, accessibility, content accuracy, and restoration options attached to the publication package.
