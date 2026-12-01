"""Retry incomplete search tasks while keeping their primary observations."""

from contextlib import ExitStack
from pathlib import Path
import re
from tempfile import mkdtemp
from urllib.parse import parse_qs, urlparse

from .client import Client
from .configuration import load_config
from .coverage import verify_search
from .discovery import model_search, model_search_url, normalize_repo, priority_score, repository_search, update_discovery_catalog
from .planning import plan_digest, search_id
from .storage import ROOT, locked, read_json, report_date, sha256, write_json


def _targets(plan, discovery):
    repositories = {record["search_id"]: record for record in discovery["coverage"]
                    if record["provider"] == "github"}
    models = {record["category"]: record for record in discovery["coverage"]
              if record["provider"] == "huggingface"}
    for index, spec in enumerate(plan["queries"]):
        original = repositories[search_id(spec)]
        if original["status"] in {"failed", "partial"}:
            yield f"github-{index:04d}", index, spec, original
    for index, pipeline in enumerate(plan["huggingface_pipelines"]):
        original = models[pipeline]
        if original["status"] == "failed":
            yield f"huggingface-{index:04d}", index, pipeline, original


def _check_observation(observation, original):
    fields = ("provider", "category", "url")
    statuses = {"ok", "failed"}
    if original["provider"] == "github":
        fields += ("search_id", "query", "pages_requested")
        statuses.add("partial")
    if (not isinstance(observation, dict) or observation.get("status") not in statuses
            or any(observation.get(field) != original.get(field) for field in fields)):
        raise ValueError("A retry does not match the original search task")


def _source_files(folder, observation):
    queries = folder / "queries"
    paths = sorted(queries.glob("*.json"))
    expected = (observation["pages_collected"] if observation["provider"] == "github"
                else int(observation["status"] == "ok"))
    if len(paths) != expected or any(path.is_symlink() or not path.is_file() for path in paths):
        raise ValueError("A retry is missing its archived source responses")
    return paths


def _read_attempt(target, original):
    result = read_json(target / "result.json")
    if not isinstance(result, dict) or result.get("initial_status") != original["status"]:
        raise ValueError("Invalid saved search retry receipt")
    name = result.get("attempt")
    if not isinstance(name, str) or not re.fullmatch(r"attempt-[a-z0-9_]{8}", name):
        raise ValueError("Invalid saved search retry directory")
    observation = result.get("observation")
    _check_observation(observation, original)
    attempt = target / name
    if attempt.is_symlink() or (attempt / "queries").is_symlink() or not attempt.is_dir():
        raise ValueError("Invalid saved search retry directory")
    paths = _source_files(attempt, observation)
    if result.get("source_sha256") != {path.name: sha256(path) for path in paths}:
        raise ValueError("An archived search retry response has changed")
    return observation, paths


def _record_attempt(client, target, index, spec, original, cutoff, config):
    target.mkdir(parents=True, exist_ok=True)
    # A process interrupted before recording its result leaves its responses here.
    attempt = Path(mkdtemp(prefix="attempt-", dir=target))
    if original["provider"] == "github":
        observation, _ = repository_search(client, spec, cutoff, attempt, index, config["items_per_query"])
    else:
        limit = config.get("model_items_per_pipeline", 10)
        full = original["url"] == model_search_url(spec, limit, full=True)
        observation, _ = model_search(client, spec, cutoff, attempt, limit, full=full)
    _check_observation(observation, original)
    paths = _source_files(attempt, observation)
    write_json(target / "result.json", {
        "initial_status": original["status"], "attempt": attempt.name, "observation": observation,
        "source_sha256": {path.name: sha256(path) for path in paths},
    })
    return observation, paths


def _retain_repositories(candidates, observation, paths):
    source = "Search retry: " + observation["query"]
    for path in paths:
        for repo in read_json(path).get("items", []):
            if repo.get("private"):
                continue
            item = normalize_repo(repo)
            candidate = candidates.setdefault(item["id"], item)
            category = observation["category"]
            if category not in candidate["categories"]:
                candidate["categories"].append(category)
            if source not in candidate["discovered_by"]:
                candidate["discovered_by"].append(source)


def retry_search(day=None, root=ROOT, client=None, *, on_progress=None):
    """Record one supplemental retry per failed or partial task in an open edition."""
    root = Path(root).resolve()
    day = report_date(day, load_config(root)["timezone"])
    folder = root / "research" / day
    archive = folder / "evidence" / "search-retry"
    with locked(root), ExitStack() as resources:
        if ((root / "reports" / day / "manifest.json").exists()
                or (root / "state" / "deliveries" / (day + ".json")).exists()):
            raise ValueError("Search retries require an unsealed edition without a delivery record")
        discovery = read_json(folder / "discovery.json")
        verify_search(day, root, discovery)
        plan = read_json(folder / "queries/search-plan.json")
        config = read_json(folder / "queries/config-snapshot.json")
        targets = list(_targets(plan, discovery))
        identity = {
            "report_date": day,
            "observation_sha256": plan_digest({
                "plan": discovery["search_plan_sha256"], "window_start": discovery["window_start"],
                "coverage": discovery["coverage"], "config_sha256": sha256(folder / "queries/config-snapshot.json"),
            }),
            "targets": [key for key, _, _, _ in targets],
        }
        counts = {provider: dict(attempted=0, successful=0, partial=0, failed=0, bounded=0)
                  for provider in ("github", "huggingface")}
        summary = {**identity, "providers": counts, "repository_candidates": 0,
                   "model_cards": 0, "receipt": None}
        plan_path, summary_path = archive / "plan.json", archive / "summary.json"
        if not archive.resolve().is_relative_to(folder) or any(
                path.is_symlink() for path in (archive, plan_path, summary_path)):
            raise ValueError("Search retry evidence must stay inside the current observation")
        if plan_path.exists() and read_json(plan_path) != identity:
            raise ValueError("The saved retry plan differs from the original observation")
        if not plan_path.exists() and (summary_path.exists() or any(archive.glob("*/result.json"))):
            raise ValueError("The saved search retry plan is missing")
        if not targets:
            return summary

        for _, _, spec, original in targets:
            if original["provider"] == "github":
                label, limit = "per_page", config["items_per_query"]
            else:
                label, limit = "limit", config.get("model_items_per_pipeline", 10)
            if parse_qs(urlparse(original["url"]).query).get(label) != [str(limit)]:
                raise ValueError("Retry limits differ from the original search request")
            if original["provider"] == "huggingface" and original["url"] not in (
                    model_search_url(spec, limit), model_search_url(spec, limit, full=True)):
                raise ValueError("Retry URL differs from the recorded model task")
        if not plan_path.exists():
            write_json(plan_path, identity)

        candidates = {}
        if on_progress:
            on_progress("Search retries", 0, len(targets))
        for completed, (key, index, spec, original) in enumerate(targets, 1):
            target = archive / key
            if target.is_symlink() or (target / "result.json").is_symlink():
                raise ValueError("Invalid search retry receipt path")
            if (target / "result.json").exists():
                observation, paths = _read_attempt(target, original)
            else:
                if client is None:
                    client = Client(reuse_github_connection=True)
                    resources.callback(client.close)
                observation, paths = _record_attempt(
                    client, target, index, spec, original, discovery["window_start"], config)
            provider = observation["provider"]
            count = counts[provider]
            count["attempted"] += 1
            outcome = "successful" if observation["status"] == "ok" else observation["status"]
            count[outcome] += 1
            count["bounded"] += bool(observation.get("truncated"))
            if provider == "github":
                _retain_repositories(candidates, observation, paths)
            else:
                summary["model_cards"] += observation["sampled"]
            if on_progress:
                on_progress("Search retries", completed, len(targets))

        summary.update(repository_candidates=len(candidates), receipt=str(summary_path.relative_to(root)))
        if summary_path.exists() and read_json(summary_path) != summary:
            raise ValueError("Saved search retry summary disagrees with the recorded attempts")
        for item in candidates.values():
            item.update(discovery_priority=priority_score(item), novelty="not-yet-reviewed")
        if candidates:
            update_discovery_catalog(root, day, candidates.values(), supplemental=True)
        if not summary_path.exists():
            write_json(summary_path, summary)
        return summary
