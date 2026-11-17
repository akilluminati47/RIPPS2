# build.ps1 [commit] [-Flags "<make flags>"]: RIPPS2 built in the ripps2-build WSL distro exactly as CI builds it (setup.ps1
# makes the distro). -Flags: RIPPS2_MAKE_FLAGS for a lab build (e.g. "RIPPS2_UPDATE_TEST=1"); its output goes to out\<sha>-lab.
param([string]$Ref = 'HEAD', [string]$Flags = '')
if ($Flags) {
    wsl -d ripps2-build -u root -- env "RIPPS2_MAKE_FLAGS=$Flags" bash "/mnt/b/Webpages - Projects/ps2-pillars/tools/dev/wsl/build.sh" $Ref
} else {
    wsl -d ripps2-build -u root -- bash "/mnt/b/Webpages - Projects/ps2-pillars/tools/dev/wsl/build.sh" $Ref
}
