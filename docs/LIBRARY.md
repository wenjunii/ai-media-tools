# Searchable tool library and GitHub Pages

Live site: **https://wenjunii.github.io/ai-media-tools/**

The web UI and its downloadable `library.json` are generated from every finished
edition under `public/reports/`, with current quality curation from
`config/quality_reviews.json`. They include complete researched profiles and
the report's screened open-source AI discoveries. Unreviewed collector results
and private research remain in the local discovery catalog and review queue.

## Search and compare

- Search names, creative uses, hardware/software requirements, install commands,
  model/license terms, and older reviews. Words combine; quotes match a phrase.
  Selecting a daily edition limits the dated profile filters and search text to that
  edition's review. Clear the edition to search all preserved reviews again.
- Combine creative-field, platform-mention, software-license, review-depth,
  and daily-edition filters. Platform mentions do not certify platform support.
- **Quality confidence** filters Recommended, Ready to try, Quality unverified and
  Experimental. Ready to try verifies the five checks other than creative results;
  result review remains pending and our own demo can happen later.
  It always uses the current assessment, even with an older edition selected.
  Cards show quality separately from review depth. The profile's **Evidence and
  remaining gaps** lists all six checks, citations, method, date and limitations.
  Experimental entries also show **Why Experimental** with its source. Research
  origin and historical maturity text do not automatically assign that label.
  A detailed guide does not automatically earn a recommendation. See
  [QUALITY_POLICY.md](QUALITY_POLICY.md) for the criteria and retrospective audit.
- **Best match / latest** is the default order. With search text, it prioritizes
  exact tool names, then matches in creative uses and introductions over incidental
  mentions in requirements or other review text. A single review containing all
  search terms ranks above terms spread across different reviews. With no search
  text, it shows the latest detailed reviews. Date and name break ties; stable IDs
  break any remaining tie. Stars and quality labels do not affect relevance.
  You can also sort explicitly by latest detailed review, first appearance or name.
- Typing updates results after a short 150 ms pause; Enter applies a pending
  search immediately. Text composition finishes before a search is scheduled.
  Clearing the query or changing a filter applies immediately and cancels pending
  typing work, so delayed results cannot overwrite the new selection.
- Browsing skips text indexing. Search normalizes the combined text once per tool
  and reuses it across queries. The browser builds a breakdown by review and
  section when a tool matches or a selected edition requires it. Quoted phrases
  retain the spaces between fields.
- Search results show matching sections and the dated review they belong to.
  **Open matching review** opens that exact preserved edition, including same-day
  updates; the ordinary card and Explore tool still use the latest available guide
  or the selected edition. Current-assessment matches are labeled separately.
  When words occur only across multiple reviews or library metadata, the result
  says so rather than attributing them to one guide. A match is a text reference,
  not proof of platform support, installation success or creative quality.
- Open a tool for its introduction, practical uses, demos, installation, first
  project, requirements, licenses/costs, quality assessment, limitations and sources.
- Choose a version in Review history. Profiles disclose their documentation-check
  date. A brief subsequent mention does not replace a complete guide.
- Copy a profile link to return to the tool and chosen review. Search/filter
  settings are also represented in the URL.
- Source and report links accept only parsed HTTP or HTTPS destinations, including
  relative report paths resolved against the page address. Unsupported or invalid
  destinations remain unlinked text. Shortlist and notes downloads use separate
  browser-created file URLs. Use the documented local HTTP preview for local views.
- Select **Save** on a card or profile to build a shortlist. **Saved tools**
  filters the library to that shortlist and works with the other filters.
  Saves persist in the browser on the same site; the local and Pages sites,
  different browsers and different devices keep separate shortlists. Saves
  have no collection-size limit. If browser storage is unavailable, the UI
  keeps the shortlist for the current tab and explains that it will not persist.
- Use **Move saved tools** to transfer all saves between browsers or devices.
  Download the shortlist JSON file, or copy it, then import it in the other
  library. Import merges matching tool IDs with existing saves, skips duplicates,
  and reports tools missing from that library. Update an older library and import
  again to recover missing tools. Invalid files leave existing saves unchanged.
  Transfer files contain only the format/version and tool IDs; importing cannot
  inject profiles, source links or installation instructions into the library.
- **Download research notes** exports all saved tools to Markdown, regardless of
  the current search filters. Each entry uses its latest available detailed guide,
  or latest screened discovery if no complete profile exists. The notes preserve
  edition IDs, documentation-check dates, installation/first-use steps, documented
  hardware/software/platform requirements, software and model terms, costs,
  testing disclosures, limitations and primary-source citations. Unknown values
  and pending research remain labeled. This is useful context for planning a PC
  experiment; it does not install a tool or claim it was tested.
  The current quality assessment is included separately from the dated guide.
- Select **Compare** on 2–4 cards or profiles, then use **Compare tools**.
  The table shows creative uses, hardware, software, platforms, software
  licenses, model terms, commercial-use notes, costs, maturity and review
  evidence, with source links. Missing published requirements stay **Not
  documented**; screened leads show **full profile pending** for unreviewed
  details. Comparison does not treat a platform mention as verified support.
  Each selection retains its dated review when you change filters.
  A separate current-quality row identifies the assessment date and evidence;
  it is not a claim about the quality label at the selected historical date.
- **Copy comparison link** includes the selected tool IDs and review editions
  so it opens the same comparison on another browser. Comparisons are encoded
  in the URL and do not require an account or a remote service. Saved-tool
  lists stay in browser storage and are not included in comparison links.
- Browse preserved editions through Daily reports, or download the cumulative
  library JSON for your own analysis.

Shortlist transfer is manual, not automatic device synchronization. Downloads
and imports run entirely in the browser. The transfer JSON selects tools, while
research notes capture the dated guidance available when exported; neither file
changes published reports. A later import uses the destination library's existing
reviews. Use a comparison link when you need to share specific review editions.

One library entry is kept per stable tool ID. Every published dated review remains
in `versions`; profile completion promotes a screened lead without duplicating it.
Requested same-day updates have separate edition IDs and are labeled “Update 1”,
“Update 2”, and so on. The original report and reviews remain accessible; filters,
profile links and report downloads select the requested revision.
New category labels are included in future reports. Older editions keep their
original bytes. Results load 24 at a time, with no fixed collection size limit.
The initial October 1 edition's 12 guides predate expanded-search tracking.
The UI identifies that fact. New daily editions execute the entire expanded
plan and display field/query counts, raw source/model candidates and source gaps
on their report cards. Library totals represent complete guides and screened
discoveries; raw candidates await eligibility checks and remain local.
Each daily export publishes all eligible profiles and screened leads from that
edition. Later full reviews replace pending status while preserving earlier versions.

## Local use and regeneration

### Weekly review progress

**Weekly evidence review** shows reviewed, awaiting-review and total counts for
every published tool, including Recommended entries and screened leads. It shows
the first scheduled cycle before the start date, then the current Monday-to-Sunday
week. A completed week requires every current record to have a dated, cited source
review in that week. Published-record audits, uncited or future-dated assessments
do not count. Completion can include unresolved evidence gaps and unchanged labels;
it is not a claim that an application was installed, tested or recommended.
Each new Monday includes every current entry again, including newly added tools
and unchanged quality labels. The CLI's `weekly-quality --require-complete` prints
the full-library coverage totals and exits 1 until a weekly review is complete.
It also rejects empty, disabled and not-yet-started cycles as completion claims.

The **Weekly review** filter selects **Awaiting review** or **Reviewed this week**.
It combines with search, quality, evidence, saved-tool and historical-edition
filters. The selected edition keeps its dated guide, while weekly progress uses
the latest bound assessment. Counts describe the whole library. Shared URLs use
`weekly=pending` or `weekly=reviewed` and follow the current week when reopened.

The browser computes coverage from published records using the public schedule's
time zone, normally America/New_York, including daylight-saving changes. Visible
tabs check for a date rollover once a minute; returning to a hidden tab also
refreshes the date. No network request, background source review, new scheduler,
label edit or report rebuild is triggered. Unpublished work is not visible. A
missing/disabled schedule or invalid browser date is shown explicitly.

The portable `weekly_review` object in library JSON contains only public schedule
fields: `enabled`, `starts_on`, `timezone`, and `daily_run_time`. Ignored local clock
and delivery preferences are not exported. Builds remain deterministic and a
fresh clone can verify them without private settings. The CLI can still use its
local time-zone preference, so deliberate private clock overrides can differ from
the public site's review window. See the [weekly runbook](WEEKLY_QUALITY_REVIEW.md)
for the source-review work behind these counts.

### Regenerate and serve

```sh
cd /path/to/ai-media-tools
python3 -m media_scout build-library
python3 -m media_scout verify-public-archive
python3 -m http.server 8766 --bind 127.0.0.1
# Open http://127.0.0.1:8766/site/
```

Leave the terminal running and open the URL in a browser. Ctrl+C stops the
server. If port 8766 already serves this checkout, use its existing `/site/` URL.

`build-library` refreshes `public/index.html`, `public/library.sha256`, `public/library.json`,
`public/assets/`, `public/.nojekyll`, `public/README.md`, and the local `site/`
view. It reads existing public editions and never recollects research, rebuilds
a report, prepares an email, or changes a delivery receipt. It works in a fresh
clone without private evidence, configuration overrides, or GitHub access.
It also reads the public curation registry. Reassessments are bound to the exact
latest published record; a newer or changed record invalidates an older binding.
Current assessments sit outside preserved `versions` in library JSON. Use
`quality-backlog --full` for evidence gaps in existing profiles and leads, and
`audit-existing-quality --date YYYY-MM-DD` only for an intended conservative audit
of published records. Neither command manufactures recommendations or runtime tests.

**Evidence still needed** filters the current assessment by license, creative
results, setup, maintenance, independent use, or dependencies and costs. Option
counts cover the whole library; the result count reflects all selected filters.
The filter combines with search, quality tiers, saved tools and historical editions,
and persists in shareable URLs as `evidence=CHECK`. Clear resets it with the other
filters. An old edition keeps its dated guide while the evidence filter uses the
current assessment. Each tool's derived `evidence_gaps` array uses the same criteria
as the review queue, including independent provenance; a verified status citing
only maintainer evidence cannot satisfy the independent-use requirement.

The CLI queue includes next steps and citations, with optional `--check`, `--tier`
and `--sort oldest` filters. Its default order helps prioritize review work without
changing quality labels. See [queue semantics](QUALITY_POLICY.md#existing-editions-and-ongoing-review).
Use `quality-backlog --follow-up --shortlist` to export the current follow-up
selection for **Move saved tools**. The transfer contains only a format name,
version and sorted tool IDs. Use `--full` instead of `--shortlist` for cited actions.
Full queue items also provide `basis_edition` and `record_sha256` for an exact
latest-record binding. Use `record-quality-reviews --file PATH` to preview a
researched batch, then repeat with `--apply` to save it. The command validates
every supplied row before an atomic registry update, preserving other reviews
and audits. It reports label changes and closed/reopened checks, and rejects stale
bindings or backward assessment dates. Run `build-library` and archive verification
after applying; see the [review batch format](QUALITY_POLICY.md#applying-reviewed-assessments).

Daily `build` prepares a local preview from sealed editions. Daily `export-report`
updates the cumulative public and local library after adding the finished edition.
A fresh checkout retains older public tools even when its private catalog is empty.
The library uses relative URLs and an embedded gzip copy of the complete JSON.
Git stores this page and the SHA-256 digest of the uncompressed JSON. The
standalone download is generated locally and in the Pages artifact. To get
that file on a fresh checkout, use the **Download library JSON** link in
the local page or run `python3 -m media_scout verify-public-archive --write-download`
on the Mac. The command compares the entire decoded payload to the published
records before writing a missing download. An existing file must match exactly.
Without the flag, verification remains read-only.
Browsers with the Compression Streams API can search from local files or GitHub
Pages. Browsers without that API load `library.json` over HTTP using Pages or the
local preview. Daily report links are available when search cannot load. The
complete `library.json` download retains every field and dated review for the PC
demo and other readers.
Browsing without text does not build a full-text index. Text search indexes only
tools eligible for the selected filters and reuses each index within the tab.
Only the current result set is cached: saving, comparing and pagination can reuse
it, while changed filters or saved-only selections trigger a fresh search.
This cache is in memory and stores no persistent search history.
There is no remote search API, database,
analytics tracker, external font service or JavaScript build dependency.

The editable UI source is `media_scout/ui/`; cumulative data logic is in
`media_scout/library.py`. After changes, regenerate the derived library, run
Python tests and `node --test tests/library.test.cjs`, then verify the archive.
The public verifier checks the exact decoded JSON, page template and derived
assets against the finished editions. This allows equivalent gzip output across
platforms. The publication checkpoint verifies the deployed page by exact bytes.

## GitHub Pages deployment

Set the repository's Pages publishing source to **GitHub Actions**. This project
uses the [official custom-workflow approach](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
The destination is a project site at `https://OWNER.github.io/REPOSITORY/`.
For a fork, update `github_sync.repository`, the documented live-site links,
and enable Pages in that repository.

The existing `ci.yml` workflow checks pull requests and main. After a main push:

1. Archive integrity, derived-library consistency and browser checks pass.
   Source changes additionally require Python 3.10/3.13 regression and compilation
   checks and the Windows PC suite. See [CI scope selection](GITHUB_USAGE.md#publication-ci).
2. The Pages job uploads **only `public/`**, using pinned official actions.
3. The `github-pages` environment deploys the static library.
4. The successful main CI run and its successful `deploy-pages` job permit
   `record-sync` and `verify-sync`.
5. The existing daily workflow can then send its report email once.

Use the `github-pages` environment with deployment restricted to protected
branches, including protected main. PRs never deploy. A failed deploy leaves
the prior live site intact and blocks the current publication checkpoint/email.
After repairing setup, rerun the failed main-push workflow; a passing manual
dispatch alone does not replace the required main-push CI record.

No second research scheduler or Pages branch is needed. Each reviewed main sync
publishes the library automatically; private preferences, research, catalogs,
outbox payloads and receipts are excluded from both Git and the Pages artifact.
