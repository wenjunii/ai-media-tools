import argparse
import json


def main():
    parser = argparse.ArgumentParser(description='Manual local PC demo production; publishing disabled')
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('setup')
    sub.add_parser('doctor')
    sub.add_parser('status', help='Inspect the local installation and latest draft; no downloads or inference')
    sub.add_parser('audit-git', help='Check staged PC source and local settings before a requested sync')
    library = sub.add_parser('check-library', help='Check the offline library and pinned app profile without setup')
    library.add_argument('--library-file', help='Check this local JSON instead of the embedded checkout snapshot')
    for action in ('run', 'preflight'):
        command = sub.add_parser(action, help=('Produce a local draft' if action == 'run'
                                             else 'Check local inputs and dependencies without inference or downloads'))
        command.add_argument('--storyboard', help='Edited local storyboard JSON; the supported six-scene template is validated')
        command.add_argument('--input', dest='input_image', help='Local opaque PNG/JPEG artwork, 64–1024 pixels per side; preserved unchanged')
        command.add_argument('--library-file', help='Local JSON override for the verified offline library embedded in public/index.html')
        if action == 'run':
            command.add_argument('--gpu-id', type=int, default=-1, help='-1 lets the official app select a Vulkan GPU')
        else:
            command.add_argument('--json', action='store_true')
    for action, help_text in (
            ('revise', 'Make a new draft from preserved app output without inference or downloads'),
            ('preview', 'Preview revision stills and speech without encoding video'),
            ('compare', 'Inspect a saved upscale and select detail crops for a revision offline')):
        command = sub.add_parser(action, help=help_text)
        command.add_argument('--run', help='Source run; defaults to the latest completed draft')
        command.add_argument('--storyboard', help='Edited storyboard JSON; defaults to the source run storyboard')
        if action == 'revise':
            command.add_argument('--preview-directory', help='Use a ready local preview instead of --run and --storyboard')
            command.add_argument('--check', action='store_true', help='Check saved evidence and render dependencies without creating a revision')
    history = sub.add_parser('history', help='List local completed and failed runs')
    history.add_argument('--limit', type=int, default=20)
    history.add_argument('--json', action='store_true')
    verify = sub.add_parser('verify')
    verify.add_argument('--run', help='Run directory; defaults to the latest completed local draft')
    package = sub.add_parser('package', help='Create a local creator-review package from a verified draft')
    package.add_argument('--run', help='Source run; defaults to the latest completed draft')
    package_check = sub.add_parser('check-package', help='Check a review package against its saved file hashes')
    package_check.add_argument('--package-directory', help='Package to check; defaults to the latest local export')
    review = sub.add_parser('review', help='Check or import a creator review for its saved draft')
    review.add_argument('--run', help='Expect this run directory; defaults to the run named in the review file')
    review.add_argument('--review-file', required=True, help='review.json downloaded from the local package review page')
    review.add_argument('--check', action='store_true', help='Validate the file and show its matching draft without importing')
    args = parser.parse_args()
    if args.action == 'preflight':
        from .preflight import inspect_preflight, format_preflight
        result = inspect_preflight(args.storyboard, args.input_image, args.library_file)
        print(json.dumps(result, indent=2) if args.json else format_preflight(result))
        if not result['passed']:
            raise SystemExit(2)
    elif args.action == 'check-library':
        from .common import ROOT, read_json
        from .library import inspect_library
        try:
            tool_id = read_json(ROOT / 'runtime.lock.json')['app']['library_id']
            result = inspect_library(tool_id, args.library_file)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
            parser.exit(2, f'Library check blocked. {error}\n')
        print(json.dumps({'passed': True, **result}, indent=2))
    elif args.action == 'status':
        from .status import local_status
        print(json.dumps(local_status(), indent=2))
    elif args.action == 'history':
        from .history import local_history, format_history
        result = local_history(args.limit)
        print(json.dumps(result, indent=2) if args.json else format_history(result))
    elif args.action == 'audit-git':
        from .audit import audit_git
        try:
            print(json.dumps(audit_git(), indent=2))
        except ValueError as error:
            parser.exit(2, f'PC source audit blocked. {error}\n')
    elif args.action == 'package':
        from .common import resolve_run
        from .package import export_package
        print(json.dumps(export_package(resolve_run(args.run)), indent=2))
    elif args.action == 'check-package':
        from .package import check_package
        try:
            result = check_package(args.package_directory)
        except (OSError, ValueError, RuntimeError) as error:
            parser.exit(2, f'Package check error. {error}\n')
        print(json.dumps(result, indent=2))
        if not result['passed']:
            raise SystemExit(2)
    elif args.action == 'review':
        from .creator_review import import_creator_review
        try:
            result = import_creator_review(args.run, args.review_file, check_only=args.check)
        except (OSError, ValueError, TypeError, KeyError, RuntimeError) as error:
            parser.exit(2, f'Creator review error. {error}\n')
        print(json.dumps(result, indent=2))
    elif args.action == 'setup':
        from .setup_runtime import setup
        setup()
    elif args.action == 'doctor':
        from .setup_runtime import doctor
        print(json.dumps(doctor(), indent=2))
    elif args.action == 'run':
        from .pipeline import run_demo
        print(run_demo(args.gpu_id, args.storyboard, args.input_image, args.library_file))
    elif args.action == 'compare':
        from .common import resolve_run
        from .compare import export_comparison
        try:
            result = export_comparison(resolve_run(args.run), args.storyboard)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
            parser.exit(2, f'Comparison blocked. {error}\n')
        print(json.dumps(result, indent=2))
    elif args.action == 'preview':
        from .common import resolve_run
        from .preview import preview_revision
        try:
            result = preview_revision(resolve_run(args.run), args.storyboard)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
            parser.exit(2, f'Preview blocked. {error}\n')
        print(json.dumps(result, indent=2))
        if result['status'] == 'timing_blocked':
            parser.exit(2, f'{result["timing_error"]}\nListen to the clips in {result["preview_page"]}\n')
    elif args.action == 'revise':
        from .revisions import inspect_revision, revise_demo
        if args.check:
            try:
                result = inspect_revision(args.run, args.storyboard, preview_directory=args.preview_directory)
            except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
                parser.exit(2, f'Revision check blocked. {error}\n')
            print(json.dumps(result, indent=2))
            if not result['passed']:
                raise SystemExit(2)
        else:
            try:
                print(revise_demo(args.run, args.storyboard, preview_directory=args.preview_directory))
            except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
                parser.exit(2, f'Revision failed. {error}\n')
    elif args.action == 'verify':
        from .verify import verify_run
        from .common import resolve_run
        print(json.dumps(verify_run(resolve_run(args.run)), indent=2))


if __name__ == '__main__':
    main()
