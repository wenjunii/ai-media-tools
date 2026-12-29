"""Composable commands for the daily research agent and local inspection."""

import argparse
import json
from pathlib import Path
import shutil
import sys

from . import delivery
from .discovery import add_repository, collect, review_license
from .external import add_project
from .configuration import load_config
from .coverage import plan_summary, review_backlog, verify_search
from .planning import read_search_plan, search_plan
from .publication import audit_publication, export_report, rebuild_library, record_sync, verify_public_archive, verify_sync
from .report import build, verify_report
from .search_retry import retry_search
from .status import report_status
from .storage import ROOT, read_json, report_date
from .updates import export_update, prepare_update, update_workspace
from .quality import CHECKS, TIERS, audit_existing, quality_backlog, record_quality_reviews
from .weekly import weekly_quality
from .cleanup import cleanup


def _print_progress(phase, completed, total):
    print(f"{phase} {completed}/{total}", file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description="Open-ended open-source AI discovery for all digital media")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "discover", "retry-search", "verify-search", "status", "verify", "export-report",
                 "record-sync", "verify-sync", "prepare-email", "mark-uncertain"):
        command = sub.add_parser(name)
        command.add_argument("--date")
        if name in {"plan", "discover"}:
            command.add_argument("--plan", type=Path, help="Additional daily fields and queries")
        if name in {"discover", "retry-search", "status", "verify", "record-sync", "verify-sync"}:
            command.add_argument("--progress", action="store_true", help="Print phase counts to stderr")
        if name == "plan":
            command.add_argument("--full", action="store_true")
        if name in {"plan", "discover", "verify-search", "status", "verify"}:
            help_text = "Inspect a prepared or published update revision" if name == "status" else "Prepared same-day update revision"
            command.add_argument("--revision", type=int, help=help_text)
    for name in ("prepare-update", "export-update"):
        command = sub.add_parser(name)
        command.add_argument("--date")
        command.add_argument("--revision", type=int, default=2)
    command = sub.add_parser("review-backlog")
    command.add_argument("--full", action="store_true")
    command.add_argument("--date")
    command.add_argument("--revision", type=int)
    command = sub.add_parser("quality-backlog", help="Evidence gaps across published tools, including full profiles")
    output_mode = command.add_mutually_exclusive_group()
    output_mode.add_argument("--full", action="store_true")
    output_mode.add_argument("--shortlist", action="store_true",
                             help="Print matching IDs in the library's saved-tools JSON format")
    command.add_argument("--follow-up", action="store_true",
                         help="Focus on unverified profiles with independent use and documented operating requirements")
    command.add_argument("--check", choices=CHECKS, help="Show tools still needing this evidence check")
    command.add_argument("--tier", choices=TIERS, help="Filter the current quality tier")
    command.add_argument("--sort", choices=("priority", "oldest"), default="priority")
    command = sub.add_parser("weekly-quality", help="Read-only weekly source-review coverage for every library tool")
    command.add_argument("--date")
    command.add_argument("--full", action="store_true", help="Include every pending tool and all six recheck actions")
    command.add_argument("--require-complete", action="store_true",
                         help="Exit 1 unless every current library entry has a cited source review this week")
    command = sub.add_parser("audit-existing-quality", help="Reassess published records without changing dated editions")
    command.add_argument("--date", required=True)
    command = sub.add_parser("record-quality-reviews", help="Preview a cited review batch; --apply merges it into library curation")
    command.add_argument("--file", type=Path, required=True, help="JSON batch of reviews bound to the latest published records")
    command.add_argument("--apply", action="store_true", help="Apply all validated reviews atomically; the default preview writes nothing")
    command = sub.add_parser("build")
    command.add_argument("--editorial", required=True, type=Path)
    command.add_argument("--revision", type=int)
    command = sub.add_parser("record-delivery")
    command.add_argument("--date")
    command.add_argument("--message-id", required=True)
    command.add_argument("--reconciled", action="store_true")
    sub.add_parser("doctor")
    command = sub.add_parser("audit-publication")
    command.add_argument("--progress", action="store_true", help="Print phase counts to stderr")
    archive = sub.add_parser("verify-public-archive")
    archive.add_argument("--write-download", action="store_true",
                         help="Restore a missing library.json after verifying the complete archive")
    sub.add_parser("build-library")
    command = sub.add_parser("cleanup", help="Preview disposable local files; preserve sealed research and receipts")
    command.add_argument("--date")
    command.add_argument("--progress", action="store_true", help="Print phase counts to stderr")
    command.add_argument("--apply", action="store_true", help="Delete only proven disposable files under the idle lock")
    command.add_argument("--full", action="store_true", help="Include candidate paths and retained-source proofs")
    command = sub.add_parser("add-repository")
    command.add_argument("repository")
    command.add_argument("--categories", nargs="+", required=True)
    command.add_argument("--date")
    command.add_argument("--revision", type=int)
    command = sub.add_parser("review-license")
    command.add_argument("repository")
    command.add_argument("--spdx", required=True)
    command.add_argument("--note", required=True)
    command.add_argument("--date")
    command.add_argument("--revision", type=int)
    command = sub.add_parser("add-project")
    command.add_argument("--metadata", type=Path, required=True)
    command.add_argument("--date")
    command.add_argument("--revision", type=int)
    args = parser.parse_args()
    progress = _print_progress if getattr(args, "progress", False) else None
    try:
        config = load_config(ROOT)
        requested_day = getattr(args, "date", None)
        if args.command == "build":
            requested_day = read_json(args.editorial)["report_date"]
        day = report_date(requested_day, config["timezone"])
        root = ROOT
        if getattr(args, "revision", None) is not None and args.command not in {"prepare-update", "export-update", "status"}:
            root = update_workspace(day, args.revision, ROOT)
            config = load_config(root)
        if args.command == "plan":
            plan = search_plan(config, day, read_search_plan(args.plan) if args.plan else None)
            output = plan if args.full else plan_summary(plan)
        elif args.command == "review-backlog":
            output = review_backlog(root)
            if not args.full:
                output.pop("items")
                output["candidate_catalog"] = str(root / "state/discovery_catalog.json")
        elif args.command == "verify-search":
            output = verify_search(day, root)
        elif args.command == "retry-search":
            output = retry_search(day, root, on_progress=progress)
        elif args.command == "audit-existing-quality":
            output = audit_existing(root, day)
        elif args.command == "quality-backlog":
            output = quality_backlog(root, check=args.check, tier=args.tier, sort=args.sort, follow_up=args.follow_up)
            if args.shortlist:
                output = {"format": "ai-media-scout-shortlist", "version": 1,
                          "tool_ids": sorted(item["id"] for item in output["items"])}
            elif not args.full:
                output.pop("items")
        elif args.command == "weekly-quality":
            output = weekly_quality(root, day)
            if not args.full:
                output.pop("items")
        elif args.command == "record-quality-reviews":
            output = record_quality_reviews(root, args.file, apply=args.apply)
        elif args.command == "discover":
            result = collect(day, root=root, plan_path=args.plan,
                             on_progress=progress)
            output = {"report_date": day, "repositories": len(result["candidates"]),
                      "model_candidates": len(result["model_watchlist"]), "warnings": result["warnings"],
                      "discovery_file": str(root / "research" / day / "discovery.json")}
            output["search_coverage"] = verify_search(day, root, discovery=result, require_expanded=False)
            if "request_usage" in result:
                output["request_usage"] = result["request_usage"]
        elif args.command == "build":
            output = build(args.editorial, root)
        elif args.command == "verify":
            output = verify_report(day, root, on_progress=progress)
        elif args.command == "prepare-update":
            output = {"report_date": day, "revision": args.revision,
                      "workspace": str(prepare_update(day, args.revision))}
        elif args.command == "export-update":
            output = export_update(day, args.revision)
        elif args.command == "export-report":
            output = export_report(day)
        elif args.command == "audit-publication":
            output = audit_publication(root, on_progress=progress)
        elif args.command == "verify-public-archive":
            output = verify_public_archive(write_download=args.write_download)
        elif args.command == "build-library":
            output = rebuild_library()
        elif args.command == "cleanup":
            output = cleanup(day, root, apply=args.apply, on_progress=progress)
            if not args.full:
                output.pop("candidates")
                output.pop("proofs")
        elif args.command == "record-sync":
            output = record_sync(day, root, on_progress=progress)
        elif args.command == "verify-sync":
            output = verify_sync(day, root, on_progress=progress)
        elif args.command == "prepare-email":
            output = delivery.prepare(day)
        elif args.command == "record-delivery":
            output = delivery.record(day, args.message_id, reconciled=args.reconciled)
        elif args.command == "mark-uncertain":
            output = delivery.uncertain(day)
        elif args.command == "add-repository":
            item = add_repository(args.repository, args.categories, day, root)
            output = {key: item.get(key) for key in ("id", "repository", "code_license", "readme_path", "novelty")}
        elif args.command == "review-license":
            output = review_license(args.repository, args.spdx, args.note, day, root)
        elif args.command == "add-project":
            item = add_project(args.metadata, day, root)
            output = {key: item.get(key) for key in ("id", "url", "code_license", "readme_path", "novelty")}
        elif args.command == "status":
            output = report_status(day, ROOT, args.revision, on_progress=progress)
        else:
            output = {"python": sys.version.split()[0], "github_cli_available": bool(shutil.which("gh")),
                      "recipient": config["recipient"], "timezone": config["timezone"],
                      "daily_time": config["daily_time"], "categories": len(config["categories"]),
                      "scope": config.get("scope"), "max_profiles": config.get("max_profiles"),
                      "github_sync": config.get("github_sync"),
                      "weekly_quality_review": config.get("weekly_quality_review", {"enabled": False}),
                      "synthesis": "Codex research agent; no additional model API key required",
                      "delivery": "Connected Gmail plugin; no password stored in this project"}
        print(json.dumps(output, ensure_ascii=False, indent=2))
        if args.command == "weekly-quality" and args.require_complete:
            # Empty, disabled and future schedules are not completed reviews.
            # Keep the coverage JSON available when the completion check fails.
            return 0 if output["state"] == "complete" else 1
        if args.command == "cleanup" and output["status"] == "partial":
            return 1
        return 0
    except (ValueError, RuntimeError, OSError, KeyError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
