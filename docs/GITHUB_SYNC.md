# GitHub publication before daily email

The daily order is **build and verify the report → synchronize GitHub → send email**.
The user authorizes public code, documentation, and finished daily reports. The
destination is `github_sync.repository` and `github_sync.branch` in
`config/scout.json`. Use the existing repository and chat schedule.

## Public exports and local records

`export-report` copies the sealed HTML, Markdown, and JSON report byte for byte to
`public/reports/YYYY-MM-DD/`. Its `publication.json` contains the date, counts,
seal time, and report hashes, with no recipient or delivery state. Public reports
are immutable. The command also updates `public/index.html` and `public/README.md`.
The latter provides a browsable list of Markdown editions on GitHub. HTML can be
downloaded and opened locally. Main CI publishes the searchable library to GitHub
Pages after verification; see `LIBRARY.md`.

Git stores the complete library inside `public/index.html` and its JSON checksum
in `public/library.sha256`. Leave the generated `public/library.json` ignored.
The publication check independently derives the JSON from the reports and
curation registry and compares it to the decoded page and checksum. A fresh
checkout may omit the download. A conflicting local copy blocks verification.
The deployment job runs `python3 -m media_scout verify-public-archive --write-download`
before uploading `public/`. This command only restores a missing file. The Mac
checks the live JSON, checksum and search page when recording the checkpoint.

The original `reports/`, raw `research/`, local `site/`, private configuration,
catalogs, outbox payloads, and delivery/sync receipts remain ignored. The public
index uses report links relative to `public/`. When importing older local history,
export its verified editions before publishing an index that links to them.

`python3 -m media_scout verify-public-archive` checks every published edition's
files, hashes, dates, profile/lead counts, and publication metadata, then checks
the report list and the public library's report links. It is read-only and needs
no private evidence or GitHub access. CI runs it for every PR and main push.
It also checks that the full cumulative library data, HTML, and browser assets
match all finished public editions and the current UI source. Unexpected files
in the public directory or its assets folder block verification.

The [usage policy](GITHUB_USAGE.md) keeps archive and browser validation on every
PR/main commit while running the full Python matrix and Windows suite for source
changes or an uncertain diff. Publication-only changes visibly skip those extra
platform jobs. Main still requires successful validation and Pages deployment.

## Publish through the protected branch

1. Inspect the report's status and preserve any sealed edition. Reconcile a
   reserved or uncertain email with confirmed Sent mail before further email work.
   An already-sent report must never be sent again. Check the current Git branch,
   working tree, configured destination, and any pending publication PR.
   Date-wide `status` includes separately sealed updates and cumulative library
   counts. It verifies saved artifacts, but the stored checkpoint is not a fresh
   GitHub check; use `verify-sync` after publication to verify the remote commit
   and exact-commit CI.
2. Export the finished report:

   ```sh
   python3 -m media_scout export-report --date YYYY-MM-DD
   ```

3. Start from current main, or resume the existing publication branch/PR. Use a
   branch such as `codex/report-YYYY-MM-DD` for a new edition. Preserve unrelated
   changes. Include public exports and only reviewed, authorized source/doc changes;
   stage those paths explicitly. Never force-add ignored research or state.

   ```sh
   git add public
   python3 -m media_scout audit-publication --progress
   git diff --cached --check
   ```

   The audit checks the entire Git index for private operational paths, the local
   recipient/project path, known access-token patterns, and private-key material.
   It reads staged files in batches and checks the complete set of paths and
   bytes under `public/` against the verified archive. This includes the page,
   JSON checksum, browser scripts, styles, README, `.nojekyll`, every report and update,
   and each `publication.json`. Existing dated exports must keep their committed
   contents and file modes. If the index changes during the audit, review the
   staged files and run the audit again. On success, `public_files_checked`
   counts tracked public files, including every edition manifest. A mismatch
   reports counts of missing, unexpected and different files without printing
   the unexpected paths. Compare `git diff --cached -- public/` with
   `git diff -- public/` and stage only the intended corrections.

   The `large_files` list shows `path`, `size_bytes` and `bytes_until_limit` for
   staged files over 50 MiB. These warnings allow publication. Files over
   [GitHub's 100 MiB limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github#file-size-limits)
   block the audit before push. Preserve sealed reports when addressing a warning.

   Review the staged diff as well. Use the checkout's GitHub noreply commit email.
   Dated Markdown exports retain their sealed bytes, including historical or
   Markdown-significant trailing spaces. Their Git attributes exempt only
   end-of-line whitespace styling; archive hashes and the publication audit still
   verify every byte. Source files and other publication checks remain strict.
4. Commit and push the publication branch. Open a PR to the configured main branch,
   using a file for the multiline PR body. Describe the final edition and relevant
   validation. Attach every created PR with the Codex `attach_artifact` tool, even
   when the PR was created by `gh`. Reuse a matching open PR instead of creating a
   duplicate after an interruption. If the exact export is already on main, skip
   creating a no-change commit/PR and continue to verification.
5. Check that the PR head matches the pushed commit and wait for its CI to pass.
   Merge normally with `gh pr merge --merge --match-head-commit COMMIT_SHA` and the
   checkout's noreply author email. Respect required reviews, checks, and protection;
   never use an administrative bypass. If GitHub requires user action, leave the
   concrete PR for review and stop email work.
6. Fetch origin, return to main, and fast-forward to `origin/main`. Wait for the
   configured CI workflow on the exact merged main commit, using `gh run list`
   with `--commit`, `--workflow`, `--branch`, and `--event push`, then watch that run.
   If the filtered lookup lacks the push, use the recent-run lookup below to
   identify the run and watch it by ID.
   A passing PR run alone does not establish successful main CI. Clean up the
   completed publication branch after it is merged.
   The main CI run deploys only `public/` to GitHub Pages after all checks pass.
   PRs validate the site but do not deploy it. See `LIBRARY.md` for Pages setup.

   Pages artifacts use a name unique to the workflow run and attempt. Both the
   upload and deploy steps use `PAGES_ARTIFACT_NAME`, so a failed-job rerun does
   not collide with an earlier attempt's retained artifact. If a deployment
   fails, inspect its logs and confirm its terminal/canceled status before a
   targeted rerun. Preserve the same commit and successful test results. Wait for
   the latest attempt's overall CI and Pages success before recording sync;
   an active, failed or canceled deployment cannot authorize a checkpoint.

## Verify the checkpoint, then deliver

```sh
python3 -m media_scout record-sync --date YYYY-MM-DD --progress
python3 -m media_scout verify-sync --date YYYY-MM-DD --progress
python3 -m media_scout verify --date YYYY-MM-DD --progress
python3 -m media_scout prepare-email --date YYYY-MM-DD
```

Use `--progress` to watch the original process during a long check. It writes
phase counts to stderr and keeps stdout available for JSON. Both sync commands
check the seal before and after inspecting the publication. The second count
starts at zero. A completed phase alone cannot authorize delivery. Wait for
each command to exit successfully before continuing.

`record-sync` checks the actual origin destination, main branch, clean working
tree, local/tracking/remote commit agreement, complete public edition and library,
and the latest matching main CI run. After the Pages job succeeds, it streams the
files from the repository's default GitHub Pages URL and compares their SHA-256
hashes and sizes with the verified commit. This covers the live index, library JSON,
browser assets, selected edition files and separately sealed updates. It then
rechecks the local seal, CI, checkout and remote branch before writing an
ignored checkpoint in `state/publications/YYYY-MM-DD.json` with the Pages URL,
verification time, `ci_run_id` and `ci_run_attempt`.
If Pages is unavailable or still serves older content, check the deployment and
rerun `record-sync` after the new files are available.

If the filtered lookup has no matching push, the verifier checks up to 50 recent
runs from the configured workflow. It selects the highest workflow run number
matching the full commit SHA, publication branch, and `push` event, then confirms
the run and its Pages job by ID. A visible queued, running, or failed push blocks
verification. To inspect the recent runs for the default workflow, use

```sh
gh run list --repo OWNER/REPO --workflow ci.yml --limit 50 \
  --json number,databaseId,attempt,headSha,headBranch,event,status,conclusion,url
```

GitHub keeps the same run ID and increments the [attempt number](https://docs.github.com/en/actions/reference/workflows-and-actions/variables)
on a rerun. The run list and the detailed run must agree on a positive attempt
number. If the run or attempt changes during live verification, the existing
checkpoint stays intact. Wait for the latest main push and Pages deployment
to succeed before running `record-sync` again.

`verify-sync` rechecks the commit, archive and CI, then validates the saved Pages
proof for that content, run and attempt. This avoids downloading the live files
again for `verify-sync` and `prepare-email`. A checkpoint missing live proof or
an attempt number needs a fresh `record-sync` before it can authorize a new
reservation. Use the same procedure after a new main commit or deployment rerun.
When the commit, run ID or attempt changes, `record-sync` preserves the previous checkpoint's exact
bytes in `state/publication_history/YYYY-MM-DD/` before replacing the current
checkpoint. This history remains local and does not change any delivery receipt.
The checkpoint covers the cumulative library JSON, HTML, styles and browser
code as well as the current edition. Verification checks the `deploy-pages` job
on that exact main run as well as its overall result. A skipped, missing or failed
Pages job blocks sync and email.

Explicitly requested same-day updates use [REPORT_UPDATES.md](REPORT_UPDATES.md).
Their separately sealed exports are also checked against the actual main commit
and included in the refreshed checkpoint. The original report and its delivery
receipt remain unchanged.

`prepare-email` repeats publication verification before creating its outbox and
send reservation. It records the verified GitHub commit and public report URL in
the local delivery receipt. Continue the Gmail delivery step in
`DAILY_WORKFLOW.md`, sending the exact complete reserved payload once.

A failed export, push, merge, CI run, or verification blocks email. Recover the
unfinished publication without rebuilding or recollecting a sealed report.
An uncertain Gmail result still requires mailbox reconciliation; a successful
GitHub sync never authorizes an email retry or alternate transport.

## Code and documentation maintenance

Preserve completed reports, research, local catalogs, delivery records, private
settings, and scheduler configuration. Run the regression suite, compile checks,
and `verify-public-archive`; stage only the reviewed source and documentation
changes, then run `audit-publication`. Use the protected PR flow above and wait
for CI on the exact PR head and merged main commit.

On the owning Mac, after returning to a clean, current main, run `record-sync` and `verify-sync` for
the existing published edition. This updates the publication checkpoint and
retains its prior version locally. Do not run discovery, build, export, email
preparation, or email delivery as part of source maintenance.
After successful verification, the authorized bounded cleanup may run under its
idle lock; see [CLEANUP.md](CLEANUP.md). If its final recovery/archive/index check
blocks or cleanup is partial, retain the journal and report the maintenance issue.
Do not rebuild, resend, broaden deletion or bypass guards to resolve cleanup.
If the requested change affects the library UI or data schema, use
`build-library` to refresh only the derived views before staging. It preserves
all dated report files, source evidence and delivery records.
For researched quality-label changes, preview the batch with
`record-quality-reviews --file PATH`, inspect its label/check changes, then use
`--apply` and `build-library`. See the [batch format](QUALITY_POLICY.md#applying-reviewed-assessments).
Publish the reviewed `config/quality_reviews.json`, documentation and derived
library together through the same audit and protected PR flow. The batch input
and raw source snapshots remain ignored; the command itself does not publish.

For a completed weekly review, run `weekly-quality --date YYYY-MM-DD --require-complete`
before publication and again after the sync checkpoint is verified, using the
current configured local date. Only a complete review exits 0. A valid partial
library update can still be published with its exact remaining count, but must
not be reported as a completed weekly review. Source-only maintenance preserves
existing assessments and does not start a new review just to satisfy this check.

## PC source and documentation sync

An explicit user request to sync PC source/docs authorizes a protected PR from
the Windows checkout. This is separate from the Mac's daily publication flow.
The user prefers occasional sync: keep routine PC improvements and commits local,
then use this flow for the next explicitly requested batch. Do not automatically
fetch, push or inspect remote CI for every local demo or maintenance turn.
Preserve public reports, the library, private Mac settings, delivery receipts,
research schedules and publication checkpoints. Do not run research discovery,
build/export, `record-sync`, `verify-sync`, or email commands on the PC.

1. Fetch current main and inspect the working tree and any existing matching PR.
   Use or resume a `codex/` branch, preserving unrelated changes.
2. Run the PC tests and launcher on Windows. Run the full regression suite,
   compile checks, browser tests and `verify-public-archive`. The research Python
   package requires Unix `fcntl`; use the already installed WSL distribution for
   its tests and audits. See [PC validation commands](../pc_demo/README.md).
3. Stage only reviewed source/docs/tests explicitly. Run `python -m pc_demo audit-git`
   and `git diff --cached --check`, plus `python3 -m media_scout audit-publication`
   under WSL. Models, executables, environments, media, machine
   paths and run evidence must remain in ignored `pc_demo/.local/`.
4. Commit with the GitHub noreply identity, push the branch, and create or update
   a PR to main. Use a body file with validation evidence and attach the PR to
   the owning chat. Verify the exact head SHA and its Linux and Windows CI jobs.
5. Merge normally with the matching head commit, respecting required reviews and
   checks. Fetch and fast-forward local main; verify the CI run on that exact
   merged commit, including the existing Pages deployment. Never bypass branch
   protection or force-push. Remove the completed branch after the merge.

Main CI continues to deploy only `public/`; PC sources do not become website
assets. Source sync does not transfer ignored app installations or video drafts.
The Mac refreshes its own existing edition checkpoint when it next handles
publication maintenance. No PC research or demo scheduler is created by sync.
