# setup.ps1: one WSL distro, ripps2-build, that is CI's pinned ps2dev image (build-elf.yml), for building RIPPS2 locally.
# Everything lives in B:\WSL\ripps2-build; `wsl --unregister ripps2-build` and deleting that folder removes it all.
#
#   1. In an ELEVATED PowerShell:  & "B:\Webpages - Projects\ps2-pillars\tools\dev\wsl\setup.ps1"
#      (the first run installs WSL itself; if Windows asks for a restart, restart and run it again)
#   2. Build:  & "B:\Webpages - Projects\ps2-pillars\tools\dev\wsl\build.ps1"
# Windows PowerShell 5.1 turns a native command's stderr into an error record: with 'Stop' the first wsl message ended the
# script (11/10), so native calls run under 'Continue' and are judged by their exit codes
$ErrorActionPreference = 'Continue'
$root = 'B:\WSL\ripps2-build'
$rootfs = Join-Path $root 'ps2dev-rootfs.tar'
$pillars = 'B:\Webpages - Projects\ps2-pillars'

$null = & wsl.exe --status 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host 'Installing WSL (no Linux distribution of its own)...'
    wsl --install --no-distribution
    Write-Host 'If Windows asked for a restart: restart, then run this script again.'
    return
}
if (-not (Test-Path $rootfs)) {
    Write-Host 'Fetching the ps2dev image (CI''s pinned one) as a root filesystem...'
    python -X utf8 -I (Join-Path $pillars 'tools\dev\wsl\pull_rootfs.py') $rootfs
}
if (-not (Test-Path "$rootfs.env")) {  # the image's ENV (PS2DEV, PS2SDK, GSKIT, PATH): a rootfs does not carry it
    python -X utf8 -I (Join-Path $pillars 'tools\dev\wsl\pull_rootfs.py') $rootfs --env-only
    if ($LASTEXITCODE -ne 0) { Write-Host 'Fetching the image''s ENV failed (network?): run this script again.'; return }
}
if (-not ((wsl -l -q) -replace "`0", '' | Where-Object { $_ -eq 'ripps2-build' })) {
    Write-Host 'Importing ripps2-build...'
    $env:WSL_UTF8 = '1'
    $out = & wsl.exe --import ripps2-build (Join-Path $root 'disk') $rootfs --version 2 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) {
        Write-Host $out.Trim()
        if ($out -match 'HCS_E_SERVICE_NOT_AVAILABLE|required feature is not installed') {
            Write-Host 'WSL''s virtual machine feature starts after a restart: restart Windows, then run this script again.'
        }
        return
    }
}
# clean: no Windows PATH inside, the host's own packages only; then CI's host dependencies (build-elf.yml)
wsl -d ripps2-build -u root -- sh -c "printf '[interop]\nappendWindowsPath=false\n[automount]\noptions=metadata\n' > /etc/wsl.conf"
if ($LASTEXITCODE -ne 0) { Write-Host 'Writing /etc/wsl.conf failed.'; return }
wsl -d ripps2-build -u root -- cp /mnt/b/WSL/ripps2-build/ps2dev-rootfs.tar.env /etc/ps2dev-image.env
if ($LASTEXITCODE -ne 0) { Write-Host 'Copying the image''s ENV failed.'; return }
wsl --terminate ripps2-build
wsl -d ripps2-build -u root -- apk add --no-cache bash make git zip unzip tar gzip xz python3 py3-pip py3-yaml gmp mpfr4 mpc1 perl cmake pkgconf coreutils findutils grep sed gawk diffutils
if ($LASTEXITCODE -ne 0) { Write-Host 'apk add failed (network?): run this script again.'; return }
# 5.1 drops double quotes inside a native argument, so the inner quotes are single ('*' must not glob)
wsl -d ripps2-build -u root -- sh -c "git config --global --replace-all safe.directory '*'"
if ($LASTEXITCODE -ne 0) { Write-Host 'git config failed.'; return }
Write-Host 'ripps2-build is ready. Build with tools\dev\wsl\build.ps1'
