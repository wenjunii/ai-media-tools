# Automatic local cleanup

Cleanup is part of the existing 8:00 AM Eastern chat workflow. Run it after a
completed, verified daily delivery or the verified already-sent/weekly-maintenance
path. It never researches, publishes, prepares email or sends a message.

```sh
# Preview with progress. No files are removed.
python3 -m media_scout cleanup --progress
# Include individual paths and retained-source proofs.
python3 -m media_scout cleanup --full
# Apply the same bounded policy while Scout is idle.
python3 -m media_scout cleanup --apply --progress
```

The optional `--progress` flag sends only phase names and counts to stderr.
It shows the edition scan, query reads, checks before removal and candidates
processed. Query counters restart for each edition. Wait for the final JSON on
stdout and check the exit status. A processed file may have been kept.

The `by_kind` object gives `candidate_files`, `candidate_bytes`, `deleted_files`
and `deleted_bytes` for each eligible file type. A preview has zero deletions.
An empty object means no files qualified. The private journal includes the
same counts. Individual paths and proofs appear in CLI results with `--full`.

## Eligible files

- Python bytecode and Finder metadata in source/test trees older than one day.
- Old Finder metadata at the checkout root. The three additional locations
  `research/.DS_Store`, `state/.DS_Store` and `state/quality_research/.DS_Store`
  also require the Finder file header. Cleanup does not descend into evidence
  folders to look for these files.
- Python bytecode at least one day old directly inside a completed edition's
  `research/YYYY-MM-DD/__pycache__/` folder. The cache must match the current
  CPython format and the retained sibling `.py` by its source hash or by
  timestamp and size. Cleanup records and rechecks the source's SHA-256 before
  removing the cache. [CPython cache format](https://peps.python.org/pep-0552/)
- Abandoned `.scout-xxxxxxxx` atomic-write temporary files older than one day in
  the local state/cache directories.
- Recognized HTTP-cache entries unused for 60 days. Validated cache reads refresh
  their access timestamp, preserving frequently reused ETags and GitHub savings.
- Redundant, unsealed `*metadata*.json` working copies directly in a completed
  edition's research directory. The edition must be at least seven days old,
  have a sent receipt and a synced publication checkpoint, and the working copy
  must have been untouched for a day. Every repository record must match a record
  in that edition's retained, SHA-256-verified sealed query files. Only raw arrays,
  repository maps and recognized count-only wrappers qualify. Unique annotations,
  unfamiliar formats and unproven copies are kept.
- Recognized build and verification command output directly in the dated
  research directory. Each `.json` or `.log` must match the retained
  `reports/YYYY-MM-DD/manifest.json` byte for byte. The journal records the
  original manifest path and matching SHA-256. Receipt and backup files stay.
- A historical `query-metadata.sqlite3` working index directly in the dated
  research directory. Cleanup opens it read-only and verifies the four-table
  schema, database integrity and entire set of repository query pages.
  It replays the pages in the original insertion order and compares every
  repository, field match and alias against the sealed responses. The journal
  preserves the page order and the query hashes. Extra tables, annotations,
  missing pages, SQLite sidecars or lock conflicts prevent removal.

The last two rules use the same seven-day edition age, one-day file age and
completed delivery and publication requirements as raw metadata. To reproduce an
index, use the recorded page order and the column mapping in
[`cleanup_index.py`](../media_scout/cleanup_index.py). The last observation per
repository ID wins. Distinct names and field matches retain first-seen order.

## Outside the checkout

On the owning Mac, cleanup checks the CPython cache under
`~/Library/Caches/com.apple.python/` at the exact path mirroring this checkout.
Only direct `.pyc` files in its `media_scout` and `tests` directories qualify.
They must be at least one day old, owned by the current user and match a
retained, Git-tracked source file. The current interpreter must reproduce the
entire bytecode payload by compiling that source without executing it.
The journal identifies these entries as `mac-python-bytecode` with paths relative
to this mirror. A missing mirror needs no action.

No directory is removed. Other Python caches, general temporary folders,
cloud copies, the linked chat, scheduler files and other checkouts stay untouched.
Keep unfamiliar files even when their names resemble the project.

## Recovery safeguards

All tracked files and all paths in every local report manifest are excluded.
Sealed reports, source evidence, discovery observations, query archives, catalogs,
review queues, quality research, delivery/outbox records, publication history,
settings, Git history, local libraries and PC runtimes/media remain on disk.
Cleanup does not rewrite archive files, follow symlinks or remove hardlinks.
On macOS, Finder tags, comments, resource forks, unknown extended attributes
or an unsuccessful attribute check also keep the file. Only system provenance
and the Finder information attribute on `.DS_Store` are allowed.

The idle lock prevents overlap with a Scout operation. Reserved/uncertain sends
and unfinished dated research or sealed editions/publications block cleanup. Corrupt manifests or
changed query evidence also block it. Apply recomputes the plan under the lock,
rechecks source provenance and verifies each candidate's identity and hash before
unlinking it. A changed candidate is kept and reported; partial cleanup exits 1.

Immediately before opening the deletion journal, apply checks the full sealed
manifest inventory, delivery/publication and dated-research guards, and the Git
index again. A new or changed seal, pending delivery, unfinished work, newly
tracked candidate or unreadable index blocks the whole apply before deletion.
The idle lock coordinates Scout commands; external editors and Git operations do
not take it. Avoid modifying recovery files or staging cleanup candidates while
cleanup runs.

The metadata and HTTP-cache checks hash the same bytes they parse. Duplicate
JSON keys can hide earlier values, so those working copies stay on disk.
The query check also parses exactly the bytes verified against the seal. A
replacement during a long query scan cannot inherit the original file's proof.
After checking annotations and recovery sources, cleanup hashes the opened
candidate, checks its identity and link count again, and removes it through
the same open parent directory. An unexpected change at this stage leaves the
file in place and produces a partial result.

Each applied run keeps a private journal under `state/cleanup/`, containing the
candidate paths, hashes, retained-source proofs, deletion totals and any errors.
It records an in-progress plan before deletion, checkpoints progress and records
the final result. These journals never enter Git or the public site. A preview
creates no cleanup journal. Byte totals describe removed file contents; actual
free disk space can differ because of filesystem allocation and snapshots.

An additional private cache remembers only keep decisions, bound to the working
copy and manifest hashes. It avoids repeating expensive comparisons of unchanged
unproven files. This cache can never authorize a deletion; changed files are
examined again.

Unknown files are retained deliberately. Large research archives can continue to
grow: they support citations, license decisions, recovery and sealed-report
verification. Do not use broad directory deletion or a generic Git clean command
to reduce that archive. No additional scheduler, GitHub workflow, retention rule
for reports, or email is introduced.
