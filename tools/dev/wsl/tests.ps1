# tests.ps1 [commit]: CI's host-tests job in the ripps2-tests WSL distro (tests_setup.ps1 makes it).
param([string]$Ref = 'HEAD')
wsl -d ripps2-tests -u root -- bash "/mnt/b/Webpages - Projects/ps2-pillars/tools/dev/wsl/tests.sh" $Ref
