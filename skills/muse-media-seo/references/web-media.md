# Website media workflow

## Images

Inspect the actual image and the purpose it serves. Preserve provenance, license constraints, and any attribution requirements. Write alt text that conveys meaning or function to someone who cannot see the image; do not use it as a keyword list. Place complex chart information in nearby text or an accessible data representation.

Inspect discoverable markup, fallback image source, CDN access, responsive candidates, file size, intrinsic dimensions, and displayed dimensions. Coordinate performance work with actual rendering measurements. Avoid lazy-loading the principal visible image without considering user experience and performance evidence.

Record image URLs separately from page URLs. If discovery gaps remain, consider the current image-sitemap guidance. Verify licensing metadata against actual rights records before adding it; metadata cannot grant rights the publisher does not own.

## Video watch pages

Check the page's purpose, player visibility, rendered embed, content access, thumbnail stability, and known indexing status. A dedicated page should genuinely help a person watch and understand the video. Do not create thin watch-page duplicates merely to multiply URLs.

Keep page title, description, thumbnail, transcript, and structured fields consistent with the video. Inspect source duration and chapter positions; do not derive timing from guesswork. A transcript is useful text and an accessibility aid, but it does not by itself establish that the video is indexed.

For a third-party player, record the provider URL, embedding permissions, host metadata controls, and the publisher's own page. Note which parts the user can change. Coordinate the technical approach for gated media using current official guidance instead of casually removing access controls.

## Validation layers

| Layer | Evidence | Limit |
| --- | --- | --- |
| Asset | Actual file, dimensions, duration, audio/caption checks | Does not prove web availability |
| Page | Live/raw/rendered page and player behavior | Does not prove search indexing |
| Metadata | Parsed fields and visible-content comparison | Does not guarantee enhanced appearance |
| Discovery/indexing | Applicable inspection or indexing reports | Coverage and recency may be limited |
| Outcome | Search/platform reporting with context | Does not alone prove causal impact |

For each failed layer, give the responsible system, proposed correction, acceptance test, and rollback. Do not run a broad crawl when a focused player check would resolve the question.
