# Reducing GitHub usage

Research, scheduling, the local library and email run on the Mac. GitHub remains
a research source, the public source/report archive and the GitHub Pages host.
The full expanded search, protected publication and publish-before-email order
are unchanged. This mode does not add a service, subscription or scheduler.

## Evidence reads

Repository metadata, unpinned READMEs, licenses, releases and commits can save
response bodies and ETags in ignored `state/http-cache/`. A fresh
`304 Not Modified` for the same URL permits reuse of its hash-checked body.
A changed response replaces the cache.

Daily enrichment checks the default-branch commit before reading the README.
The first read for that commit warms an exact-commit cache. Later observations
can reuse it when GitHub confirms the same commit and the cached README has
a matching commit URL, complete bytes and a valid Git blob hash. A new commit
gets its own README request. An unavailable commit lookup leaves the comparison
pending and still allows the ordinary README and release reads. Every selected
repository gets a fresh release check because a release can change at the same
commit. [GitHub README endpoint](https://docs.github.com/en/rest/repos/contents#get-a-repository-readme)

Authenticated 304 responses do not consume GitHub's primary REST rate limit.
They still make network requests and remain subject to other limits.
See [GitHub's conditional-request guidance](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api#use-conditional-requests).
Savings depend on how many responses remain unchanged; the first run warms the
cache and is not expected to have the same benefit as later runs.

During a new collection, serial GitHub repository reads can share a direct HTTPS
connection. This saves repeated TLS handshakes while each read still gets a fresh
response. Search requests, proxy traffic and other source hosts use the standard
HTTPS path. Interrupted or incomplete reads stay visible as source failures,
and the next direct GitHub read starts with a fresh connection.

Search requests and Hugging Face queries always run live, with the same fields,
lanes and pagination. All per-query coverage records remain required.
A failed watchlist read is attempted once per repository in an observation;
other fields record that same failure explicitly. It is tried again in the next
new observation. This does not suppress failures or turn them into empty results.

GitHub's Contents API often includes the complete README or license. The collector
uses that body after validating its byte count and Git blob hash, avoiding a
second raw-file download. Missing, partial or invalid inline content falls back
to the official download URL. Every new profile or screened lead still needs the
complete archived license and an explicit editorial review.

Cache files contain response bodies, URLs, hashes and validators. Request
authentication stays in memory. Cache writes and reuse check response fields,
validators and decoded inline documents for credential-shaped material. A
rejected or unreadable cache entry triggers an ordinary live request. Cache
write failures do not discard a successful live response. Timeouts,
authorization failures, rate limits, 404s and server errors never authorize stale
evidence. The cache can be removed while Scout is idle; it will repopulate.
It is separate from archived evidence and never enters Git or a public report.

## Library page size and search

The HTML library embeds compact JSON instead of repeating the download's
indentation. All tool records, quality evidence and historical reviews remain
available offline; the readable `library.json` and dated reports keep their bytes.
This reduces the generated HTML size, not discovery requests or the number of
published tools. HTTP compression and browser caching affect actual transfer
savings, so compare file sizes separately from network measurements.

Ordinary browsing skips full-text indexing, text search reuses indexes in the
current tab, and unchanged searches reuse their current results when cards are
redrawn. Typing is debounced, with immediate Enter/filter/reset behavior and
support for text composition. No external search service or persistent query
history is introduced.

## Publication CI

Every PR and main push runs `publication-checks`: public archive hashes, complete
derived library consistency and browser regression tests. A local Git diff selects
whether the Python 3.10/3.13 matrix and Windows PC suite are also needed.

| Change | Validation |
| --- | --- |
| Only known generated public files, quality-review data, README or Markdown docs | Publication checks |
| Source, tests, workflows, dependencies, PC files or an unknown path | Publication checks and full platform suites |
| Manual run, unavailable comparison base, empty/unverified diff | Publication checks and full platform suites |

The comparison covers all changed paths, including deletions, both sides of
renames and every commit in a push. A two-commit fetch normally contains the
comparison base for protected merges. If it does not, the full suite runs.
There is no GitHub API call to determine the changed-file list, no path-filtered
workflow that can leave required checks pending, and no change to branch protection.

Report-only publication uses **three runner jobs across PR and main**: PR
publication checks, main publication checks, and Pages deployment. The former
workflow used seven. Skipped platform jobs are visibly skipped, not described as
tests that ran. Source changes retain the full suites plus publication checks.
Local maintenance validation still runs the full regression suite.

New commits cancel superseded runs of the same PR. Main publication runs are
never automatically cancelled by that rule. Every merged main commit still
deploys the verified `public/` tree to Pages. The Pages upload has an explicit
one-day artifact retention period; Git history and the report archive persist.

`record-sync` and `verify-sync` check both the successful exact-main workflow and
its successful `deploy-pages` job. A skipped, missing or failed Pages job blocks
the checkpoint and email, even if the workflow summary is green.

## Measure the effect

For new observations, `discover` prints `request_usage`, also stored in
`research/YYYY-MM-DD/discovery.json`:

- `network_requests`: direct client requests across all collector source hosts;
  redirects can cause additional HTTP exchanges.
- `github_connection_reuses`: direct GitHub repository reads started using an already
  open HTTPS connection.
- `conditional_requests`: repository requests sent with a validated ETag.
- `not_modified`: successful fresh 304 validations, included in network requests.
- `downloaded_bytes`: response body bytes read by the client.
- `inline_documents`: complete document bodies used without a raw-file download.
- `pinned_readme_reuses`: complete exact-commit README reads served from the
  local cache after the current commit check. Each reuse avoids one API request.
- `watchlist_reuses`: repeated failed watchlist reads avoided within the observation.
- `cache_errors`: invalid/unreadable or unwritable cache entries.
- `cache_privacy_skips`: cache writes or cached reads skipped because the
  response or its validator contained credential-shaped text.

These are collector-only counters; supplemental research, later `add-repository`
or `review-license` commands, publication and browser traffic are not included.
Older sealed observations retain the counters available when they were collected.
CI run summaries explain the selected validation path. Compare cold and warm
observations and record their search plans when measuring savings.

Standard GitHub-hosted runner minutes are free for public repositories. This
project's `ubuntu-latest` and `windows-latest` jobs use standard runners.
Artifact/cache storage and API limits are different resources.
See [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions).
Keeping the public repo and GitHub Pages necessarily retains some GitHub use.

## PC demo production

The user selected occasional source sync on October 20, 2026. Installed PC demos
use the local `public/library.json` snapshot, or `run -LibraryFile` with an
explicit local JSON file. Each run archives the selected profile, edition, exact
library bytes/hash and origin, and says that no live freshness check occurred.
Missing or invalid local references stop before inference without a network
fallback. This avoids the former full-library download on each new demo.

Revisions, media verification, packages, creator feedback, status and history
remain local. Explicit setup reuses matching app archives/wheels and previously
reviewed documents only when their source URLs, hashes and runtime lock match
the saved receipt. Initial setup or a damaged/missing cache may still download
reviewed official files. Local demo commands do not trigger Actions.

Keep PC implementation work, tests and commits local between requested syncs.
Batch the reviewed changes through the protected PR flow when source sync is
explicitly requested; preserve exact-commit CI and branch protection. Local Git
history does not require GitHub. Transfer only published library data to the PC,
never private Mac settings or delivery/publication receipts. The Mac's existing
research and publish-before-email requirements remain in force.

## Weekly review

The [weekly quality review](WEEKLY_QUALITY_REVIEW.md) runs on the Mac through the
existing daily chat schedule. Its coverage command reads local published records
and makes no API requests. It counts applicable current-week source reviews and
uses conditional reads for supported GitHub evidence refreshes. Fresh research
still requires source access. Batch reviewed labels with daily publication when
possible; no separate scheduled GitHub Actions workflow is added.
