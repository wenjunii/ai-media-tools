param(
    [Parameter(Mandatory=$true)][ValidateSet('setup','doctor','status','check-library','preflight','run','compare','preview','revise','history','verify','package','check-package','review','audit-git')][string]$Action,
    [string]$RunDirectory,
    [ValidateRange(-1,16)][int]$GpuId = -1,
    [string]$Storyboard,
    [string]$InputImage,
    [string]$LibraryFile,
    [string]$ReviewFile,
    [switch]$Check,
    [ValidateRange(1,10000)][int]$Limit = 20,
    [switch]$Json,
    [string]$PackageDirectory,
    [string]$PreviewDirectory
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$localRoot = Join-Path $PSScriptRoot '.local'
$logsRoot = Join-Path $localRoot 'launcher-logs'
New-Item -ItemType Directory -Force -Path $logsRoot | Out-Null
$readinessCheck = $Action -eq 'preflight' -or ($Action -eq 'revise' -and $Check)
$needsProductionPython = $Action -in @('run','verify','preview','compare') -or ($Action -eq 'revise' -and -not $Check)
$runtimePython = Join-Path $localRoot 'venv\Scripts\python.exe'
$pythonCommand = if ($needsProductionPython -or ($readinessCheck -and (Test-Path -LiteralPath $runtimePython))) {
    $runtimePython
} else { (Get-Command python.exe -ErrorAction Stop).Source }
if (-not (Test-Path -LiteralPath $pythonCommand)) { throw 'Run setup first.' }
$processArgs = @('-u', '-m', 'pc_demo', $Action)
if ($Action -eq 'run') { $processArgs += @('--gpu-id', $GpuId.ToString()) }
if ($InputImage) {
    if ($Action -notin @('run','preflight')) { throw '-InputImage is only valid with run or preflight; revise reuses saved inputs.' }
    if ($InputImage.Contains('"')) { throw 'Invalid image path.' }
    $resolvedImage = if ($Action -eq 'preflight') { $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($InputImage) } else { (Resolve-Path -LiteralPath $InputImage -ErrorAction Stop).Path }
    $processArgs += @('--input', ('"' + $resolvedImage + '"'))
}
if ($PSBoundParameters.ContainsKey('LibraryFile')) {
    if ($Action -notin @('run','preflight','check-library')) { throw '-LibraryFile is only valid with run, preflight or check-library.' }
    if ([string]::IsNullOrWhiteSpace($LibraryFile) -or $LibraryFile.Contains('"')) { throw 'Invalid library path.' }
    $resolvedLibrary = if ($Action -eq 'run') { (Resolve-Path -LiteralPath $LibraryFile -ErrorAction Stop).ProviderPath } else { $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($LibraryFile) }
    $processArgs += @('--library-file', ('"' + $resolvedLibrary + '"'))
}
if ($PSBoundParameters.ContainsKey('PreviewDirectory')) {
    if ($Action -ne 'revise') { throw '-PreviewDirectory is only valid with revise.' }
    if ($PSBoundParameters.ContainsKey('RunDirectory') -or $PSBoundParameters.ContainsKey('Storyboard')) {
        throw 'The preview selects the source run and storyboard. Omit -RunDirectory and -Storyboard.'
    }
    if ([string]::IsNullOrWhiteSpace($PreviewDirectory) -or $PreviewDirectory.Contains('"')) { throw 'Invalid preview directory path.' }
    $resolvedPreview = (Resolve-Path -LiteralPath $PreviewDirectory -ErrorAction Stop).ProviderPath
    $processArgs += @('--preview-directory', ('"' + ($resolvedPreview -replace '(\\+)$', '$1$1') + '"'))
}
if ($PSBoundParameters.ContainsKey('RunDirectory')) {
    if ($Action -notin @('verify','compare','preview','revise','package','review')) { throw '-RunDirectory is only valid with verify, compare, preview, revise, package or review.' }
    if ([string]::IsNullOrWhiteSpace($RunDirectory) -or $RunDirectory.Contains('"')) { throw 'Invalid path.' }
    $resolvedRun = (Resolve-Path -LiteralPath $RunDirectory -ErrorAction Stop).Path.TrimEnd('\')
    $processArgs += @('--run', ('"' + $resolvedRun + '"'))
}
if ($PSBoundParameters.ContainsKey('PackageDirectory')) {
    if ($Action -ne 'check-package') { throw '-PackageDirectory is only valid with check-package.' }
    if ([string]::IsNullOrWhiteSpace($PackageDirectory) -or $PackageDirectory.Contains('"')) { throw 'Invalid package directory path.' }
    $resolvedPackage = (Resolve-Path -LiteralPath $PackageDirectory -ErrorAction Stop).ProviderPath
    $processArgs += @('--package-directory', ('"' + ($resolvedPackage -replace '(\\+)$', '$1$1') + '"'))
}
if ($PSBoundParameters.ContainsKey('Storyboard')) {
    if ($Action -notin @('run','compare','preview','revise','preflight')) { throw '-Storyboard is only valid with run, compare, preview, revise or preflight.' }
    if ([string]::IsNullOrWhiteSpace($Storyboard) -or $Storyboard.Contains('"')) { throw 'Invalid storyboard path.' }
    $resolvedStory = if ($readinessCheck) { $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Storyboard) } else { (Resolve-Path -LiteralPath $Storyboard -ErrorAction Stop).Path }
    $processArgs += @('--storyboard', ('"' + $resolvedStory + '"'))
}
if ($Action -eq 'review' -and -not $ReviewFile) { throw 'review requires -ReviewFile with the downloaded review.json.' }
if ($ReviewFile) {
    if ($Action -ne 'review') { throw '-ReviewFile is only valid with review.' }
    if ($ReviewFile.Contains('"')) { throw 'Invalid review file path.' }
    $resolvedReview = (Resolve-Path -LiteralPath $ReviewFile -ErrorAction Stop).Path
    $processArgs += @('--review-file', ('"' + $resolvedReview + '"'))
}
if ($Check) {
    if ($Action -notin @('review','revise')) { throw '-Check is only valid with review or revise.' }
    $processArgs += '--check'
}
if ($Action -eq 'history') {
    $processArgs += @('--limit', $Limit.ToString())
} elseif ($PSBoundParameters.ContainsKey('Limit')) { throw '-Limit is only valid with history.' }
if ($Json) {
    if ($Action -notin @('history','preflight')) { throw '-Json is only valid with history or preflight.' }
    $processArgs += '--json'
}
if ($Action -ne 'run' -and $PSBoundParameters.ContainsKey('GpuId')) { throw '-GpuId is only valid with run; revise preserves the original inference.' }
$logPrefix = Join-Path $logsRoot ($Action + '-' + [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfff'))
$process = Start-Process -FilePath $pythonCommand -ArgumentList $processArgs -WorkingDirectory $projectRoot -WindowStyle Hidden -Wait -PassThru -RedirectStandardOutput ($logPrefix + '.stdout.log') -RedirectStandardError ($logPrefix + '.stderr.log')
Get-Content -LiteralPath ($logPrefix + '.stdout.log')
Get-Content -LiteralPath ($logPrefix + '.stderr.log')
if ($process.ExitCode -ne 0) { throw "Demo command failed ($($process.ExitCode)). Logs: $logPrefix" }
