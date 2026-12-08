# Internal links and change testing

## Build a link plan

Combine the page inventory, navigation, known crawl paths, and priority audience journeys. Locate relevant existing pages that can introduce the destination naturally. Record the source URL, exact insertion location, proposed anchor/context, destination, reader benefit, and validation evidence.

Prefer direct links to the intended destination when appropriate. Check response status and canonical intent instead of linking blindly through redirects or parameter variants. Use real anchor links in rendered HTML. Do not treat every JavaScript click handler as crawlable navigation.

Find important orphan candidates by comparing crawl discoveries with inventories, sitemaps, analytics, and CMS exports. State the coverage: an URL absent from one limited crawl is not necessarily orphaned. Verify navigation and contextual links before diagnosing.

Use breadcrumbs or hubs when they reflect meaningful structure. Avoid adding irrelevant sitewide links or repeated exact-match anchors simply to move a metric. Do not prescribe a fixed internal-link count per page.

## Test changes at the right scope

For one page, compare before and after fields, rendered hierarchy, facts, and link destinations. For templates, sample different content lengths, locales, missing optional fields, variants, and pagination states. Check a representative mobile layout. Retain snapshots and timestamps.

Define acceptance as observable conditions: the title describes the selected product, essential text appears in the rendered page, the source link points to the final intended URL, and the old claim has been corrected. Avoid acceptance criteria such as "Google ranks this page first" because the edit cannot guarantee that outcome.

## Observe effects carefully

Record the hypothesis and publication date. Use a compatible baseline and comparison period, preserve device/country/query mix, and inspect indexing or recrawl evidence if available. A CTR increase can reflect position, SERP format, query composition, branding, or seasonality as well as title changes. Report association and uncertainty unless the design supports stronger inference.

For substantial template changes, coordinate with the analytics and director skills on rollout cohorts, guardrails, and rollback triggers. Never use a global sitewide change as an unrecorded experiment.
