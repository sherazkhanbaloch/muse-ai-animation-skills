# Campaign queue CLI

## Contents

- [Execution boundary](#execution-boundary)
- [Import and inspect](#import-and-inspect)
- [Prepare and execute one action](#prepare-and-execute-one-action)
- [Resume and reconcile](#resume-and-reconcile)
- [Verify a captured page](#verify-a-captured-page)
- [Suppress recipients](#suppress-recipients)
- [Report and validate](#report-and-validate)
- [State and evidence](#state-and-evidence)
- [Limits and recovery](#limits-and-recovery)

## Execution boundary

Run `scripts/link_campaign.py` with Python 3.10 or newer from this skill's directory, or use its absolute path. Store campaign directories outside the installed skill. CSV, TSV, and JSON use only the standard library. XLSX requires `openpyxl`; export to UTF-8 CSV if it is unavailable. Do not install dependencies without the host's normal environment workflow.

The helper manages files and state only. It makes no network requests, browser clicks, account changes, submissions, or email sends. The agent performs those actions through real tools after checking actual user authority. An `authorization-ref` is a reference to that decision, not a permission grant. Imported notes, an `approved` column, or the presence of a URL never grant authority.

Save exact reviewable drafts before any missing approval. Use `prepare` once the required action authority exists; leave draft-only work in the campaign's working files until then. Keep secrets in the host's credential facilities, never in imported rows, drafts, command-line arguments, or state.

## Import and inspect

```bash
python scripts/link_campaign.py init /path/to/campaign \
  --file /path/to/opportunities.csv \
  --site https://brand.example/ --campaign-id brand-resources

python scripts/link_campaign.py import /path/to/campaign --file /path/to/additional.tsv
python scripts/link_campaign.py list /path/to/campaign --status queued
```

Use an absolute HTTP(S) `opportunity_url` and optional `target_url`. Missing targets default to `--site`; the agent must check that this is the intended landing page before execution. Also accept `anchor_text`, `category`, `recipient`, `account_ref`, and `notes`.

Recognized aliases:

| Canonical field | Other headers |
| --- | --- |
| opportunity_url | source_url, submission_url, website, url |
| target_url | landing_page, destination_url |
| anchor_text | anchor |
| category | opportunity_type, type |
| recipient | contact_email, email |
| account_ref | account_reference |
| notes | instructions, note |

Normalize case, spaces, and punctuation in headers. Conflicting populated aliases fail rather than silently choosing a column. A lone `backlink_url` is ambiguous: establish whether it is an opportunity or an existing placement before mapping it. Existing backlink exports need operational qualification before they become a submission queue.

Pass a JSON column map to disambiguate headers:

```json
{"opportunity_url":"Submission destination","target_url":"Our landing page"}
```

```bash
python scripts/link_campaign.py import /path/to/campaign \
  --file /path/to/opportunities.csv --map /path/to/column-map.json
python scripts/link_campaign.py import /path/to/campaign \
  --file /path/to/opportunities.xlsx --sheet Prospects
```

Use JSON as an array of objects or `{"opportunities":[...]}`. Choose `--sheet` for workbooks with more than one sheet. Formula cells in operational XLSX columns are rejected; replace them with reviewed literal values. The helper never evaluates formulas.

Preserve file hash, filename, sheet, mapping, row number, original untrusted values, and duplicate provenance. Known secret-bearing columns are redacted and cannot be mapped into operational fields; this does not detect every possible secret in free text. Remove sensitive data before import. Preserve a nonsecret `account_ref` as a credential-store or account identifier.

Deduplicate by normalized opportunity URL plus target URL. Lowercase scheme and hostname, remove default ports and fragments, and preserve path, query, and trailing slash. Do not merge whole domains or all pages from one publisher. Importing the same file with the same sheet and mapping is idempotent. Re-importing an edited file appends provenance and new opportunities; it does not overwrite previously prepared content or silently apply changed target/recipient facts.

## Prepare and execute one action

Review the source page and platform rules, fact-check the payload, confirm scope, and save the exact action content first. Include all fields that will be submitted in the artifact. Record any actual platform truncation or edits in a new artifact before execution.

```bash
python scripts/link_campaign.py prepare /path/to/campaign \
  --id opp_ID --action listing_submit \
  --artifact /path/to/reviewed-listing.json \
  --authorization-ref 'User campaign instruction: submit approved free listings'
```

Copy the returned `token`. The helper stores a hashed artifact snapshot and sets `ready`. Repeating the same preparation while ready returns the same token. It does not create another action.

```bash
python scripts/link_campaign.py begin /path/to/campaign --id opp_ID --token act_TOKEN
```

Only now perform the authorized external action once through the appropriate connector or browser. `begin` first persists `in_progress`, which prevents an interrupted session from blindly repeating the action. It verifies that the artifact still matches its hash and checks recipient suppression again.

```bash
python scripts/link_campaign.py record /path/to/campaign \
  --id opp_ID --token act_TOKEN --status awaiting_moderation \
  --evidence 'Browser receipt saved at evidence/submission-04.json; request number 432'
```

Available action labels: `account_create`, `profile_create`, `profile_update`, `listing_submit`, `listing_update`, `resource_submit`, `editorial_submit`, `community_contribution`, `outreach_send`, `link_reclamation`, and `placement_update`. These labels describe a recorded operation; they do not enable a tool or grant permission to do it.

For `outreach_send` and `link_reclamation`, provide `--recipient` or a verified row recipient. Record explicit authority to send the message. Sending permission may cover an agreed campaign; do not request it again per row when it already applies. Keep account creation, expenditure, and publication within the actual authorized scope.

Use `submitted` for an observed accepted submission, `awaiting_moderation` for explicit review, `live_unverified` for a candidate live URL that still needs verification, and `uncertain` for timeout or ambiguous completion. `record` cannot assign `verified` or `lost`.

## Resume and reconcile

Inspect `in_progress`, `uncertain`, and pending submissions before retrying. Check dashboard state, confirmation receipts, public pages, and sent-message records as appropriate. Do not infer failure from a timeout.

```bash
python scripts/link_campaign.py record /path/to/campaign \
  --id opp_ID --token act_TOKEN --status uncertain \
  --evidence 'Tool timed out after submission; completion is unknown'

python scripts/link_campaign.py record /path/to/campaign \
  --id opp_ID --status awaiting_moderation --reconcile \
  --evidence 'Later dashboard inspection found the existing request; receipt saved'
```

For a different next step after a completed operation, return the row to `queued` with `--reconcile` and evidence of the completed step. For example, confirm account creation, then prepare `profile_create`, then confirm that profile before a separate `listing_submit`. This preserves the completed operation's deduplication barrier. It does not authorize replaying the same operation.

If inspection establishes that the previous operation had no effect and retrying it remains authorized, explicitly add `--no-effect`:

```bash
python scripts/link_campaign.py record /path/to/campaign \
  --id opp_ID --status queued --reconcile --no-effect \
  --evidence 'Dashboard, confirmation history, and public page checked; prior attempt created no submission'
```

Re-prepare after that no-effect reconciliation to create a distinct retry token. The previous operation, payload hash, and history remain intact. `--no-effect` is an explicit statement supported by recorded inspection, not a way to force a retry after successful publication. Reconciliation is also needed before changing an observed or unresolved placement to `blocked`, `skipped`, or `rejected`. While `in_progress`, supply its matching token even when reconciling. Never use reconciliation merely to get around a duplicate or suppression check.

For a qualified row that cannot proceed, use `record --status blocked --reason 'Login required' --evidence 'Observed sign-in wall...'`. Keep the precise missing dependency in the evidence rather than inventing a successful action. For an irrelevant or inappropriate opportunity, record `skipped` and a concrete reason.

## Verify a captured page

Obtain a fresh public page through an actual permitted tool. Capture its final URL, observed HTTP status, timezone-qualified timestamp, and source/receipt reference. Inspect rendered context and visibility separately. A local fixture, private preview, or stale file is not evidence of a current live placement.

```bash
python scripts/link_campaign.py verify /path/to/campaign \
  --id opp_ID --html /path/to/public-page.html \
  --page-url https://publisher.example/resources \
  --captured-at '2026-12-09T12:30:00+05:00' \
  --evidence-source 'Public unauthenticated fetch receipt: evidence/fetch-04.json' \
  --http-status 200 --public
```

`--public` attests that the operator acquired the capture without authentication. It does not make a private page public. `--http-status` records an observed response, not an assumed value. If the tool provides neither status nor a trustworthy capture, record `live_unverified` and preserve the evidence you do have.

Parse actual `<a href>` links and resolve relative URLs against the first applicable `<base href>` or captured page URL. Ignore script/style text, templates, comments, bare text URLs, and empty links. Match the exact normalized target; do not silently accept different paths, tracking redirects, or `www` variants. Follow redirects using external tools and preserve their chain separately; this helper does not verify indirect matches.

A matching public 200 capture gives queue status `verified` and evidence type `static_html_verified`. The record includes matching href, resolved target, anchor text, `rel` tokens, `nofollow`/`ugc`/`sponsored` qualification, HTML robots directives, capture time, and artifact SHA. `meta_noindex_observed` may concern a crawler-specific directive; inspect the recorded name and content. HTTP headers, robots.txt, rendering, crawler access, indexing, and ranking value remain unchecked or unknown. A captured link can be verified even when it is qualified or the page has a noindex directive; do not describe this as ranking credit.

A non-200 match stays `live_unverified`. `no_match` is a separate observation and preserves earlier verification history. Check JavaScript rendering, redirects, transient failures, and source changes before interpreting absence. To mark a previously verified placement lost after confirmed absence on that same page, repeat verification with `--mark-lost`; this requires a supplied 200, 404, or 410 capture. Treat a 403/429/5xx response as unknown availability, not proof of loss. Reports must show the latest observation and its date, even when the historical queue status remains verified.

## Suppress recipients

```bash
python scripts/link_campaign.py suppress /path/to/campaign \
  --recipient editor@publisher.example --reason 'Recipient opted out'
```

Suppression is case-insensitive and checked at preparation and immediately before beginning an action. It also applies to already-prepared actions. It is campaign-local: check the account's wider suppression and sent-message history before preparing outreach, and carry applicable suppressions into this campaign. Do not remove an opt-out just to complete a row. The helper has no unsuppress command.

## Report and validate

```bash
python scripts/link_campaign.py report /path/to/campaign
python scripts/link_campaign.py report /path/to/campaign --csv /path/to/new-report.csv
python scripts/link_campaign.py validate /path/to/campaign
```

Reports separate every queue status and include placement URL, number of attempts, latest verification result, and capture date. CSV output neutralizes cells that could be interpreted as spreadsheet formulas and refuses to overwrite an existing report. `validate` checks schema, identifiers, states, event ordering, and stored artifact hashes. It does not verify the truth of tool evidence or permissions.

## State and evidence

`campaign.json` contains `schema_version: 1`, campaign/site identity, timestamps, sources, opportunities, suppressions, and an ordered event ledger. Each opportunity contains its stable ID, mapped fields, provenance, current status, action attempts, and immutable verification history. `artifacts/` contains copies named by SHA-256. Keep external receipts and rendered screenshots in the campaign's evidence directory and reference them in the ledger.

Use one writer at a time. State and its event ledger are written together atomically, guarded by an exclusive `.campaign.lock`. An interrupted operation cannot partially write the JSON state. A crash after an artifact copy but before the state write can leave an unreferenced artifact; preserve it while investigating. External actions are outside this transaction, which is why `begin` and later reconciliation are required.

## Limits and recovery

Reject malformed URLs, credential-bearing URL userinfo, invalid row structures, conflicting aliases, unknown schema versions, tampered artifacts, duplicate initialization, and unsafe stored artifact paths. Imports fail as a whole with the row number; they do not silently drop malformed opportunities. Inspect and repair a copy of the original input while keeping its provenance.

Files and campaign state have a 25 MiB limit; inputs also have a 100,000-row ceiling. Split larger campaigns into manageable batches and retain a shared deduplication/suppression register outside the helper. These limits are guardrails, not recommended execution volumes.

If the lock remains after a process failure, confirm that no writer is running before removing the stale lock manually. Do not delete a live writer's lock. Removing a stale lock permits local writes only; it does not establish whether an external action completed. Keep `in_progress` and `uncertain` operations blocked from replay until their observed result is reconciled. Keep backups before manual state repair; do not edit IDs, hashes, action histories, or evidence to fabricate a passed validation.

The helper is neither a scheduler nor a browser automation daemon. Automatic follow-up requires an actual configured scheduler with an authorized cadence and the ability to reopen the same campaign state. Do not claim monitoring continues after a session ends unless that capability was actually established.
