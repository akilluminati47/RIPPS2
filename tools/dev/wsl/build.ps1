# build.ps1 [commit]: RIPPS2 built in the ripps2-build WSL distro exactly as CI builds it (setup.ps1 makes the distro).
param([string]$Ref = 'HEAD')
wsl -d ripps2-build -u root -- bash "/mnt/b/Webpages - Projects/ps2-pillars/tools/dev/wsl/build.sh" $Ref
