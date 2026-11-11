# tests_setup.ps1: a second WSL distro, ripps2-tests, for CI's other job (build-elf.yml "host-tests": an ubuntu-24.04 runner,
# liblzma-dev, elf/build.sh --prepare-only, run_host_tests.py). The checks compile real loader code with the host gcc and
# call openssl, which the build distro (ps2dev's Alpine image) must not carry. Ubuntu 24.04 pinned by digest, then the
# packages the runner image has that the checks use. Everything lives in B:\WSL\ripps2-tests; `wsl --unregister ripps2-tests`
# and deleting that folder removes it all. Run tests with tools\dev\wsl\tests.ps1 [commit].
$ErrorActionPreference = 'Continue' # 5.1 turns a native command's stderr into an error record (see setup.ps1)
$root = 'B:\WSL\ripps2-tests'
$rootfs = Join-Path $root 'ubuntu-rootfs.tar'
$image = 'library/ubuntu@sha256:fe81560990fae86dc4743202b2cb4d3df98d0bcf949173cecef15ce1127ef852' # ubuntu:24.04, 11/11/2026
$pillars = 'B:\Webpages - Projects\ps2-pillars'

$null = & wsl.exe --status 2>&1
if ($LASTEXITCODE -ne 0) { Write-Host 'WSL is not installed: run tools\dev\wsl\setup.ps1 first.'; return }
New-Item -ItemType Directory -Force $root | Out-Null
if (-not (Test-Path $rootfs)) {
    Write-Host 'Fetching Ubuntu 24.04 as a root filesystem...'
    python -X utf8 -I (Join-Path $pillars 'tools\dev\wsl\pull_rootfs.py') $rootfs --image $image
    if ($LASTEXITCODE -ne 0) { Write-Host 'Fetching the image failed (network?): run this script again.'; return }
}
if (-not ((wsl -l -q) -replace "`0", '' | Where-Object { $_ -eq 'ripps2-tests' })) {
    Write-Host 'Importing ripps2-tests...'
    $env:WSL_UTF8 = '1'
    $out = & wsl.exe --import ripps2-tests (Join-Path $root 'disk') $rootfs --version 2 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { Write-Host $out.Trim(); return }
}
wsl -d ripps2-tests -u root -- sh -c "printf '[interop]\nappendWindowsPath=false\n[automount]\noptions=metadata\n' > /etc/wsl.conf"
if ($LASTEXITCODE -ne 0) { Write-Host 'Writing /etc/wsl.conf failed.'; return }
wsl --terminate ripps2-tests
wsl -d ripps2-tests -u root -- sh -c "export DEBIAN_FRONTEND=noninteractive; apt-get update -q && apt-get install -y -q --no-install-recommends ca-certificates git python3 python-is-python3 python3-yaml gcc g++ make libc6-dev liblzma-dev openssl xz-utils zip unzip patch"
if ($LASTEXITCODE -ne 0) { Write-Host 'apt-get failed (network?): run this script again.'; return }
wsl -d ripps2-tests -u root -- sh -c "git config --global --replace-all safe.directory '*'"
if ($LASTEXITCODE -ne 0) { Write-Host 'git config failed.'; return }
Write-Host 'ripps2-tests is ready. Run the host tests with tools\dev\wsl\tests.ps1'
