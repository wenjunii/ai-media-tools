# AI Media Scout

For the Windows PC's separate local demo-production project, see
[`pc_demo/README.md`](pc_demo/README.md) and the shared
[`PROJECT_BRIEF.md`](PROJECT_BRIEF.md). The Mac retains research, scheduling,
library/report publication and email ownership. The tested PC adapter uses
Real-ESRGAN to create a 45-second vertical draft from actual image upscaling.
Check this PC with `./pc_demo/demo.ps1 status`. See the PC guide for setup on a
new machine. Use `preflight` to check local inputs, dependencies and caption fit
before GPU work. It reports blockers without downloading or running the app.
`run` measures the spoken narration before inference and names any lines that
need shortening.
Use `history` to inspect past runs and `revise` to edit narration
and captions using preserved app output and the current media-tool setup.
Use [`./pc_demo/demo.ps1 compare`](pc_demo/README.md#choose-the-details-for-scenes-3-and-6)
to inspect an upscale with a draggable divider and pick a different crop
for the comparison and limitation scenes. Save the storyboard and use
`preview -Storyboard <file>` to return to that exact run, even after creating
a newer draft.
Use `revise -Check` to check a saved run and storyboard before rendering.
Run `./pc_demo/demo.ps1 preview` to see six stills and hear the narration
without repeating inference or encoding a video. Use
[`revise -PreviewDirectory`](pc_demo/README.md#preview-a-storyboard-before-rendering-a-revision)
to render that saved edit after checking its timing and source hashes.
Add `-InputImage "path\to\artwork.png"`
to `run` to use your own PNG/JPEG illustration, with the original preserved.
Use `package` to create an offline review folder with the video, subtitles and
checklist. `check-package` checks the latest export or a copied folder against
its saved hashes. `review -ReviewFile` finds the draft named in your feedback,
even after a newer run. Add `-Check` to preview the match before saving.
After a sync, run [`./pc_demo/demo.ps1 check-library`](pc_demo/README.md#check-the-offline-library)
to verify the embedded snapshot and see its date, tool count and Real-ESRGAN
profile edition. This works offline before app setup. Use `-LibraryFile` with
`check-library`, `preflight` or `run` for a separate local JSON snapshot.
PC development and checks stay local. Batch source sync when requested.
PC demo media and runtimes stay local. Social publishing and daily demo
scheduling are disabled. Explicitly requested PC source-code sync follows
the [protected GitHub workflow](docs/GITHUB_SYNC.md#pc-source-and-documentation-sync).

A daily field guide to open-source AI tools for artists, designers,
filmmakers, musicians, creative coders, immersive-media makers, and game creators.
The scope includes **any digital media or creative workflow**. The user's examples
and configured fields are starting points, not boundaries. The focus remains
**only open-source AI tools**, with concrete creative AI use verified.

The default research schedule is **8:00 AM Eastern**, every day. Reports go to
the authorized recipient in your local settings through the connected Gmail
plugin. Hardware advice covers Mac, Windows, Linux, browser, headset, and cloud
options equally.

Daily order: **generate and verify → sync GitHub → send email**. Finished reports
are published in the [public report archive](public/README.md). Private settings,
raw research, and delivery records remain local.

GitHub usage is reduced without narrowing discovery or removing the public site.
The collector checks the current commit and latest release of each selected
repository. A complete README saved for that exact commit can be reused locally
after its Git blob hash verifies. Other repository reads revalidate with
GitHub, and a failed watchlist read is shared across fields in one observation.
Publication-only updates run
archive and browser checks on both the PR and main, followed by Pages deployment;
source changes still run the full Python and Windows suites.
Pages upload and deployment share an artifact name unique to the workflow run
and attempt, so deployment retries cannot select an earlier attempt's artifact.
When GitHub's commit-filtered lookup cannot find the push, sync checks up to 50
recent runs of the configured CI workflow for the exact commit, branch, and
`push` event. The selected run and its Pages job must both succeed.
After successful deployment, `record-sync` verifies the SHA-256 hashes of the
live library, browser assets and edition files before recording the checkpoint.
Email preparation checks that proof against the current GitHub commit and CI
without downloading the live library again.
See [GitHub usage and safeguards](docs/GITHUB_USAGE.md), including how to inspect
the measured savings. Standard GitHub-hosted runner minutes for this public
repository are [free](https://docs.github.com/en/billing/concepts/product-billing/github-actions);
API limits, transfers and artifact storage are separate concerns.

The same daily automation runs cleanup after successful verification. It removes
old temporary files and bytecode and expires HTTP-cache entries unused for 60 days.
For completed editions at least seven days old it also checks for duplicate
build and verification output, raw metadata copies and rebuildable query indexes.
The retained manifest or sealed queries must prove each copy is redundant.
Outside the checkout, only reproducible Python bytecode in this project's
macOS cache mirror qualifies. Reports, evidence, catalogs, receipts, settings,
other checkouts and PC media stay intact.

Preview cleanup with `python3 -m media_scout cleanup --progress`. The JSON
summary groups eligible files and bytes by kind. Add `--full` to inspect paths
and recovery evidence locally. After successful verification, the scheduled run
uses `python3 -m media_scout cleanup --apply`. It rechecks recovery state,
the sealed archive and the Git index before removal. A pending delivery,
unfinished publication, new seal or newly tracked candidate blocks cleanup.

Cleanup keeps metadata and HTTP-cache files with duplicate JSON keys. Each
candidate must still match the bytes checked during planning. If a file
changes during removal, inspect the private journal
for the reason it was kept. The `by_kind` totals distinguish proposed removals
from actual deletions. See the [cleanup safeguards](docs/CLEANUP.md).

Corrections discovered after an edition is sealed are listed in
[report corrections](docs/REPORT_CORRECTIONS.md), preserving the original archive.

**[Search the live tool library](https://wenjunii.github.io/ai-media-tools/)**.
The same web UI runs locally, with full-text search, filters, detailed profiles,
dated review history, saved tools, and side-by-side comparisons. Save promising
tools to a browser shortlist, or choose 2–4 tools to compare requirements,
platforms, software/model terms, costs and review evidence. Copy the comparison
link to revisit or share those exact dated reviews. Published profiles and
screened discoveries accumulate
without a fixed count limit. An edition with no qualifying discoveries preserves
the existing collection.

Search defaults to **Best match / latest**: names and creative uses rank above
incidental mentions; an empty search shows the latest detailed reviews. Results
identify where they matched. **Open matching review** opens the matching dated
guide when one contains the whole query, including older editions. Words combine
and quoted phrases stay together. You can still
choose date or name ordering. Search relevance does not change quality labels or
use star counts. See [search behavior](docs/LIBRARY.md#search-and-compare).

The library embeds compact data for a lighter page while retaining every dated
review and the readable JSON download. Browsing without a text query skips
full-text indexing. A library-wide search checks the combined text first, then
looks up the matching sections only for tools that passed the search. Selecting
an edition restricts the match to that dated review. The browser reuses the
text and section indexes for later queries. Saving, comparing and showing more
tools reuse the current results. Typing pauses briefly between updates, and
Enter applies the search immediately.
Local files and GitHub Pages use the same behavior, with no search service.

Use **Move saved tools** to transfer a shortlist between your Mac, PC, local
library and GitHub Pages. Download or copy its JSON and import it in the other
browser; matching tools are merged into that browser's existing saves. You can
also download **research notes** in Markdown with the saved tools' dated guides,
installation steps, requirements, software/model terms and sources for planning
your next experiment. Transfers are manual and require no account.

The October 1 initial edition contains **12 detailed profiles**. The later scope
pilot retained additional raw candidates, which are not verified recommendations.
Every newly collected edition now runs the **full expanded plan**, rather than a
pilot subset. Existing reports and delivery receipts remain preserved.

The [October 1 expanded update](public/reports/2026-10-01/updates/r2/report.md)
adds **27 detailed guides and 38 screened discoveries**. The cumulative library
contained **77 tools as of that October 1 update**, including the original 12
guides. Current totals are shown in the live library; pending discoveries remain
clearly labeled until their complete profiles are finished.

## Quality confidence

Every library tool shows one of four quality tiers, separately from profile depth:

- **Recommended:** all six evidence checks verified, including creative results.
- **Ready to try:** licensing, reproducible setup, substantive maintenance,
  independent use and dependencies verified; creative-result review still pending.
- **Quality unverified:** the evidence is incomplete.
- **Experimental:** cited evidence identifies the assessed software or workflow
  as a prototype, unstable or unfinished.

Our own demo or video is not required for either of the first two tiers. Existing
outputs can support result review; demo production can happen later. Ready to try
does not certify output quality, and a known failed result cannot use that tier.
Stars help discovery; neither popularity nor a detailed guide proves quality.
All eligible tools remain searchable, including emerging projects with few stars.

The [October 13, 2026 evidence review](docs/QUALITY_REVIEW_2026-10-13.md) refreshed
source snapshots for all **550 tools** and updated **50 scoped assessments**,
including all 30 previous Experimental labels. It closed **26 individual evidence
gaps**. At that review, the library had **3 Recommended, 4 Ready to try, 512 Quality
unverified and 31 Experimental** tools. Current totals appear in the live library
and continue to change as daily discoveries and evidence reviews are published.

Depth Anything V2 Small relative-depth guidance, Whisper human-reviewed draft
English transcription and SAM 2.1 corrected masks are Recommended for their
stated workflows. BiRefNet general masks and rembg with that model remain Ready
to try after the November 9 source review; their specific output reviews remain
pending. The [November 9 weekly review](docs/QUALITY_REVIEW_2026-11-09.md)
rechecks all 1,990 entries present at the start of that cycle.
The October 13 ComfyUI/SDXL assessment is historical: the latest ComfyUI
record assesses a different H3/ProRes workflow and is Quality unverified.
Chatterbox Turbo is now Quality unverified because its current README declares
the research archive retired, unsupported and no longer maintained.
Recommendations use reviewed evaluations and independent
integrations; no app was installed or run by AI Media Scout. Detailed citations,
version limits and remaining work appear in each assessment and the review note.
The other entries retain their evidence gaps; source collection alone does not
change a label. Original reports and sent receipts stay unchanged.

Research origin and old maturity descriptions no longer assign Experimental.
Each Experimental assessment displays **Why Experimental** with a cited reason.
3D AR Studio is Quality unverified because its evidence is incomplete. A missing
demo or an optional experimental port does not establish that a whole app is
experimental. See the [review scope and limitations](docs/QUALITY_POLICY.md#existing-editions-and-ongoing-review).

Use **Quality confidence** and **Evidence still needed** to filter the web library,
then open **Evidence and remaining gaps** in a profile for the rationale. Evidence
filters show whole-library counts and can be shared in the page URL, including
with search, saved tools and edition filters. Current quality also appears in
comparisons and exported research notes, separately from dated guides.

Use the review queue to find cited gaps, failed checks and next steps for each workflow.

```sh
python3 -m media_scout quality-backlog
python3 -m media_scout quality-backlog --full
python3 -m media_scout quality-backlog --full --check independent_use --tier unverified
python3 -m media_scout quality-backlog --full --sort oldest
python3 -m media_scout quality-backlog --follow-up --full
python3 -m media_scout quality-backlog --follow-up --shortlist > state/review-shortlist.json
```

Use `--follow-up` to find full profiles rated Quality unverified with verified
license and independent use, at least documented setup, maintenance and
dependencies, and no failed checks. The latest record must have a source review.
The selection follows the current evidence as the library grows. To browse it,
import the JSON file through **Move saved tools**. Import merges IDs with your
existing saves. Neither the filter nor the export changes any quality label.

Default review order puts documented failures first, then creative-result reviews,
other full-profile evidence gaps, unfinished profiles and experimental reassessments.
Within each group, fewer remaining checks come first. For equal gaps, the queue
prioritizes follow-up candidates, then older assessments.
This orders research work; labels still require an explicit cited review. Independent
use remains a gap until independent provenance is verified. No tool limit or own-demo
requirement is added. New reports must include a structured quality assessment.
See [quality policy and format](docs/QUALITY_POLICY.md).

The existing 8:00 AM Eastern daily automation also starts a **whole-library
quality review every Monday**, beginning October 26, 2026. It includes all four
tiers, full profiles and screened discoveries across every platform and source
host, including newly added tools. Every cycle rechecks all six evidence criteria
for the entire current library. Work continues through the full pending list;
finishing the daily edition or a review batch does not finish the weekly review.
If an access or execution limit interrupts the work, the exact unfinished count
is reported and subsequent daily runs resume it automatically. Fresh evidence can
upgrade or downgrade a label. Missing evidence stays explicit, and our own demo
is not required.

```sh
python3 -m media_scout weekly-quality
python3 -m media_scout weekly-quality --full
# Before declaring the whole weekly review complete:
python3 -m media_scout weekly-quality --require-complete
```

This read-only queue includes Recommended tools and makes no GitHub requests.
`--require-complete` keeps the coverage JSON and exits **0 only for a complete
weekly review**. Pending entries, an empty library, a disabled schedule or a
future first cycle exit **1**. Combine it with `--full` to see every pending tool.
Every Monday makes prior-week reviews due again, including unchanged labels.
Current, cited source reviews already completed this week count toward coverage.
Dates and coverage do not certify quality or hands-on testing. Label changes
still use explicit reviewed assessments, then the existing local/Pages publication
flow. See the [weekly review runbook](docs/WEEKLY_QUALITY_REVIEW.md). There is no
additional scheduler or automatic weekly email.

The local library and GitHub Pages show **Weekly evidence review** progress:
reviewed this week, awaiting review and the total across every tier and screened
lead. Use the **Weekly review** filter to browse either set alongside search,
saved tools and other filters. Progress uses the public schedule's time zone and
updates at the next Monday even in an open tab, without network requests. It
reflects published evidence; unpublished work and future-dated or uncited reviews
never imply completed coverage. Review completion does not automatically change
quality labels. The panel also identifies a scheduled first cycle or disabled
schedule. See [library review progress](docs/LIBRARY.md#weekly-review-progress).

Apply researched label updates with a reviewed batch rather than editing the
whole registry. `quality-backlog --full` now includes the exact record hash and
edition needed for each binding. Prepare complete cited assessments using the
[batch format](docs/QUALITY_POLICY.md#applying-reviewed-assessments), then preview:

```sh
python3 -m media_scout record-quality-reviews --file state/quality_research/YYYY-MM-DD/reviews.json
# After reviewing the proposed labels and evidence changes:
python3 -m media_scout record-quality-reviews --file state/quality_research/YYYY-MM-DD/reviews.json --apply
python3 -m media_scout build-library
python3 -m media_scout verify-public-archive
```

The default preview writes nothing. It shows before/after tier totals, individual
label changes, and closed or reopened evidence checks. Applying rejects unknown
tools, stale record bindings, backward assessment dates and unsupported labels
before saving the batch atomically. Repeating an identical batch is a no-op;
other assessments and record audits are preserved. The command validates the
supplied review structure; the research agent still checks the actual sources.
Publish the refreshed library through the [protected GitHub flow](docs/GITHUB_SYNC.md).

## What an edition contains

Every featured tool includes an introduction, useful creative workflows, demos,
where to download it, installation and first-use steps, documented hardware and
software requirements, platform support, license/model-weight terms, costs,
maturity, limitations, and primary-source citations. The first edition establishes
a baseline. Later editions prioritize newly discovered projects and meaningful
updates to previously featured tools; unchanged tools stay in the library.

Each edition reports findings across 30 starter fields plus any newly added
fields. There is no fixed daily profile limit. The original examples below are
part of the expanded scope:

| Field | Examples |
| --- | --- |
| Images and design | generation, editing, inpainting, compositing |
| Video and animation | film workflows, video generation, motion |
| Audio, music, voice | composition, sound design, speech |
| 3D | reconstruction, textures, meshes, assets |
| Web | browser inference, WebGPU, media applications |
| WebXR, VR, AR | spatial interfaces, headset experiences |
| Computational art | creative coding, shaders, generative systems |
| Interactive and immersive | live video, installations, performance |
| Fabrication | generative CAD and 3D printing |
| Gaming | Blender automation and asset-production pipelines |

Additional starter fields include motion capture, avatars, VFX, spatial audio,
neural rendering, typography, publishing, storytelling, photography, visualization,
kinetic installations, stage media, fashion, accessibility, mobile creation,
learning, and preservation. See [`docs/SEARCH_SCOPE.md`](docs/SEARCH_SCOPE.md)
for adaptive search plans, projects beyond GitHub, and the review queue.

## How it works

The **Python collector** searches every GitHub term in recent-activity,
newly-created, and established-project lanes across all fields, checks a tool
watchlist, and scans recent
Hugging Face model updates. It archives responses, READMEs, release information,
source fingerprints, and collection failures. Search results are bounded samples,
not an exhaustive inventory. Star counts help shortlist candidates; they do not
establish creative quality.

Update detection distinguishes observed changes from **comparison pending**.
A fresh collection has not repeated the full license review yet, so a different
fingerprint alone does not establish an update. Published releases and changed
commits remain review signals; draft releases are ignored in both collection
paths. Failed source reads and incomplete comparisons stay pending. Before a
previously featured tool appears in a later daily report, complete the comparison
and confirm a useful creative change. Rechecking the same license, or adding
license evidence missing from an old pilot profile, is not itself a tool update.

GitHub searches now use up to 100 results per page and two pages per query,
without a minimum-star filter. The default plan has **63 terms × 3 lanes = 189
repository queries**. Recent activity and creation searches sort by updates;
the established-project lane has no age filter. The research agent can add
queries, categories, model tasks and deeper pagination each day. Hugging Face
searches cover 13 model tasks with up to 50 leads per task. Requests select the
model-card metadata, timestamps, tags and revision needed for review. Omitting
file inventories reduces the chance of hitting the source response size limit.
Collected metadata is retained for subsequent review, including earlier pilot
discoveries.
`plan` previews the full plan without collecting sources; `verify-search` checks
that every planned GitHub query and model task was attempted. Missing attempts
block new report builds. Connection drops and incomplete HTTP bodies become
explicit source failures. For an unsealed edition, `retry-search --progress`
can revisit failed or partial GitHub searches and failed Hugging Face tasks
using the saved query and limits. Each follow-up has a separate receipt and
SHA-256 checks for its archived responses. Repository candidates join the
review backlog, and returned model cards stay in the retry evidence folder.
Use the original coverage and the supplemental counts to disclose failures
and bounded results.
Reports publish query-level gaps and counts of candidate source warnings. The
local observation retains project-level errors. Reports and the library
distinguish raw candidates, screened discoveries and complete profiles.

Daily plan files must contain a JSON object, with lists for added categories,
queries and model tasks. Missing files or malformed entries fail with a clear
JSON error before source collection. Re-running `discover` preserves the original
observation. If you supply `--plan` again, its effective plan must match the
archived plan, using that day's archived defaults. A changed plan is rejected;
save the new scope for the next edition. Omit `--plan` to resume older observations
that have no archived expanded plan. See the [plan format](docs/SEARCH_SCOPE.md).

The **Codex research agent** supplements discovery with broad live web searches,
checks official documentation, model cards and complete software licenses, and writes structured
profiles. This is an agent-assisted workflow: the collector itself does not
invent installation instructions or call an additional LLM API. Profiles must cite
their sources, and unsupported facts remain unknown. Each new edition records
research or explicit gaps for GitLab, Codeberg, SourceHut, package registries,
creative plugin ecosystems, project sites, released research code and
international projects. These source groups are starting points too.
`review-backlog` exposes all retained candidates without a full profile, with
screened leads first; the automatic evidence shortlist is never a profile quota.

The **report builder** validates the profiles, produces HTML/Markdown/JSON,
seals artifacts with SHA-256 hashes, and updates a searchable static archive.
Unknown evidence checks may have no citation; new Markdown renders those lines
without an empty citation separator. Previously sealed editions retain their
exact bytes, including historical whitespace, under the archive integrity checks.
GitHub star counts appear only on GitHub-hosted profiles; projects collected
from other hosts retain their own primary-source links without a GitHub metric.
The research agent exports the finished edition to `public/`, synchronizes code,
documentation and reports through a protected GitHub pull request, and checks
CI on the merged main commit. A verified sync checkpoint is required for email.
That main CI run also deploys the verified `public/` library to GitHub Pages.
The **Gmail plugin** then sends the complete edition. A persistent reservation and
receipt block duplicate automatic sends, including after an interrupted run.
There is no 12-tool cap. Detailed profiles remain fully cited; additional projects
screened for open-source licensing and creative AI use can appear in a labeled
appendix and persistent review queue. Large editions attach the complete HTML
and Markdown with a short inline email summary.

The daily Codex automation uses the workflow in
[`docs/DAILY_WORKFLOW.md`](docs/DAILY_WORKFLOW.md). For local scheduled work the
computer must be awake and the desktop app running; network and Gmail access must
be available. The 8:00 AM schedule is the research start time, so email follows
when research and validation finish. [Official scheduled-task documentation](https://learn.chatgpt.com/docs/automations?surface=app).

Choose the research model and reasoning effort in the existing Codex chat.
The Python commands cover collection and verification. They do not choose a
chat model or establish which model ran a particular edition.

## Run and inspect

Python **3.10+** is sufficient on macOS/Linux. The project has no third-party
runtime dependencies. GitHub authentication from an existing `gh` login is used
in memory, or supply `GITHUB_TOKEN`/`GH_TOKEN` through your environment. No token
is written into reports. Unauthenticated GitHub access has lower rate limits;
source failures remain visible in the edition. Delivery needs the connected
Gmail plugin in the Codex chat.

The collector's disposable response cache lives in ignored `state/http-cache/`.
Mutable responses require a fresh GitHub `304 Not Modified` for the same URL.
For a README pinned to a commit, Scout first checks the default branch on GitHub.
It can reuse the saved bytes when the commit, URL, file size and Git blob hash
match. The `pinned_readme_reuses` counter tracks these reads. Search queries
always run live, and network failures never justify using stale evidence.
`discover` reuses a direct HTTPS connection across serial GitHub repository
reads when the server keeps it open. Search requests, proxy traffic and other
source hosts use the standard HTTPS path.
`discover --progress` prints counts for queries, watchlist checks, model tasks and
repository evidence to stderr as they finish. The final JSON on stdout includes
`request_usage` counters, also saved in the local observation.

Scout masks recognized credentials in collected text, including labeled English
and Chinese download codes and demo passwords. It drops the whole query from
recognized signed links. For each affected README or release body, Scout records
the original SHA-256 digest and replacement count in `readme_redaction` or
`latest_release.notes_redaction`. It screens the full release body before keeping
the first 16,000 characters. Cache checks include decoded GitHub documents.
`cache_privacy_skips` counts rejected cache reads and writes.

Review independent snapshots before saving them. `add-project` rejects flagged
metadata, documentation and licenses without editing the supplied files.
Use a complete, clean official license and stable public links. The report
builder also checks new editorials before writing an edition.

Publication also requires Git, the GitHub CLI (`gh`), and write access to the
configured repository. For your own fork, update `github_sync.repository` in
`config/scout.json`. See [GitHub publication instructions](docs/GITHUB_SYNC.md).

Clone the project and create your private settings file:

```sh
git clone https://github.com/wenjunii/ai-media-tools.git
cd ai-media-tools
cp config/scout.local.json.example config/scout.local.json
```

Edit `config/scout.local.json` to set your authorized email recipient. It can
also override the time zone, research time, and hardware preference. Keep tokens
and passwords out of this file; credentials come from the environment or the
connected app. This file is ignored by Git, and the public defaults have no
email recipient.

Settings are validated when a command starts. Use a valid IANA time-zone name
such as `America/New_York`, a 24-hour `HH:MM` research time, and a valid recipient
address. Invalid settings produce a clear JSON error and exit without continuing.
The `github_sync.required_before_email` option must be a JSON boolean.

Ask Codex to schedule the workflow in this checkout with your approved recipient
and preferred time. The schedule and Gmail connection belong to your local
Codex app; cloning the repository does not create them. Configure the recipient
before building an edition intended for email, because a sealed edition keeps
its original delivery settings.

From the project root:

```sh
python3 -m media_scout doctor
python3 -m media_scout status
python3 -m media_scout plan
python3 -m media_scout review-backlog
python3 -m media_scout discover --progress
# Optional: discover --plan research/YYYY-MM-DD/search-plan.json
python3 -m media_scout verify-search
# For failed or partial searches, run retry-search --progress before sealing.
# The research agent now writes research/YYYY-MM-DD/editorial.json.
python3 -m media_scout build --editorial research/YYYY-MM-DD/editorial.json
python3 -m media_scout verify --date YYYY-MM-DD
python3 -m media_scout export-report --date YYYY-MM-DD
python3 -m media_scout verify-public-archive
# Stage the reviewed public files and any approved source changes.
python3 -m media_scout audit-publication --progress
git diff --cached --check
# Follow docs/GITHUB_SYNC.md through protected merge, main CI and Pages deployment.
python3 -m media_scout record-sync --date YYYY-MM-DD --progress
python3 -m media_scout verify-sync --date YYYY-MM-DD --progress
python3 -m media_scout verify --date YYYY-MM-DD --progress
python3 -m media_scout prepare-email --date YYYY-MM-DD
# Send the returned outbox JSON once with the connected Gmail send_email tool.
python3 -m media_scout record-delivery --date YYYY-MM-DD --message-id GMAIL_ID
```

The date defaults to today in the configured time zone. `discover` resumes an existing
daily observation. `build` resumes the same sealed edition. Neither command
silently refreshes a completed report. `prepare-email` only creates a send
reservation and MIME payload; it does not send mail. Never call it as a casual
preview. It blocks before reservation when GitHub sync, CI or the live Pages
proof is missing, failed or stale. `status`, `verify`, `verify-public-archive`, and
`verify-sync` are read-only checks. `verify-sync` checks the actual commit, CI
run ID and attempt number against the saved Pages proof. After a successful
deployment rerun, use `record-sync` to verify the live files again and refresh
the existing edition's checkpoint. The same applies to a checkpoint missing
`ci_run_attempt`. Preserve the sealed report and any existing delivery receipt.
`verify-public-archive` checks the published files without private research,
delivery settings, or GitHub access, so it also works in a fresh clone.

The optional `--progress` flag on `status`, `cleanup`, `verify`, `audit-publication`,
`record-sync` and `verify-sync` prints phase counts to stderr, leaving stdout
available for the final JSON. Both sync commands check the sealed files twice to catch
changes during verification. Only `record-sync` downloads live Pages files.
Wait for the command to exit successfully before using its result.

For example, `python3 -m media_scout status --progress` shows the public archive
check and a separate file count for each sealed edition. For 1,000 files or more,
four workers read the files in bounded groups. Each pass hashes every file again
and reports errors in manifest order. Small reports use one reader.

`status` now shows every original and updated edition for the requested date,
including prepared, built and exported state, full-guide counts, screened-lead
counts and available search coverage. Its top-level counts describe the original
edition by default; `latest_completed_edition` identifies the newest built or
exported revision. `library` gives the verified, deduplicated totals from all
finished public editions, separating full guides from pending discoveries.
For October 1, these totals are 77 tools: 39 full guides and 38 screened leads.

```sh
python3 -m media_scout status --date YYYY-MM-DD
# Inspect an existing first update without preparing or rebuilding it:
python3 -m media_scout status --date YYYY-MM-DD --revision 2
```

Status verifies local seals, update identities, matching local/public report bytes
and the public library. A fresh clone can inspect published revisions without
private research; `built: false` means no local seal, while `exported: true` means
the verified public files exist. A prepared, unfinished revision is not counted
as the latest completed edition. The default status retains the original email
receipt; revision-specific status does not imply a separate send. Its publication
checkpoint is a saved record, and `publication_remote_checked` is always false.
Use `verify-sync` to check the actual GitHub commit and CI. Inspection never
collects sources, writes artifacts, reserves email or contacts GitHub.

An explicitly requested same-day update can add a separately sealed edition
without replacing the original report or resetting its email receipt. Use
`prepare-update`, the research commands with `--revision 2`, and `export-update`;
see [the update workflow](docs/REPORT_UPDATES.md). Both editions enter the searchable
library with distinct filters, review history and report links. Updates follow
the same expanded search, license review and protected GitHub publication checks.

Supplementary repositories found on the web can be archived before sealing:

```sh
python3 -m media_scout add-repository OWNER/REPO --categories video interactive
```

For every new full profile or screened lead, read its complete LICENSE and any
extra terms, then archive the review with `review-license OWNER/REPO --spdx ID
--note 'A substantive account of the reviewed terms'`. GitHub's recognized SPDX
label alone does not fulfill this requirement. Cite the archived license URL.
An open-source claim in a README is not enough.
Non-commercial source licenses cannot be relabeled as open source.
The recognized software-license list includes
[EUPL-1.2](https://opensource.org/license/EUPL-1.2). Its OSI approval does not
replace the full project-specific license review or establish rights to separate
models, assets or services.

## Library and files

The [GitHub Pages library](https://wenjunii.github.io/ai-media-tools/) lets anyone
search the collection. Search covers introductions, creative uses, requirements,
installation commands, licenses, and earlier reviews. Combine creative-field,
platform-mention, software-license, review-depth, and daily-edition filters.
Open a tool to read its full guide, choose a dated review, or copy a profile link.
The Daily reports view provides HTML, Markdown, and JSON editions.
New editions also show executed-search counts, raw source/model candidates,
review counts and collection gaps. The initial edition predates this tracking;
the web UI labels it accordingly instead of claiming expanded research was done.

The library deduplicates tools by ID while keeping every published profile and
screened discovery. A completed guide remains available when a later edition
mentions the tool briefly. Pending profiles stay clearly labeled. New creative
fields are retained and results load in batches. The browser page embeds
compressed data for offline search. [Download the full JSON](https://wenjunii.github.io/ai-media-tools/library.json)
from Pages, or open `public/index.html` locally and select **Download library JSON**.
On a fresh Mac checkout, `python3 -m media_scout verify-public-archive --write-download`
restores the same file after verifying every edition. No network access is needed.
See [library and Pages instructions](docs/LIBRARY.md).

Refresh the derived library from the finished public reports without collecting,
rebuilding, or sending a daily report:

```sh
python3 -m media_scout build-library
python3 -m media_scout verify-public-archive
```

Daily `export-report` refreshes it automatically. A fresh clone can rebuild the
complete public library without private research or email settings.
Open `site/index.html` for the local web UI, or serve the checkout locally:

```sh
cd /path/to/ai-media-tools
python3 -m http.server 8766 --bind 127.0.0.1
# http://127.0.0.1:8766/site/
```

Keep that terminal running. Stop it with Ctrl+C. If the library is already
running, open the URL instead of starting another server. A fresh clone needs
`build-library` once to create `site/` from its public editions.

| Path | Purpose |
| --- | --- |
| `config/scout.json` | public defaults, fields, discovery queries |
| `config/scout.local.json.example` | template for private delivery preferences |
| `config/scout.local.json` | ignored local recipient, time zone, time, hardware preference |
| `research/YYYY-MM-DD/discovery.json` | candidates and exact source coverage |
| `research/YYYY-MM-DD/evidence/` | archived primary-source material |
| `research/YYYY-MM-DD/editorial.json` | researched, cited tool profiles |
| `reports/YYYY-MM-DD/report.html` | complete readable edition and email body |
| `reports/YYYY-MM-DD/report.md` | portable text edition |
| `reports/YYYY-MM-DD/report.json` | structured profiles |
| `reports/YYYY-MM-DD/manifest.json` | immutable artifact hashes |
| `public/reports/YYYY-MM-DD/` | published finished editions and recipient-free hashes |
| `public/README.md` | browsable daily report list on GitHub |
| `public/index.html` | public searchable library with embedded gzip data |
| `public/library.sha256` | checksum of the complete JSON embedded in the search page |
| `public/library.json` | generated JSON download for local use and Pages, ignored by Git |
| `public/assets/` | dependency-free library styles and browser search |
| `site/index.html` | filterable local library and report archive |
| `state/catalog.json` | previous profiles and update tracking |
| `state/discovery_catalog.json` | collected source candidates across days |
| `state/review_queue.json` | screened discoveries awaiting complete profiles |
| `state/deliveries/YYYY-MM-DD.json` | Gmail message ID and delivery state |
| `state/publications/YYYY-MM-DD.json` | ignored verified GitHub sync checkpoint |
| `state/publication_history/YYYY-MM-DD/` | ignored copies of prior checkpoints when the commit, workflow run or attempt changes |

Private settings, raw research, original reports, and operational state are ignored by Git. Keep or
back up these folders to retain history and delivery safeguards. Changing a
time in the JSON does not change an existing Codex schedule; update the existing
automation through the app and keep the config consistent.

## Verification

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q media_scout tests
python3 -m media_scout verify-public-archive
node --test tests/library.test.cjs
```

Regression checks cover integrity, missing citations/coverage, license conflicts,
HTML escaping, safe links, cross-host credential handling, unchanged profiles,
and duplicate or uncertain email delivery. A successful Gmail message ID records
acceptance by Gmail; it does not independently prove inbox placement.
Update-detection checks cover fresh license reviews, legacy fingerprints,
changed README/license text, commit and release signals, ignored drafts,
failed source reads and recovery, and blocked repeat profiles while a comparison
is pending. Existing fingerprint formats and sealed editions are preserved.
Library checks cover shortlist transfer, merge/deduplication, malformed imports,
missing tools, and research-note exports with dated evidence and pending details.
Browser source/report links accept only parsed HTTP or HTTPS URLs, including
relative report paths resolved against the page address. Tests reject executable
schemes disguised with mixed case or control characters, and URL mocks match
actual hostnames. Browser-generated download URLs use a separate local path.
See [library link handling](docs/LIBRARY.md#search-and-compare). CodeQL findings
are confirmed resolved by a new scan after publication, rather than dismissed
based only on local regression checks.
Checks also cover pagination, partial source failures, zero-star candidates,
new daily fields, external-project evidence, creative AI eligibility, editions
above 12 profiles, and complete large-report attachments.
Expanded-search checks cover all three lanes, omitted queries/model tasks,
altered plan identities, deeper-page overrides, source-gap disclosure,
historical pilot candidates, archived license evidence and web ecosystem coverage.
Plan validation and resume checks cover malformed input, missing plan files,
changed daily plans, archived-default consistency, and preservation of observations
and catalogs when a resume is rejected.
Publication checks cover report byte integrity, private-data screening, actual
Git commit agreement, delayed CI indexing, current main CI, stale checkpoints,
and blocking email before reservation when publication is incomplete.
The `sk-` credential check looks for the start of a token so ordinary source
links with names such as `multi-task` can be exported with their sealed bytes.
The public archive check validates each edition's files, hashes, dates, counts,
publication metadata, report list, and library links. It also reconstructs the
cumulative library and checks its complete data, HTML and browser assets.
CI runs this check alongside the regression suite on Python 3.10 and 3.13 and
the browser search checks using the runner's Node.js. Node is only needed for
those development tests; the library requires no backend or JavaScript build step.

Before a commit, `audit-publication` scans the entire Git index in batches. It
compares every staged file under `public/` with the verified archive. This catches
an old browser script paired with a new page, missing files, and accidental
extras. It also blocks changes to previously committed editions, even if their
metadata changes to match. Publish new findings in a new dated edition or an
explicitly requested, separately sealed update.

The audit reports `public_files_checked` separately from the total number of
tracked files. If files are missing, unexpected or different, inspect
`git diff --cached -- public/` and `git diff -- public/` before staging corrections.
Check `large_files` in the audit output to see how much room each large file has
left before it reaches [GitHub's file size limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github#file-size-limits).
The audit warns above 50 MiB and blocks files over 100 MiB. Git stores the
search page and checksum. The audit also checks the full decoded JSON. Pages
recreates the download and the Mac checks its live bytes before delivery.

For code or documentation maintenance, run these checks, stage the reviewed
changes explicitly, and run `python3 -m media_scout audit-publication`. Follow the
protected PR and exact-commit CI steps in [the sync guide](docs/GITHUB_SYNC.md),
then refresh `record-sync` and check `verify-sync` for the existing edition. Keep
completed reports, research, delivery receipts, private settings, and the existing
schedule intact. Maintenance does not require discovery, rebuilding or exporting
a report, or preparing or sending email. Updating the sync checkpoint preserves
its previous bytes in the local publication history. When deliberately changing
the library UI or its data format, run `build-library` to update the derived
files before staging; the dated report files remain immutable.

## License

AI Media Scout is licensed under the [MIT License](LICENSE).
