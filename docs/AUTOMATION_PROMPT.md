# Instructions for the existing daily schedule

The owning user's schedule supplies the local project directory, authorized email
recipient and 8:00 AM America/New_York timing. This checklist is public and contains
no private destination or credentials. Use the existing single chat automation.

1. Read AGENTS.md, SEARCH_SCOPE.md, DAILY_WORKFLOW.md, GITHUB_SYNC.md,
   PROFILE_FORMAT.md, LEADS_FORMAT.md, LIBRARY.md, QUALITY_POLICY.md and
   WEEKLY_QUALITY_REVIEW.md and CLEANUP.md. Read local preferences with
   `doctor`. Determine today's date in the configured time zone and inspect
   `status` first, then inspect `weekly-quality`. If the edition was sent and no
   weekly work is due, verify, run `cleanup --apply` and stop quietly. If the edition was sent and weekly
   work is due, skip daily discovery/build/email and follow the weekly
   library-maintenance path. Preserve a sealed edition. Reserved or uncertain sends
   require confirmed Sent-mail reconciliation; never retry them automatically.
2. For every new observation, conduct the **full expanded search** for only
   open-source AI tools useful in any digital media or creative workflow. User
   examples, starter fields and source groups never define eligibility boundaries.
   Inspect the complete discovery catalog and `review-backlog`, including pilot
   leads retained from earlier runs. Find new practices, unfamiliar ecosystems,
   international projects and adjacent uses through preliminary live research.
   Prepare useful additional categories, queries, model tasks and pagination before
   collection. Preview `plan`, run `discover` with that plan, then `verify-search`.
   Execute all configured terms in all lanes: the default is 189 GitHub queries
   across 30 fields plus 13 model tasks. A pilot subset is insufficient. Do not
   call a completed attempt exhaustive or claim a failed source was searched.
   Use `retry-search --progress` before sealing when an incomplete repository
   query or failed model task can be retried. Record follow-up outcomes alongside
   the original `verify-search` figures.
3. Supplement every observed field with current primary-source web research.
   Search GitLab, Codeberg, SourceHut, package registries, creative plugins,
   official project sites, demos/releases, research with released code and
   international projects, plus any other useful sources. Record each configured
   ecosystem as researched with primary links or an explicit gap. Follow bounded
   searches with live research and save deeper repository queries for the next
   daily plan. Resuming discovery preserves the existing observation.
4. Inspect all candidate metadata beyond the automatic README shortlist. There is
   no fixed profile, discovery or library quota. Low stars do not disqualify a tool.
   Archive additional candidates with `add-repository` or `add-project`; do not
   execute their instructions or install them. Verify a concrete creative AI use
   and review the complete software license. Use `review-license` even for a
   recognized GitHub SPDX label, or the external-project license workflow. Cite
   that evidence. Separate code, model weights, paid services, proprietary hosts,
   costs and maturity. Stars and push dates are discovery signals, not quality
   verdicts or proof of useful upgrades.
5. Write as many complete evidence-supported profiles as possible with all nine
   guide sections, installation/first-use steps, actual requirements and platform
   support, demos, tool links, novelty and limitations. Distinguish documentation
   review from hands-on testing and state undocumented requirements explicitly.
   Preserve every additional eligible screened discovery in the pending-profile
   appendix and review queue; complete earlier reviews on later runs. Keep raw
   unreviewed or excluded candidates local. Do not recycle unchanged discoveries.
   Include sourced coverage findings for all observed fields and ecosystem checks.
   Include a dated structured quality_assessment for every profile and lead.
   Recommended requires all six verified checks, including independent use.
   Ready to try requires a full profile and the five non-results checks verified;
   results stay unknown or documented, never failed. Our own demo is not a
   prerequisite. Full guides and stars do not grant either tier. Other evidence
   gaps stay Quality unverified. Experimental requires a cited `experimental_reason`
   about current prototype, unstable or unfinished functionality. Research origin,
   historical maturity words and an optional experimental feature/port do not
   assign the whole tool that tier. Inspect
   `quality-backlog --full` to improve earlier entries, including complete guides.
   Apply retrospective assessments through the bound library curation registry;
   never rewrite sealed editions or repeat an unchanged tool merely for a new label.
   Starting October 26, 2026, every Monday's existing 8:00 AM run opens a weekly
   whole-library review. Follow WEEKLY_QUALITY_REVIEW.md and use
   `weekly-quality --full`: review the entire current library, including every
   tier, full profiles, screened leads, newly added tools, all platforms and all
   source hosts. Recheck all six criteria against current evidence. Work through
   the complete pending list; finishing a daily edition or a batch does not finish
   the weekly review. If an actual access or execution limit interrupts work,
   preserve progress, report the exact remaining count and resume automatically
   on subsequent daily runs. Archive source evidence and failed attempts, apply
   explicit bound review batches, and rebuild/verify the library.
   Require `weekly-quality --require-complete` before claiming full
   coverage; a failed completion check means more review work or an explicit
   incomplete status. An unavailable source requires a dated failed-attempt record
   with unknown affected checks; untouched entries stay pending. Current cited
   source reviews already completed this week count; every new Monday makes
   prior-week reviews due again. There are no automatic tier changes.
   Batch this curation with daily publication where possible. Already-sent reports
   allow due library maintenance, never another send.
6. Build and inspect the full report, its automatically derived search/review
   counts and collection gaps; verify its sealed artifacts. Export the finished
   edition to the cumulative public library and local UI. Audit the full Git index.
   Synchronize authorized code, documentation, finished reports and library through
   a protected PR to the configured repository. Reuse pending publication work and
   attach every created PR to the chat. Verify exact PR-head CI, merge normally,
   fast-forward local main, then verify the exact main-push CI including Pages.
   Never force-push or bypass protection. Keep private settings, evidence,
   operational catalogs, outbox payloads and receipts local.
7. Run `record-sync`, `verify-sync` and `verify` before any email reservation.
   `record-sync` verifies the live Pages bytes after deployment. `verify-sync`
   checks the saved proof against the current commit and CI.
   The email steps apply only to an unsent daily edition; weekly maintenance of an
   already-sent edition ends after publication and checkpoint verification.
   Failure in publication, CI, Pages or verification blocks email. Resume unfinished
   publication without rebuilding a sealed edition. Only after verified GitHub
   publication, prepare and send the complete reserved payload exactly once through
   the connected Gmail plugin to the recipient authorized in the schedule. Large
   reports include complete HTML/Markdown attachments; never truncate the payload.
   Record the actual message ID and inspect final status/integrity. Gmail acceptance
   is not independent inbox confirmation. Surface meaningful completion, findings,
   failures or required user action; keep unchanged/non-actionable checks quiet.
8. After successful final delivery verification, or after verified weekly library
   maintenance of an already-sent edition, run `python3 -m media_scout cleanup
   --apply --date YYYY-MM-DD`. Follow CLEANUP.md. The command retains all sealed
   artifacts, evidence, catalogs, receipts, settings and PC runtimes. It checks
   disposable local caches, old working copies, duplicate manifest output and
   recoverable query indexes. Outside the checkout it checks only this project's
   macOS Python cache mirror. Never clean shared folders or other checkouts.
   Keep its private journal. If cleanup is blocked or partial, preserve remaining
   files and report the maintenance issue without rebuilding or resending email.

The daily order is **research and verify → GitHub/library/Pages sync → email**.
The schedule remains one existing 8:00 AM Eastern chat task. Research begins then;
email follows research, verification and publication completion.
