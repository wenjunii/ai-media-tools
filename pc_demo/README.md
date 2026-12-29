# PC demo production MVP

Manual, local video production in the shared AI Media Scout repository. The Mac
continues to own research, library/report publication, scheduling, and email.
Read [the brief](../PROJECT_BRIEF.md) and [PC instructions](AGENTS.md).

This MVP runs the official portable Real-ESRGAN application on your local artwork
or a reproducible original illustration, then makes a 45-second vertical draft from its actual
output. It includes six scenes: result, input, comparison, process, practical use,
and limitation. There is no scheduler, social API client, or uploader.

## Installed app and daily manual use

Real-ESRGAN is installed on the tested PC as the official **20220424 portable
Windows CLI** (upstream release `v0.2.5.0`), with the `realesrgan-x4plus-anime`
model. The executable lives at
`.local/apps/realesrgan-20220424/realesrgan-ncnn-vulkan.exe`. No desktop GUI or
system-wide installation is required. [The run and recovery notes](MVP_RESULT.md)
record the actual run and its limitations.

From the repository root in PowerShell:

```powershell
.\pc_demo\demo.ps1 status
.\pc_demo\demo.ps1 history
.\pc_demo\demo.ps1 preflight
.\pc_demo\demo.ps1 run
.\pc_demo\demo.ps1 verify
```

`status` checks the installed app/model hashes and the latest draft's saved
evidence without downloading or running the app. It distinguishes an absent or
damaged installation from verified files. It also reports whether saved playback
and visual review belong to the current video bytes. `verify` defaults to the
latest completed draft and reruns full media checks. An existing matching manual
review is preserved; a changed video requires a new review. The PowerShell
launcher saves its own output logs under `.local/launcher-logs/`.

## Check readiness before spending GPU time

`preflight` checks the installed app/model hashes, isolated Python/Pillow,
FFmpeg/FFprobe hashes, PowerShell availability, reviewed source-document hashes,
free workspace storage, the selected library profile, input artwork and the
actual render fonts and text widths. It lists independent blockers together,
with a suggested fix for each. It does not download, repair, synthesize speech,
run the app, create a run or change the latest-draft pointer.

```powershell
.\pc_demo\demo.ps1 preflight
# Check the same optional inputs you intend to use for a new run:
.\pc_demo\demo.ps1 preflight -InputImage "C:\Art\my illustration.png" -Storyboard ".\pc_demo\.local\storyboard.local.json"
# A supplied local research snapshot and structured result are also supported:
.\pc_demo\demo.ps1 preflight -LibraryFile "C:\Scout exports\library.json" -Json
```

Use the same options with `run` after resolving any blockers. A blocked check
returns Python exit code 2; the PowerShell launcher reports failure and preserves
its output logs. Without an installed virtual environment, the launcher uses the
existing system Python to explain setup problems. The standalone Python check is
read-only; only the launcher creates its usual logs.

`run` repeats the production checks before GPU inference, so a previous pass
cannot hide changed dependencies or an oversized caption. A failed production
check keeps the new run's inputs, storyboard, library evidence, failure log and
`qa/preflight.json`. `revise` checks rendering dependencies before narration;
new renders save `qa/render-preflight.json`. Earlier successful drafts remain
available. Edited eyebrows, titles and captions must fit the same font sizes and
safe widths used by the compositor.

After those checks, `run` synthesizes the six narration lines and measures the
actual audio before launching Real-ESRGAN. Each line has up to 7.15 seconds in its
7.5-second scene. If a line runs long, the error identifies the scene and its
measured duration. Edit that line in the storyboard and run again.
`audio/timings.json` records all six measurements, including on a timing failure.

The 2 GiB free-space reserve is a wrapper policy, not an upstream requirement or
a prediction of every run's storage needs. A passing preflight does not test the
Vulkan device, speech voices, spoken timing or actual media-tool execution. The
real run still needs full video verification and creator listening/review. The
library result identifies the saved profile edition without claiming freshness.

## Check the offline library

After a sync, check the library from the repository root. This works before
app setup with Python and the standard library. It needs no GPU or network.

```powershell
.\pc_demo\demo.ps1 check-library
# Inspect a separate JSON file, including an earlier run's evidence.
.\pc_demo\demo.ps1 check-library -LibraryFile "C:\Scout exports\library.json"
```

The default check decodes `public/index.html`, compares the JSON with
`public/library.sha256` and requires the complete Real-ESRGAN profile selected
by the runtime lock. It never executes page scripts or creates a run.
`status` only checks for the presence of the two library files.

| Result | How to read it |
| --- | --- |
| `latest_edition`, `edition_age_days` | Newest report date in the snapshot and days since that date on this PC. Both are null if a usable date is missing. |
| `profile_edition`, `tool_count` | The selected app's profile can predate the latest report. The count covers all library tools. |
| `source_kind`, `checksum_verified` | An embedded snapshot must match the checkout checksum. A supplied JSON file has no independent checksum check. |
| `sha256`, `bytes`, `byte_limit` | Hash and size of the decoded or supplied JSON and the maximum accepted JSON size in bytes. |

A missing page or checksum blocks the default check even if an older
`public/library.json` is present. Use `-LibraryFile` to select a known local
copy explicitly. A bad checksum, a missing profile or an unreadable file
returns Python exit code 2. The PowerShell launcher keeps its usual logs.
The check cannot establish whether a newer edition is available online.

## Routine use without GitHub requests

After setup, `preflight`, `run`, `compare`, `preview`, `revise`, `verify`, `package`, `check-package`,
`review`, `status` and `history` use local files and do not fetch GitHub data.
`preflight` and `run` repeat the same library checks. Each new inference run
preserves the exact JSON bytes and selected profile. Its
`evidence/library-origin.json` records the source, hash, checksum status and
edition details at capture time. A missing or invalid snapshot stops the run
before inference.

Use a local copy of the Mac's published library when needed:

```powershell
.\pc_demo\demo.ps1 run -LibraryFile "C:\Scout exports\library.json"
```

This changes only that run's reference input. It does not overwrite the repository
library or execute instructions in a profile. The PC loader accepts a search
page up to 128 MiB and up to 256 MiB of decoded or separately supplied JSON.
These size limits apply to the PC reader. They place no quota on research.
Refresh the local snapshot through an occasional source sync or a deliberate
file transfer. Older snapshots remain usable and are never described as fresh
research. Revisions keep their original inference evidence.

The first setup still needs the reviewed official downloads. Later setups reuse
matching app archives and wheels, plus source documents whose saved hashes, URLs
and runtime lock match the previous setup receipt. Missing, changed or unverifiable
documents are fetched again during setup. Routine demos do not run setup for you.

Git keeps source history on the PC without contacting GitHub. PC improvements,
tests and commits stay local by default. Batch a source push/PR when you explicitly
request sync. The Mac keeps its existing research, public-library publication and
email workflow, including required publication checks. See the shared
[GitHub usage policy](../docs/GITHUB_USAGE.md#pc-demo-production).

## Package a draft for creator review

```powershell
.\pc_demo\demo.ps1 package
.\pc_demo\demo.ps1 check-package
$package = (Get-Content .\pc_demo\.local\latest-package.json -Raw | ConvertFrom-Json).directory
Start-Process -FilePath (Join-Path $package 'review.html')
```

`package` requires a current automated verification pass. It creates a new folder
under `.local/packages/` with the unchanged MP4, spoken subtitles in SRT and
WebVTT, a transcript, an offline review page, instructions and a file-hash
manifest. It does not rerun inference or re-encode the video. Only a successful
export updates `.local/latest-package.json`; earlier packages and failed attempts
remain available. Add `-RunDirectory` to package an older verified run.

`check-package` compares all six exported files to `package.json` and reports
each result, the run ID and the video hash. It reads the latest export by default.
To check an older or transferred folder, keep the manifest with the files and
pass the folder explicitly. The copied folder contains everything the check needs
from the original export.

```powershell
.\pc_demo\demo.ps1 check-package -PackageDirectory "D:\Review Copies\Real-ESRGAN"
# Equivalent Python command from the repository root
python -m pc_demo check-package --package-directory "D:\Review Copies\Real-ESRGAN"
```

A missing or changed file is named in the result and returns Python exit code 2.
The check leaves the tested folder and the source run intact.

Open `review.html`, play the whole video, inspect its visual claims and captions,
and listen to the narration. Use **Show spoken captions** for the optional
subtitles. Mark the checks you completed, choose **Review passed** or
**Needs changes**, add notes if helpful, and save `review.json`. Passing requires
all four checks; **Needs changes** can be saved with incomplete checks.

Check or import the downloaded file from PowerShell at the repository root.

```powershell
# Optional preview of the matching run and decision.
.\pc_demo\demo.ps1 review -ReviewFile "$env:USERPROFILE\Downloads\review.json" -Check
.\pc_demo\demo.ps1 review -ReviewFile "$env:USERPROFILE\Downloads\review.json"
.\pc_demo\demo.ps1 status
.\pc_demo\demo.ps1 history
```

The review file selects the saved run it names, even when a newer draft exists.
Use `-RunDirectory` to require a specific run. Both modes require a current
automated pass and matching run ID, video hash and storyboard hash. `-Check`
shows the matched directory and proposed decision without saving feedback.
Imported feedback is saved in `qa/creator-review.json`;
replaced reviews are retained under `qa/creator-review-history/`. Use `history`
to see the status of an older draft and `status` for the latest draft. They report
`pending`, `passed`, `needs_changes`, `stale` or `invalid` separately from the
automated checks and agent playback evidence. Revisions need a new creator review.
The review is your recorded judgment, not proof of rights or publishing approval.

The package excludes original images, model/runtime files, raw logs and machine
inventory. The video, title and subtitles still contain your creative material.
Inspect the package before transferring it to another device. Copies are local
snapshots: later edits or reviews do not update an existing package. Create a new
package when needed. Social publishing and scheduling remain disabled.

If your browser cannot open the folder directly, use the same local preview
approach as a run, restricted to this package:

```powershell
python -m http.server 8771 --bind 127.0.0.1 --directory "$package"
# Open http://127.0.0.1:8771/review.html; Ctrl+C stops the preview.
```

The review page was tested through this loopback preview. Direct `file://`
opening was blocked by the browser testing tool and has not been verified.

## Make a draft from your own artwork

```powershell
.\pc_demo\demo.ps1 run -InputImage "C:\Art\my illustration.png"
.\pc_demo\demo.ps1 verify
```

Use PNG or JPEG artwork you own or may use. The selected model is still
`realesrgan-x4plus-anime`, intended for illustration/anime; this feature does not
install a photo, face or video model. Omit `-InputImage` to run the original
controlled 256×256 demonstration.

The current adapter accepts one opaque, 8-bit RGB/grayscale or palette image,
**64–1024 pixels on each side, up to 20 MiB**. These are this wrapper's resource
limits, not published app minimums. Animated images, transparency, CMYK and
high-bit-depth inputs are rejected with an explanation. Export a suitable copy
with your chosen background first. Invalid input is rejected before downloads
or GPU execution. The existing output check also rejects an unexpectedly blank
or near-uniform result; inspect a failure instead of treating it as a valid demo.

The original file's exact bytes are saved as `inputs/source.png` or `source.jpg`.
A separate `inputs/input.png` applies EXIF orientation, converts an embedded
color profile to sRGB, converts to opaque RGB and removes metadata. Unprofiled
pixels are treated as sRGB. No resizing or JPEG recompression is applied to this
model input. Unsupported color profiles require an sRGB export instead of being
silently discarded. Original filenames, normalization details, dimensions and
both hashes are recorded locally. Archived originals may retain their metadata;
only the finished draft is intended for creator review/upload.

The app produces four times the input width and height. The video uses those
actual dimensions, keeps the full artwork's aspect ratio, and compares matching
square detail crops. Layout and typography are added during editing. Custom
artwork uses `storyboard-artwork.json`, with narration that makes no claim about
deliberate degradation or an unseen original master. `-Storyboard` can override
it; keep your edited claims accurate for the selected input. The same `revise`
command works with these runs and preserves both source and normalized input.
Verification checks that the normalized pixels really come from the archived
original, in addition to input/output/video hashes.

## Choose the details for scenes 3 and 6

Use `compare` to inspect the actual Real-ESRGAN output beside the same input
enlarged with bicubic interpolation. Choose a clear improvement for scene 3
and a spot where the model softened or invented detail for scene 6.

```powershell
$editor = .\pc_demo\demo.ps1 compare | ConvertFrom-Json
Start-Process -FilePath $editor.comparison_page
```

1. Drag the divider to inspect both versions at the same scale. The divider
   only affects the editor. The video keeps its own reveal and split timing.
2. Select **Comparison** or **Limitation**. Click or drag on the small artwork
   to center that scene's crop. Use the arrow keys for single pixels or hold
   Shift for ten. Change **Crop size** to zoom. **Reset scene** restores
   just that scene's starting crop.
3. Select **Save storyboard** to download a JSON copy with both selections.
   Check that the captions and narration still describe what you see.
4. Preview the saved edit. Adjust the download path if your browser
   saves elsewhere or renames repeated downloads.

```powershell
$edit = Join-Path "$HOME\Downloads" $editor.storyboard_download
$preview = .\pc_demo\demo.ps1 preview -Storyboard $edit | ConvertFrom-Json
Start-Process -FilePath $preview.preview_page
# After checking the preview, create a new revision without repeating inference.
.\pc_demo\demo.ps1 revise -PreviewDirectory (Split-Path -Parent $preview.preview_page)
```

By default, `compare` opens the latest completed draft. To start from another
draft, add `-RunDirectory` with its path from `history`. To reopen the same edit
later, use `compare -Storyboard $edit`.

New downloads include the local folder name in `detail_crops.source_run_id`.
When you pass that file to `compare`, `preview` or `revise` with `-Storyboard`,
the command uses the recorded run even if the latest draft changes. A missing
run or a conflicting `-RunDirectory` stops the command. For older files without
an ID, specify the original `-RunDirectory` or the latest draft will be used.
To check the match without rendering, use `revise -Storyboard $edit -Check`.

The self-contained HTML file in
`.local/comparisons/` includes both full-resolution images and the storyboard.
Keep it private. Creating it does not run inference, synthesize speech, select
a new draft, mark a review or upload anything.

The optional `detail_crops` field records each square as `[x, y, size]` in
output pixels from the top left. Both images use exactly that square.
The input and output hashes must match the saved inference. Use these edits
with `preview` or `revise`. For a fresh `run`, start from a storyboard without
`detail_crops`. Older storyboards retain their original framing.

## Preview a storyboard before rendering a revision

Use `preview` to see the artwork and captions and hear the Windows narration
before rendering a revision. It defaults to the latest completed draft and
its saved storyboard. Add `-RunDirectory` for an older run with successful
inference or `-Storyboard` for an edited script. You can also supply both.

```powershell
.\pc_demo\demo.ps1 preview
# To try an edit, point to your own local storyboard.
.\pc_demo\demo.ps1 preview -Storyboard ".\pc_demo\.local\storyboard.local.json"
```

Open the printed `preview_page` path in your browser. Play the 45-second
narration or select a scene to jump to it. Each still shows the frame three
seconds into the scene. Click a frame to inspect it at
1080 × 1920. The contact sheet and storyboard are also linked. The preview
uses the revision process card, which identifies the reused Real-ESRGAN output.

Each preview saves its own folder under `.local/previews/` with the storyboard,
frames, voice clips, measurements, logs and `preview.json`. Keep the folder
together. The page needs its local images and audio.

An empty clip or a line over 7.15 seconds returns Python exit code 2 and
`timing_blocked`. The page flags every affected scene and lets you play the
individual uncut clips. There is no combined track until all six fit. Shorten
long lines or check the voice for empty clips, then preview again.

To render a ready preview, pass the folder containing `preview.html`. Replace
the example timestamp with your own. The first command checks the edit. The
second creates a new MP4 in a separate run.

```powershell
$folder = ".\pc_demo\.local\previews\<timestamp>"
.\pc_demo\demo.ps1 revise -PreviewDirectory $folder -Check
.\pc_demo\demo.ps1 revise -PreviewDirectory $folder
```

`-PreviewDirectory` selects the original saved run even if a newer draft exists.
It checks the preview's saved storyboard, inference origin, input and output
hashes, and six passing speech measurements before creating a run. Use it on
its own without `-RunDirectory` or `-Storyboard`. If you change the script,
preview it again. The revision records `preview_id` in its manifest and reruns
speech synthesis, timing and video verification with the current setup.

`revise -Check` stays read-only. `preview` runs the same source and render
checks and then uses Windows speech and FFmpeg locally.
It skips inference and video encoding,
leaves the latest draft and package unchanged, and records no creator approval.
Check motion, playback and the final audio on the rendered MP4.

## Revise a video without repeating inference

Use `history` to see completed runs, failed attempts, their error messages and
local directories. It shows the newest 20 runs by default; use `-Limit 50` for
more, or `-Json` for structured output. It never downloads or executes an app.

`revise` builds a new video from a previous run's preserved input and actual
Real-ESRGAN output. It checks the original hashes and successful inference log,
then creates a new run directory with its own narration, video and verification.
The source run stays intact. A failed video assembly is also reusable if its
inference completed successfully. There is no app/model download or inference
during revision.

Use `revise -Check` to check saved inference, storyboard layout, and render
dependencies before creating a draft. It defaults to the latest completed draft
and accepts the same `-RunDirectory` and `-Storyboard` as `revise`. Its JSON
report identifies the source run, render setup and any blocked render checks.
Invalid saved evidence or storyboard files return an error before the render
checks. A blocked check returns Python exit code 2. Speech timing and video
verification run during revision, and the launcher saves its usual command logs.

```powershell
# Check the latest completed draft, then rebuild it using its saved storyboard.
.\pc_demo\demo.ps1 revise -Check
.\pc_demo\demo.ps1 revise

# Create a fresh editable copy of that storyboard:
$latest = (Get-Content .\pc_demo\.local\latest-run.json -Raw | ConvertFrom-Json).run
$edit = Join-Path '.\pc_demo\.local' ('storyboard-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '.local.json')
Copy-Item -LiteralPath (Join-Path $latest 'storyboard.json') -Destination $edit
# Edit the JSON title, scene titles, captions and narration, then check the edit.
.\pc_demo\demo.ps1 revise -Check -Storyboard $edit
.\pc_demo\demo.ps1 revise -Storyboard $edit

# To recover an older failed assembly, pass its directory from history:
# .\pc_demo\demo.ps1 revise -RunDirectory <source-run-directory> -Storyboard $edit
.\pc_demo\demo.ps1 verify
```

The supported template remains six 7.5-second scenes, 45 seconds total, at
1080x1920 and 30 fps. Keep scene kinds and timing unchanged; titles and captions
have one or two lines. The validator rejects unsupported layouts before creating
a revision. Font-width checks happen before new inference or revision narration, and spoken lines must fit
their scene without truncation. `run` also accepts `-Storyboard` for a new actual
inference with edited narration.

A revision records its parent manifest, the original inference run, inherited
failures and current editing source. Original execution evidence stays under
`evidence/inference/`, and the original command/logs are copied unchanged. Its
process card labels the reused output and retains the original measured time.
Revisions use the media tools in the current `.local/setup.json` when available.
The render preflight checks their hashes, and the new run saves the same receipt
in `evidence/setup.json` for video verification. The original inference setup
stays in `evidence/inference/setup.json`. Without a current setup receipt, the
revision uses the source run's saved receipt. The new run's `manifest.json`
records the choice in `render_setup_origin` as `local setup` or `source run`.

Previous manual review is not copied to the new video: play and inspect each new
draft, and listen before uploading. Only a successfully completed revision moves
the latest-draft pointer.

## Prerequisites and setup on a new Windows checkout

Tested host: Windows 11 Home x64, i9-12900H, RTX 3080 Ti Laptop 16 GB VRAM,
63.71 GiB system RAM, about 374 GiB free at initial inspection. Installed Python
is CPython 3.10.11 x64. This is the tested configuration, not a universal minimum.

The first version deliberately pins **Windows CPython 3.10 x64** and Pillow
11.3.0. It expects existing `python.exe`, `ffmpeg`, and `ffprobe` on PATH, Windows
Segoe UI/Consolas fonts, and an installed English US System.Speech voice. The
setup command records their identity. It does not install Python/FFmpeg globally,
update graphics drivers, or change system settings. FFmpeg must support libx264,
AAC, audio concatenation, loudnorm and ebur128. This PC's pre-existing FFmpeg
4.3.1 was tested.

From the repository root in PowerShell:

```powershell
.\pc_demo\demo.ps1 doctor
.\pc_demo\demo.ps1 setup
.\pc_demo\demo.ps1 status
.\pc_demo\demo.ps1 preflight
.\pc_demo\demo.ps1 run
```

The application selects a Vulkan device automatically by default. To choose
one manually, check the device list in a recent `logs/inference.stderr.log`
from this PC, then pass its index as `-GpuId`. Device numbers can change after
a driver or hardware change.
The wrapper uses a waiting process and saved output logs so the command cannot
silently finish before its Python child on this host.

Setup downloads the official 20220424 release from the author, checks the pinned
ZIP hash, extracts only the executable, required DLL, chosen model and README,
and installs the hash-checked Pillow wheel into `.local/venv`. It archives the
reviewed source documents. [Read the terms review](LICENSE_REVIEW.md), including
the explicit model-license documentation gap and portable dependency scope.
An already downloaded matching ZIP/wheel is reused. A fresh machine needs the
official URLs to remain available; the retained local downloads support recovery.
Previously archived source documents are reused only when their saved hashes,
URLs and runtime lock match. A missing or damaged setup receipt requires fresh
document downloads; unverified local files are not treated as reviewed sources.
This is dependency isolation, not a security sandbox.

## Outputs and replay

Each new demo or revision creates a UTC-named directory in `.local/runs/`. Successful
runs update `.local/latest-run.json`; failed attempts are kept with their logs.
No run overwrites another. The finished video is `draft.mp4` in that directory.

```powershell
$run = (Get-Content .\pc_demo\.local\latest-run.json -Raw | ConvertFrom-Json).run
# Omit -RunDirectory to check the latest draft, or specify an older run:
.\pc_demo\demo.ps1 verify -RunDirectory $run
Start-Process -FilePath (Join-Path $run 'draft.mp4')
```

To replay the actual inference independently, use the saved argument list in
`logs/inference.command.json`. The command is equivalent to:

```powershell
$app = Join-Path $PWD 'pc_demo\.local\apps\realesrgan-20220424'
$manifest = Get-Content (Join-Path $run 'manifest.json') -Raw | ConvertFrom-Json
$inputFile = if ($manifest.input_file) { $manifest.input_file } else { 'inputs/input.jpg' }
& "$app\realesrgan-ncnn-vulkan.exe" `
  -i (Join-Path $run $inputFile) -o "$run\outputs\replay.png" `
  -n realesrgan-x4plus-anime -s 4 -t 256 -m "$app\models" -g 1 -v
```

Keep the original `actual-output.png` untouched. Exact output can depend on GPU
driver/runtime; compare hashes and pixels instead of promising bitwise identity
across machines. In the default controlled demo, the procedural source uses
seed 31. Only its 256×256 JPEG at
quality 48 is passed to the app, which emits a 1024×1024 PNG. There is no text
prompt. The comparison shows bicubic enlargement at the same crop and scale.

The `review.html` page can be opened with a local HTTP server bound to loopback:

```powershell
python -m http.server 8767 --bind 127.0.0.1 --directory "$run"
# Open http://127.0.0.1:8767/review.html in a browser; Ctrl+C stops the server.
```

The video is H.264/yuv420p, 1080×1920 at 30 fps, 45 seconds, with AAC 48 kHz
stereo narration. The source audio is the standard Windows Zira voice on this
PC; it is separate editorial narration. Camera motion and poster typography are
editorial additions, not claims of video generation by Real-ESRGAN. The process
card is visibly labeled as log-derived. No native GUI screen recording was
made because the tested app runs as a background CLI; raw stdout/stderr and the
exact invocation are retained.

| File or directory | Evidence |
| --- | --- |
| `inputs/` | Original artwork and exact model input; custom files are preserved byte for byte |
| `outputs/actual-output.png` | Untouched app output |
| `manifest.json` | Settings, hashes, timing, state, failures and provenance |
| `evidence/` | Library snapshot/profile, hardware, setup, terms, complete PC source snapshot |
| `evidence/library-origin.json` | Local library path, snapshot hash/size and explicit freshness limitation for new inference runs |
| `logs/` | Commands, exit codes, timings, stdout/stderr, encoder logs |
| `storyboard.json`, `captions.srt`, `transcript.txt` | Narrative, timing, on-screen callouts and exact spoken subtitles |
| `audio/` | Voice name, raw scene clips, timing results and normalized master |
| `qa/` | Decoded scenes, visual comparisons, codec/audio verification |
| `draft.mp4`, `review.html` | Finished draft and local review page |

Automated verification checks full video/audio decoding, codecs, dimensions,
duration, hashes, six encoded frames against source composition, caption width,
and audio levels. It rejects clipped/missing narration and blank/wrong-size app
outputs. Visual playback and a creator listening pass complement those checks;
signal levels alone do not establish pronunciation or subjective sound quality.

Verification binds a pass to the input, app output, video, storyboard and
inference/render records. Changed artifacts invalidate that pass. Each recheck
archives the previous result under `qa/verification-history/` and records a new
pending/pass/failure result, so a failed recheck cannot leave an old pass visible.
For drafts made before this format was added, run `verify` once to refresh their
verification evidence. The video and matching manual review stay intact.

## Failure recovery and next apps

Read `logs/failure.txt` and `manifest.json` in the failed run; fix the cause and
start a new run, or use `revise` when the saved inference succeeded. A narration
timing rejection preserves the clips and measurements without starting inference.
Shorten the named lines in the storyboard to clear the 0.35-second margin.

If FFmpeg or FFprobe has moved or changed, review the dependency and run
explicit setup to record its new path and hash. Retry `revise` against the same
source run to use its saved app output with the current media tools.

Audio mastering uses one FFmpeg command to pad the six clips to their scene
boundaries, join them in order, and normalize the complete track. The command and
stderr are saved under `logs/audio-master.*`. Earlier runs can still contain their
original per-scene WAVs and concat lists.

For a GPU/driver failure, inspect the Vulkan device list and try the automatic
device choice. A lower tile size is a reviewed configuration change, not an
implicit fallback. If this application cannot run, record the failure and review
another complete library profile with explicit model terms before installing it.
Never replace a failed output with the original master or a stock demonstration.

Only one app adapter is implemented. Future daily selection should consume the
Mac-published library and require a separately reviewed adapter for each app.
Profile installation commands are reference text and are never automatically
executed. A daily demo schedule is a later user decision after MVP review.

## Cleanup after tasks

The demo's reusable installation consists of Real-ESRGAN and its selected model
under `.local/apps/`, plus Pillow in `.local/venv/`. Recent security checks use
the existing Python and Node tools; they do not install another AI app or model.

After verification, clean up known disposable task files without another prompt:
one-off validation scripts, scratch files, redundant copies, abandoned partial
downloads and completed installers that are no longer needed. Verify exact paths
and dependencies first; age alone does not make a file disposable. Prefer the
Windows Recycle Bin, and report material cleanup and whether it is recoverable.
Do not empty the Recycle Bin as part of routine cleanup.

Keep active/shared tools, environments and models, reference inputs, source
evidence and saved outputs. A verified installer/wheel may remain when deliberately
retained for offline repair. When the user retires a workflow, check dependencies
and remove models used exclusively by it. These are task-completion steps, with
no background cleanup schedule.

## Git and handoff

`.local/` is ignored: no models, environments, videos, machine paths, credentials,
private Mac settings, or delivery receipts belong in Git. Source, tests, the
brief, and the terms review can be shared through this same repository. Use a
`codex/` branch. When the user requests PC source/docs GitHub sync, follow the
[protected PR procedure](../docs/GITHUB_SYNC.md#pc-source-and-documentation-sync),
including CI on the exact PR head and merged main commit. The Mac keeps ownership
of research publication and its private sync checkpoints. A Git pull transfers
source only: run setup for the app/model on a new Windows checkout and choose an
explicit asset transfer for videos. Never add runtime/media to `public/` or
force-add ignored files.

Keep each computer's Codex model and reasoning preferences in its own
`.codex/config.toml`. The repository ignores this file. The PC audit also
blocks it if staged by force. It checks file modes, names and sizes in the Git
index, so editing a working copy alone cannot fix a staged problem.
Review `git diff --cached --stat`, unstage private files, and stage corrected
source explicitly before repeating the audit. The full publication audit
still checks the staged contents and the public archive.

Social publishing stays disabled. Instagram and X require authorized integrations.
TikTok requires an approved publishing route or a creator review/upload step.
This MVP has no endpoint that can publish, email, or create a schedule.

Run the PC checks from the repo root on Windows:

```powershell
.\pc_demo\.local\venv\Scripts\python.exe -m unittest discover -s tests -p "test_pc_demo*.py" -v
python -m compileall -q -x '(^|[\\/])\.local([\\/]|$)' media_scout pc_demo tests
node --test tests/library.test.cjs tests/pc_demo_preview.test.cjs tests/pc_demo_compare.test.cjs
# Stage reviewed source/docs explicitly, then:
python -m pc_demo audit-git
git diff --cached --check
```

The compile command excludes the ignored `.local` runtime and archived run
snapshots, so it checks the current project source without walking installed
dependencies or historical copies. This does not skip the PC source itself.

When a source change is synchronized, CI runs the full research/PC suite on Linux
with Python 3.10 and 3.13, plus PC guardrail/image tests and a launcher smoke check
on Windows with Python 3.10. Known publication-only changes use the narrower
archive/browser validation described in the shared usage policy. Local development
does not trigger Actions; source sync remains an explicit operation.
Windows CI installs only the existing hash-pinned Pillow wheel for temporary
image fixtures. The image tests also run locally in the PC venv; environments
without Pillow skip them and can still run the standard-library guardrails.
CI does not install Real-ESRGAN or download its model; inference remains a local check.

The existing research package imports Unix `fcntl`; its complete suite and
archive/publication audits must run under macOS/Linux, including the already
installed `Ubuntu-Manual` WSL distribution on this PC. They do not execute tools
or send email. From this checkout in a WSL/Linux shell:

```sh
python3 -m unittest discover -s tests -v
python3 -m media_scout verify-public-archive
python3 -m media_scout audit-publication
```

The root `.gitattributes` preserves exact committed bytes in `public/` and the
browser assets in `media_scout/ui/` that are copied into the library. This
matters because automatic Windows CRLF conversion breaks the existing sealed
report hashes even in a fresh clone. Do not rebuild reports to fix line endings.
It also preserves `pc_demo/runtime.lock.json` byte for byte, so switching branches
does not invalidate the saved installation checksum through line-ending changes.
For a pre-existing clean checkout affected by conversion, restore those public
files from their committed blobs after applying the attributes, then verify.

The audit is read-only. Do not run Mac discovery, build/export, publication
checkpoints, or email commands as part of PC development. Demo commands never
push or merge Git changes; source sync is a separately authorized maintenance
operation.
