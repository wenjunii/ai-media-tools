"""Publishable report exports and verified GitHub checkpoints before email.

Git commits, pull requests and merges are performed by the research agent. These
commands export only finished reports and verify the actual remote commit and CI;
an edited local receipt alone cannot authorize delivery.
"""

import hashlib
import json
import re
import subprocess
from datetime import datetime
from html.parser import HTMLParser
from http.client import HTTPException
from io import BytesIO
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from .configuration import load_config
from .library import library_files, make_library, write_library_files
from .report import verify_report
from .storage import ROOT, edition_revision, locked, now, read_json, report_date, write_json, write_text

REPORT_FILES = ("report.html", "report.md", "report.json")
DOWNLOAD = "public/library.json"
GITHUB_WARNING_BYTES = 50 * 1024 * 1024
GITHUB_LIMIT_BYTES = 100 * 1024 * 1024
GIT_BATCH_BYTES = 16 * 1024 * 1024
SECRET_PATTERNS = (
    r"(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})",
    # A key prefix starts a token. Public slugs can contain words like multi-task.
    r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
)


def _run(args, root, *, input_data=None):
    try:
        result = subprocess.run(args, cwd=root, input=input_data, capture_output=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise RuntimeError(f"{args[0]} is unavailable or timed out; GitHub sync is unverified") from error
    if result.returncode:
        # Git errors may contain credential-bearing URLs; never echo stderr.
        raise RuntimeError(f"{args[0]} verification failed; inspect GitHub publication before email")
    return result.stdout


def _digest(content):
    return hashlib.sha256(content).hexdigest()


def _json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _safe_path(root, name):
    path = root / name
    ancestors = [root.joinpath(*path.relative_to(root).parts[:index])
                 for index in range(1, len(path.relative_to(root).parts) + 1)]
    if any(item.is_symlink() for item in ancestors) or not path.resolve().is_relative_to(root):
        raise ValueError("Public export paths must stay inside this checkout without symlinks")
    return path


def _check_public_content(content, root, config):
    text = content.decode("utf-8")
    recipient = config.get("recipient")
    if (recipient and recipient.casefold() in text.casefold()) or str(root) in text:
        raise ValueError("Public content contains private delivery settings or a local project path")
    if any(re.search(pattern, text) for pattern in SECRET_PATTERNS):
        raise ValueError("Public content contains credential material; publication is blocked")


def _finished_files(day, root, manifest):
    prefix = f"public/reports/{day}"
    contents = {f"{prefix}/{name}": (root / "reports" / day / name).read_bytes()
                for name in REPORT_FILES}
    public_manifest = {
        "report_date": day, "sealed_at": manifest["sealed_at"],
        "profile_count": manifest["profile_count"], "lead_count": manifest.get("lead_count", 0),
        "sha256": {Path(name).name: _digest(value) for name, value in contents.items()},
    }
    if manifest.get("revision", 1) > 1:
        public_manifest["revision"] = edition_revision(manifest["revision"])
    contents[f"{prefix}/publication.json"] = _json_bytes(public_manifest)
    return contents


def _public_editions(root):
    return {key: metadata for key, metadata, _ in _verified_editions(root)}


def _verified_editions(root):
    """Yield each directory, its metadata and the report parsed from the hashed bytes."""
    directory = _safe_path(root, "public/reports")
    if not directory.exists():
        return
    if not directory.is_dir():
        raise ValueError("The public report archive must be a directory")
    for folder in sorted(directory.iterdir(), reverse=True):
        if folder.name == ".DS_Store":
            continue
        _safe_path(root, str(folder.relative_to(root)))
        try:
            day = report_date(folder.name)
        except ValueError as error:
            raise ValueError("Public edition directories must use YYYY-MM-DD dates") from error
        expected_names = set(REPORT_FILES) | {"publication.json"}
        actual_names = {p.name for p in folder.iterdir() if p.name != ".DS_Store"} if folder.is_dir() else set()
        if not folder.is_dir() or actual_names - {"updates"} != expected_names:
            raise ValueError("Public edition is missing required files or contains extra material")
        yield (day, *_verify_public_folder(root, folder, day))
        if "updates" in actual_names:
            updates = _safe_path(root, str((folder / "updates").relative_to(root)))
            if not updates.is_dir():
                raise ValueError("Public updates must be a directory of revision folders")
            for update in sorted(updates.iterdir()):
                if update.name == ".DS_Store":
                    continue
                match = re.fullmatch(r"r([0-9]+)", update.name)
                if not match or int(match[1]) < 2 or update.name != f"r{int(match[1])}":
                    raise ValueError("Public update directories must use revisions r2 and above")
                key = f"{day}/updates/{update.name}"
                yield (key, *_verify_public_folder(root, update, day, int(match[1])))


def _verify_public_folder(root, folder, day, revision=1):
    _safe_path(root, str(folder.relative_to(root)))
    expected_names = set(REPORT_FILES) | {"publication.json"}
    actual_names = {p.name for p in folder.iterdir() if p.name != ".DS_Store"} if folder.is_dir() else set()
    if actual_names - ({"updates"} if revision == 1 else set()) != expected_names:
        raise ValueError("Public edition is missing required files or contains extra material")
    for name in expected_names:
        if not _safe_path(root, str((folder / name).relative_to(root))).is_file():
            raise ValueError("Public edition files must be regular files")
    manifest = (folder / "publication.json").read_bytes()
    metadata = json.loads(manifest.decode("utf-8"))
    fields = {"report_date", "sealed_at", "profile_count", "lead_count", "sha256"}
    if revision > 1:
        fields.add("revision")
    if (not isinstance(metadata, dict) or set(metadata) != fields or metadata["report_date"] != day
            or edition_revision(metadata.get("revision", 1)) != revision):
        raise ValueError("Public publication metadata has an invalid date or schema")
    for name in ("profile_count", "lead_count"):
        value = metadata[name]
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError("Public edition counts must be nonnegative integers")
    try:
        sealed = metadata["sealed_at"]
        if not isinstance(sealed, str) or datetime.fromisoformat(sealed.replace("Z", "+00:00")).tzinfo is None:
            raise ValueError("Invalid timestamp")
    except ValueError as error:
        raise ValueError("Public edition seal time must include a valid time-zone offset") from error
    hashes = metadata["sha256"]
    if not isinstance(hashes, dict) or set(hashes) != set(REPORT_FILES):
        raise ValueError("Public publication hashes must cover exactly the finished report files")
    report = None
    for name, expected in hashes.items():
        if not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{64}", expected):
            raise ValueError("Public publication hashes must be SHA-256 digests")
        content = (folder / name).read_bytes()
        if _digest(content) != expected:
            raise ValueError("Public report content does not match its publication hash")
        if name == "report.json":
            report = json.loads(content.decode("utf-8"))
    if (not isinstance(report, dict) or report.get("report_date") != day
            or edition_revision(report.get("revision", 1)) != revision
            or not isinstance(report.get("tools"), list) or not isinstance(report.get("leads", []), list)
            or len(report["tools"]) != metadata["profile_count"]
            or len(report.get("leads", [])) != metadata["lead_count"]):
        raise ValueError("Public report date or profile counts disagree with publication metadata")
    # Keep the digest of the exact manifest we parsed, including its formatting.
    return dict(metadata, manifest_sha256=_digest(manifest)), report


def _readme_for_editions(editions):
    lines = ["# Daily reports", "", "Finished AI Media Scout editions, with full profiles and primary-source citations.",
             "", "[Searchable HTML library](index.html). Browse with GitHub Pages or open locally.", "",
             "| Date | Full profiles | Additional discoveries | Editions |",
             "| --- | ---: | ---: | --- |"]
    for day, metadata in sorted(editions.items(), reverse=True):
        profiles, leads = metadata["profile_count"], metadata["lead_count"]
        links = " · ".join(f"[{label}](reports/{day}/{name})" for label, name in
                           (("Markdown", "report.md"), ("HTML", "report.html"), ("JSON", "report.json")))
        label = metadata["report_date"] + (f" · Update {metadata['revision'] - 1}" if metadata.get("revision", 1) > 1 else "")
        lines.append(f"| {label} | {profiles} | {leads} | {links} |")
    return ("\n".join(lines) + "\n").encode("utf-8")


def _archive_readme(root):
    return _readme_for_editions(_public_editions(root))


def _public_library_contents(root, config=None):
    editions, documents = _archive_inputs(root)
    return _derive_library(root, editions, documents, config)


def _archive_inputs(root):
    editions, documents = {}, []
    for key, metadata, report in _verified_editions(root):
        editions[key] = metadata
        documents.append(report)
    return editions, documents


def _derive_library(root, editions, documents, config=None, *, index=None):
    from .quality import read_reviews
    data = make_library(documents, config or load_config(root), read_reviews(root),
                        schedule_config=read_json(root / "config/scout.json"))
    contents = {"public/" + name: value for name, value in library_files(data, existing_index=index).items()}
    # The index embeds this exact JSON. Commit its digest instead of a second
    # copy which can exceed GitHub's single-file limit.
    contents["public/library.sha256"] = (_digest(contents[DOWNLOAD]) + "  library.json\n").encode("ascii")
    contents["public/README.md"] = _readme_for_editions(editions)
    return data, contents


def rebuild_library(root=ROOT):
    """Refresh derived local/public views; never rebuild or export a sealed report."""
    root = Path(root).resolve()
    with locked(root):
        config = load_config(root)
        data, contents = _public_library_contents(root, config)
        for name, content in contents.items():
            _safe_path(root, name)
            _check_public_content(content, root, config)
        for name, content in contents.items():
            write_text(_safe_path(root, name), content.decode("utf-8"))
        write_library_files(root / "site", library_files(data, "../public/reports/"))
        return {"status": "built", "tools": data["counts"]["tools"],
                "editions": data["counts"]["editions"], "files": list(contents),
                "note": "Derived library refreshed; sealed reports and delivery records preserved"}


class _ReportLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "href" and value and value.lower().startswith(("reports/", "../reports/")):
                self.targets.append(value)


def _verified_archive(root):
    """Read one verified set of editions, derived files and library counts."""
    editions, documents = _archive_inputs(root)
    readme = _safe_path(root, "public/README.md")
    index = _safe_path(root, "public/index.html")
    if editions or readme.exists():
        if not readme.is_file() or readme.read_bytes() != _readme_for_editions(editions):
            raise ValueError("Public archive README does not match the verified editions")
    if not index.is_file():
        raise ValueError("The public archive is missing its searchable index")
    page = index.read_bytes()
    parser = _ReportLinks()
    parser.feed(page.decode("utf-8"))
    for target in parser.targets:
        match = re.fullmatch(r"reports/(\d{4}-\d{2}-\d{2}(?:/updates/r[0-9]+)?)/(report\.(?:html|md|json))", target)
        if not match or match[1] not in editions:
            raise ValueError("The public searchable index links to an unpublished or invalid edition")
    data, contents = _derive_library(root, editions, documents, index=page)
    for name, expected in contents.items():
        path = _safe_path(root, name)
        if name == DOWNLOAD and not path.exists():
            # Fresh clones have only the losslessly verified embedded copy.
            continue
        if not path.is_file() or path.read_bytes() != expected:
            raise ValueError("Published library differs from finished editions; run build-library")
    # Report folders are checked in _verified_editions. Check the rest of the
    # Pages upload in CI too, even in a checkout without a Git index.
    for folder in (root / "public", root / "public/assets"):
        for path in folder.iterdir():
            name = path.relative_to(root).as_posix()
            if name not in contents and name not in {"public/reports", "public/assets"}:
                if path.name != ".DS_Store" or path.is_symlink() or not path.is_file():
                    raise ValueError("Unexpected file in the public library")
    counts = dict(data["counts"], latest_report_date=data["latest_edition"])
    return editions, contents, counts


def verify_public_archive(root=ROOT, *, write_download=False):
    """Validate the archive offline and optionally restore a missing JSON download."""
    root = Path(root).resolve()
    editions, contents, counts = _verified_archive(root)
    if write_download:
        path = _safe_path(root, DOWNLOAD)
        if not path.exists():
            _check_public_content(contents[DOWNLOAD], root, load_config(root))
            with path.open("xb") as stream:
                stream.write(contents[DOWNLOAD])
        if path.read_bytes() != contents[DOWNLOAD]:
            raise ValueError("The library download changed during verification")
    return {"status": "passed", "editions": len(editions), "report_files_checked": len(editions) * len(REPORT_FILES),
            "library_tools": counts["tools"]}


def export_report(day, root=ROOT):
    root = Path(root).resolve()
    day = report_date(day)
    with locked(root):
        manifest = verify_report(day, root)
        config = load_config(root)
        contents = _finished_files(day, root, manifest)
        for name, content in contents.items():
            _check_public_content(content, root, config)
            path = _safe_path(root, name)
            if path.exists() and path.read_bytes() != content:
                raise ValueError("An existing public edition differs from the sealed report; preserve it")
        for name, content in contents.items():
            write_text(_safe_path(root, name), content.decode("utf-8"))
        data, library = _public_library_contents(root, config)
        for name, content in library.items():
            _safe_path(root, name)
            _check_public_content(content, root, config)
        for name, content in library.items():
            write_text(_safe_path(root, name), content.decode("utf-8"))
        contents.update(library)
        write_library_files(root / "site", library_files(data, "../public/reports/"))
        verify_report(day, root)
        return {"report_date": day, "status": "exported", "files": list(contents),
                "note": "Commit and merge these exports through a pull request, then record-sync before email"}


def _index_entries(root):
    """Pin each staged path to its mode and blob, including unusual filenames."""
    # ls-files shows intent-to-add placeholders as empty blobs. They would
    # otherwise look like a fully staged .nojekyll but be absent at commit.
    if _run(["git", "diff-files", "--name-only", "-z", "--no-renames", "--diff-filter=A",
             "--ita-invisible-in-index", "--"], root):
        raise ValueError("Finish staging intent-to-add files before the publication audit")
    entries = {}
    raw = _run(["git", "ls-files", "--stage", "-z"], root)
    for record in filter(None, raw.split(b"\0")):
        fields, filename = record.split(b"\t", 1)
        mode, oid, stage = fields.split()
        if stage != b"0" or mode not in (b"100644", b"100755"):
            raise ValueError("Publication requires resolved regular files in the Git index")
        name = filename.decode("utf-8")
        path = Path(name)
        if (path.parts[0] in {"state", "research", "reports", "site", ".venv"}
                or path.name.startswith(".env") or path.name.endswith(".local.json")
                or path.name == "AGENTS.local.md"):
            raise ValueError("Private operational files are staged or tracked; publication is blocked")
        _safe_path(root, name)
        entries[name] = (mode, oid)
    return entries


def _check_prior_editions(root, entries):
    # Compare Git identities directly, without rereading each historical report twice.
    prior = _run(["git", "--no-replace-objects", "ls-tree", "-r", "-z", "HEAD", "--", "public/reports"], root)
    for record in filter(None, prior.split(b"\0")):
        fields, filename = record.split(b"\t", 1)
        mode, _, oid = fields.split()
        if entries.get(filename.decode("utf-8")) != (mode, oid):
            raise ValueError("Published editions are immutable; preserve existing files when syncing")


def _blob_batches(root, entries):
    """Use staged sizes to bound memory and read large individual blobs alone."""
    request = b"".join(oid + b"\n" for _, oid in entries.values())
    headers = _run(["git", "--no-replace-objects", "cat-file", "--batch-check"], root,
                   input_data=request).splitlines()
    batch, total = [], 0
    for (name, (_, oid)), header in zip(entries.items(), headers, strict=True):
        fields = header.split()
        if len(fields) != 3 or fields[:2] != [oid, b"blob"] or not fields[2].isdigit():
            raise ValueError("Git could not verify a staged blob")
        size = int(fields[2])
        if size > GITHUB_LIMIT_BYTES:
            raise ValueError(f"Staged file {name} exceeds GitHub's 100 MiB file limit")
        if batch and total + size > GIT_BATCH_BYTES:
            yield batch
            batch, total = [], 0
        batch.append((name, oid, size))
        total += size
    if batch:
        yield batch


def _staged_blobs(root, entries):
    for batch in _blob_batches(root, entries):
        request = b"".join(oid + b"\n" for _, oid, _ in batch)
        stream = BytesIO(_run(["git", "--no-replace-objects", "cat-file", "--batch"], root, input_data=request))
        for name, oid, size in batch:
            if stream.readline() != oid + b" blob " + str(size).encode() + b"\n":
                raise ValueError("Git returned an unexpected staged blob")
            content = stream.read(size)
            if len(content) != size or stream.read(1) != b"\n":
                raise ValueError("Git returned an incomplete staged blob")
            yield name, content
        if stream.read(1):
            raise ValueError("Git returned unexpected data after the staged blobs")


def _audit_publication(root, config, *, on_progress=None):
    entries = _index_entries(root)
    for name in entries:
        # Size diagnostics can include filenames. Screen them before reporting.
        _check_public_content(name.encode("utf-8"), root, config)
    _check_prior_editions(root, entries)
    public_hashes, large_files = {}, []
    if on_progress:
        on_progress("Tracked files", 0, len(entries))
    for count, (name, content) in enumerate(_staged_blobs(root, entries), 1):
        _check_public_content(content, root, config)
        if name.startswith("public/"):
            public_hashes[name] = _digest(content)
        if len(content) > GITHUB_WARNING_BYTES:
            large_files.append({"path": name, "size_bytes": len(content),
                                "bytes_until_limit": GITHUB_LIMIT_BYTES - len(content)})
        if on_progress and (count % 100 == 0 or count == len(entries)):
            on_progress("Tracked files", count, len(entries))

    if on_progress:
        on_progress("Public archive", 0, 1)
    editions, library, _ = _verified_archive(root)
    _check_public_content(library[DOWNLOAD], root, config)
    expected = {name: _digest(value) for name, value in library.items() if name != DOWNLOAD}
    for directory, metadata in editions.items():
        prefix = f"public/reports/{directory}/"
        expected.update({prefix + name: digest for name, digest in metadata["sha256"].items()})
        expected[prefix + "publication.json"] = metadata["manifest_sha256"]
    if _index_entries(root) != entries:
        raise ValueError("The Git index changed during the publication audit; run it again")
    if public_hashes != expected:
        missing = len(expected.keys() - public_hashes.keys())
        extra = len(public_hashes.keys() - expected.keys())
        changed = sum(public_hashes[name] != expected[name] for name in public_hashes.keys() & expected.keys())
        raise ValueError("Stage the verified searchable index, JSON, browser assets and complete public archive "
                         f"together ({missing} missing, {extra} unexpected, {changed} different)")
    result = {"status": "passed", "tracked_files_checked": len(entries), "public_editions_checked": len(editions),
              "public_files_checked": len(public_hashes), "large_files": large_files}
    if on_progress:
        on_progress("Public archive", 1, 1)
    return result, editions, library


def audit_publication(root=ROOT, *, on_progress=None):
    """Check the complete Git index before a public commit or push."""
    root = Path(root).resolve()
    result, _, _ = _audit_publication(root, load_config(root), on_progress=on_progress)
    return result


def _github_settings(config):
    settings = config.get("github_sync", {})
    repository = settings.get("repository", "")
    branch = settings.get("branch", "main")
    workflow = settings.get("ci_workflow", "ci.yml")
    if not isinstance(repository, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*/[A-Za-z0-9][A-Za-z0-9._-]*", repository):
        raise ValueError("Configure github_sync.repository as OWNER/REPO")
    if not isinstance(branch, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", branch) or ".." in branch:
        raise ValueError("Configure a valid GitHub publication branch")
    if not isinstance(workflow, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml", workflow):
        raise ValueError("Configure a CI workflow filename")
    return repository, branch, workflow


def _pages_url(repository):
    owner, name = repository.split("/", 1)
    hostname = f"{owner.lower()}.github.io"
    suffix = "" if name.lower() == hostname else quote(name) + "/"
    return f"https://{hostname}/{suffix}"


def _verify_live_pages(base_url, contents, *, on_progress=None):
    """Compare the live site with the already verified commit, one file at a time."""
    # The archive README is for GitHub, and .nojekyll controls deployment.
    files = [name for name in contents if name not in {"public/README.md", "public/.nojekyll"}]
    if on_progress:
        on_progress("Live Pages files", 0, len(files))
    for count, name in enumerate(files, 1):
        expected = contents[name]
        url = base_url + quote(name.removeprefix("public/"))
        request = Request(url, headers={"Cache-Control": "no-cache", "Accept-Encoding": "identity"})
        received = 0
        digest = hashlib.sha256()
        try:
            with urlopen(request, timeout=45) as response:
                if response.status != 200 or response.geturl() != url:
                    raise RuntimeError(f"Unexpected live GitHub Pages response for {name}")
                while received <= len(expected):
                    chunk = response.read(min(1024 * 1024, len(expected) - received + 1))
                    if not chunk:
                        break
                    received += len(chunk)
                    digest.update(chunk)
        except (OSError, HTTPException) as error:
            raise RuntimeError(f"Could not verify live GitHub Pages for {name}; check the deployment") from error
        if received != len(expected) or digest.hexdigest() != _digest(expected):
            raise RuntimeError(f"Live GitHub Pages differs from the synchronized commit for {name}")
        if on_progress:
            on_progress("Live Pages files", count, len(files))


def _verified_push_run(repository, branch, workflow, head, root):
    def is_expected_push(run):
        return run.get("headSha") == head and run.get("headBranch") == branch and run.get("event") == "push"

    listing = ["gh", "run", "list", "--repo", repository, "--workflow", workflow,
               "--json", "databaseId,attempt,headSha,headBranch,event,number,status,conclusion,url"]
    # A new run can appear in its workflow's recent list before the commit filter finds it.
    lookups = (
        ["--branch", branch, "--commit", head, "--event", "push", "--limit", "20"],
        ["--limit", "50"],
    )
    for filters in lookups:
        runs = json.loads(_run(listing + filters, root))
        selected = max((run for run in runs if is_expected_push(run)),
                       key=lambda run: run["number"], default=None)
        if selected is not None:
            break
    if selected is None:
        raise RuntimeError(f"GitHub Actions shows no visible CI push run for {head} on {branch}. Email is blocked.")
    run_id = selected["databaseId"]
    if selected.get("status") != "completed" or selected.get("conclusion") != "success":
        raise RuntimeError(f"GitHub CI run {run_id} must pass before email.")

    run = json.loads(_run(["gh", "run", "view", str(run_id), "--repo", repository,
                          "--json", "databaseId,attempt,headSha,headBranch,event,status,conclusion,jobs"], root))
    attempt = selected.get("attempt")
    if (type(attempt) is not int or attempt < 1 or type(run.get("attempt")) is not int
            or run["attempt"] != attempt):
        raise RuntimeError(f"GitHub CI run {run_id} has a missing or inconsistent attempt. Recheck Actions.")
    if (run.get("databaseId") != run_id or not is_expected_push(run)
            or run.get("status") != "completed" or run.get("conclusion") != "success"):
        raise RuntimeError(f"GitHub CI run {run_id} does not confirm a successful synchronized push. Email is blocked.")
    pages = [job for job in run.get("jobs", []) if job.get("name") == "deploy-pages"]
    if len(pages) != 1 or pages[0].get("status") != "completed" or pages[0].get("conclusion") != "success":
        raise RuntimeError("GitHub Pages deployment must succeed for the synchronized commit before email.")
    return selected


def _verified_remote(day, root, manifest, config, *, check_live_pages=False, on_progress=None):
    repository, branch, workflow = _github_settings(config)
    remote_url = _run(["git", "remote", "get-url", "origin"], root).decode().strip()
    allowed = {f"https://github.com/{repository}", f"https://github.com/{repository}.git",
               f"git@github.com:{repository}.git", f"ssh://git@github.com/{repository}.git"}
    if remote_url.casefold() not in {url.casefold() for url in allowed}:
        raise ValueError("origin does not match the configured GitHub repository")
    if _run(["git", "branch", "--show-current"], root).decode().strip() != branch:
        raise ValueError("Return to the configured main branch after merging the publication")
    if _run(["git", "status", "--porcelain"], root).strip():
        raise ValueError("Project changes are not fully committed and synchronized; email is blocked")
    head = _run(["git", "rev-parse", "HEAD"], root).decode().strip()
    tracking = _run(["git", "rev-parse", f"origin/{branch}"], root).decode().strip()
    remote_lines = _run(["git", "ls-remote", "origin", f"refs/heads/{branch}"], root).decode().split()
    if not remote_lines or head != tracking or head != remote_lines[0]:
        raise ValueError("Local, tracking and GitHub commits do not match; email is blocked")
    _, editions, library = _audit_publication(root, config, on_progress=on_progress)
    contents = _finished_files(day, root, manifest)
    contents.update(library)
    for key, metadata in editions.items():
        if metadata.get("revision", 1) > 1:
            contents.update({f"public/reports/{key}/{name}": (root / "public/reports" / key / name).read_bytes()
                             for name in REPORT_FILES + ("publication.json",)})
    # The index and digest are committed. The same JSON is independently
    # checked over HTTPS and retained in the checkpoint alongside both.
    committed = {name: value for name, value in contents.items() if name != DOWNLOAD}
    if on_progress:
        on_progress("Committed files", 0, len(committed))
    for count, (name, expected) in enumerate(committed.items(), 1):
        _check_public_content(expected, root, config)
        actual = _run(["git", "--no-replace-objects", "show", head + ":" + name], root)
        if actual != expected:
            raise ValueError("The GitHub commit does not contain the complete current report and archive")
        if on_progress:
            on_progress("Committed files", count, len(committed))
    pages_proof = {}
    if check_live_pages:
        deployed = _verified_push_run(repository, branch, workflow, head, root)
        base_url = _pages_url(repository)
        _verify_live_pages(base_url, contents, on_progress=on_progress)
        pages_proof = {"pages_url": base_url, "pages_verified_at": now()}
    # A rerun can replace a deployment while the live files or local seal are being checked.
    if verify_report(day, root, on_progress=on_progress) != manifest:
        raise ValueError("The report seal changed during sync verification")
    push_run = _verified_push_run(repository, branch, workflow, head, root)
    if check_live_pages and any(push_run[k] != deployed[k] for k in ("databaseId", "attempt")):
        raise RuntimeError("The Pages deployment changed during verification. Recheck Actions before record-sync.")
    final_remote = _run(["git", "ls-remote", "origin", f"refs/heads/{branch}"], root).decode().split()
    if (not final_remote or final_remote[0] != head
            or _run(["git", "rev-parse", "HEAD"], root).decode().strip() != head
            or _run(["git", "status", "--porcelain"], root).strip()):
        raise ValueError("The project or GitHub changed during verification; email is blocked")
    return {"repository": repository, "branch": branch, "commit": head,
            "ci_run_id": push_run["databaseId"], "ci_run_attempt": push_run["attempt"], "ci_url": push_run["url"],
            "public_files_sha256": {name: _digest(value) for name, value in contents.items()},
            **pages_proof}


def record_sync(day, root=ROOT, *, on_progress=None):
    root = Path(root).resolve()
    day = report_date(day)
    with locked(root):
        manifest = verify_report(day, root, on_progress=on_progress)
        verified = _verified_remote(day, root, manifest, load_config(root), check_live_pages=True,
                                    on_progress=on_progress)
        receipt = dict(verified, report_date=day, status="synced", verified_at=now(),
            report_sha256=manifest["sha256"][f"reports/{day}/report.html"],
            report_url=f'https://github.com/{verified["repository"]}/blob/{verified["branch"]}/public/reports/{day}/report.md')
        path = root / "state/publications" / (day + ".json")
        prior = read_json(path)
        if prior and any(prior.get(k) != receipt[k] for k in ("commit", "ci_run_id", "ci_run_attempt")):
            previous = path.read_bytes()
            history = root / "state/publication_history" / day / (_digest(previous) + ".json")
            if history.exists() and history.read_bytes() != previous:
                raise ValueError("Publication history conflicts with the existing checkpoint; preserve it")
            write_text(history, previous.decode("utf-8"))
        write_json(path, receipt)
        return receipt


def verify_sync(day, root=ROOT, *, on_progress=None):
    """Read-only verification; caller may hold the process lock before delivery."""
    root = Path(root).resolve()
    day = report_date(day)
    manifest = verify_report(day, root, on_progress=on_progress)
    receipt = read_json(root / "state/publications" / (day + ".json"))
    if not receipt or receipt.get("status") != "synced":
        raise ValueError("No verified GitHub sync checkpoint for this report; run record-sync before email")
    if receipt.get("report_sha256") != manifest["sha256"][f"reports/{day}/report.html"]:
        raise ValueError("GitHub sync checkpoint belongs to a different report")
    verified = _verified_remote(day, root, manifest, load_config(root), on_progress=on_progress)
    for field in ("repository", "branch", "commit", "public_files_sha256"):
        if receipt.get(field) != verified[field]:
            raise ValueError("GitHub sync checkpoint is stale; verify and record the current publication")
    if (receipt.get("pages_url") != _pages_url(verified["repository"])
            or not receipt.get("pages_verified_at")
            or receipt.get("ci_run_id") != verified["ci_run_id"]
            or type(receipt.get("ci_run_attempt")) is not int
            or receipt["ci_run_attempt"] != verified["ci_run_attempt"]):
        raise ValueError("GitHub sync checkpoint lacks current live Pages verification; run record-sync")
    return receipt
