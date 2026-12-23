# One-command sync: pull, commit local changes, push - for every repo below.
# -Auto: unattended mode for Task Scheduler (never prompts, timestamps every run; the task redirects output to sync.log).
#        In -Auto a conflicting pull is rolled back (git rebase --abort, which also puts the uncommitted edits back),
#        so the working tree is never left half-merged; the repo is skipped and <repo>\.git\SYNC_CONFLICT.txt is written.
#        The flag is removed by the first run whose pull succeeds. Resolve by hand: run sync.ps1 without -Auto.
# -Repos: override the repo list (used by the tests).
param([switch]$Auto, [string[]]$Repos = @('D:\_SCRIPTS_', 'D:\Claude'))
if ($Auto) { $env:GIT_TERMINAL_PROMPT = '0'; Write-Output ("---- {0:yyyy-MM-dd HH:mm:ss} {1}" -f (Get-Date), $env:COMPUTERNAME) }

function Test-RebaseInProgress { (Test-Path '.git\rebase-merge') -or (Test-Path '.git\rebase-apply') }
function Write-ConflictFlag([string]$Reason, [string[]]$Files) {
    $lines = @(("{0:yyyy-MM-dd HH:mm:ss} {1}" -f (Get-Date), $env:COMPUTERNAME), $Reason)
    if ($Files) { $lines += 'conflicting files:'; $lines += ($Files | ForEach-Object { "  $_" }) }
    $lines += 'Nothing was pulled, committed or pushed for this repo. Resolve: run sync.ps1 without -Auto.'
    Set-Content -Path '.git\SYNC_CONFLICT.txt' -Value $lines -Encoding ASCII
}

foreach ($r in $Repos) {
    Write-Host "=== $r" -ForegroundColor Cyan
    if (-not (Test-Path (Join-Path $r '.git'))) { Write-Host 'not a git repo, skipped' -ForegroundColor Yellow; continue }
    Push-Location $r
    try {
        if (-not (git remote)) { Write-Host 'no remote yet, skipped' -ForegroundColor Yellow; continue }
        if (Test-RebaseInProgress) {
            # Somebody is resolving a rebase by hand (or an older run left one): never touch it from here.
            Write-Host 'REBASE IN PROGRESS - skipped (finish it: git rebase --continue, or git rebase --abort)' -ForegroundColor Red
            if ($Auto) { Write-ConflictFlag 'A rebase was already in progress when the sync started; the repo was skipped.' @() }
            continue
        }
        if (git ls-remote --heads origin main) {
            git pull --rebase --autostash origin main
            if ($LASTEXITCODE -ne 0) {
                if ($Auto -and (Test-RebaseInProgress)) {
                    $conf = @(git diff --name-only --diff-filter=U)
                    git rebase --abort
                    if ((Test-RebaseInProgress) -or $LASTEXITCODE -ne 0) {
                        Write-Host 'PULL FAILED and the rollback failed too - the repo needs a manual look' -ForegroundColor Red
                        Write-ConflictFlag 'Pull conflict; git rebase --abort FAILED, the working tree may be half-merged.' $conf
                    } else {
                        Write-Host ('PULL CONFLICT - rolled back, repo skipped: ' + ($conf -join ', ')) -ForegroundColor Red
                        Write-ConflictFlag 'Pull conflict; rolled back with git rebase --abort (local commits and uncommitted edits are back).' $conf
                    }
                } else {
                    Write-Host 'PULL FAILED - resolve conflicts, then rerun' -ForegroundColor Red
                    if ($Auto) { Write-ConflictFlag 'Pull failed without starting a rebase (network, auth or a dirty tree); see sync.log.' @() }
                }
                continue
            }
        }
        if (Test-Path '.git\SYNC_CONFLICT.txt') { Remove-Item '.git\SYNC_CONFLICT.txt' -Force }
        if (git status --porcelain) {
            git add -A
            git commit -q -m ("sync {0} {1:yyyy-MM-dd HH:mm}" -f $env:COMPUTERNAME, (Get-Date))
        }
        git push -u origin main
        if ($LASTEXITCODE -ne 0) { Write-Host 'PUSH FAILED' -ForegroundColor Red }
    } finally { Pop-Location }
}
