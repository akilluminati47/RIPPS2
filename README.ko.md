<!-- i18n: the language bar, made by ps2-pillars tools/readme-i18n -->
<p align="center">
  <a href="README.md">English</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.pt-BR.md">Português (Brasil)</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.it.md">Italiano</a> |
  <a href="README.nl.md">Nederlands</a> |
  <a href="README.da.md">Dansk</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.pl.md">Polski</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.hr.md">Hrvatski</a> |
  <a href="README.sr.md">Srpski</a> |
  <a href="README.bg.md">Български</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.el.md">Ελληνικά</a> |
  <a href="README.hu.md">Magyar</a> |
  <a href="README.ro.md">Română</a> |
  <a href="README.gl.md">Galego</a> |
  <a href="README.sq.md">Shqip</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.fa.md">فارسی</a> |
  <a href="README.ja.md">日本語</a> |
  <b>한국어</b> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.vi.md">Tiếng Việt</a> |
  <a href="README.lo.md">ລາວ</a> |
  <a href="README.id.md">Bahasa Indonesia</a> |
  <a href="README.fil.md">Filipino</a> |
  <a href="README.ceb.md">Cebuano</a>
</p>
<!-- /i18n -->

<p align="center"><sub>영어 README의 번역입니다. 내용이 다르면 영어판이 기준입니다. <a href="README.md">English</a></sub></p>

<p align="center"><sub><b>RIPPS2</b> <a href="https://ripps2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2/-/releases/permalink/latest/downloads/RIPPS2.elf">download</a> &middot; <a href="https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/">psx-place</a><br><b>BIBLE</b> <a href="https://bible-ps2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/BIBLE">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/BIBLE/-/releases/permalink/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/bible.51524/">psx-place</a><br><b>RIPPCSX2</b> <a href="https://rippcsx2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPCSX2">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPCSX2/-/releases/permalink/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/rippcsx2.51549/">psx-place</a><br><a href="https://gitlab.com/akilluminati247/RIPPS2-themes">테마</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2-fonts">글꼴</a> &middot; <a href="https://discord.gg/Z7m9u5kby">Discord</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2/-/tree/main/tools/media-studio">Media</a></sub></p>

<p align="center"><img src="media/deadelf/ripps2-deadelf-bluehat.png" width="256" alt="RIPPS2's mark: the dead elf's blue hat, lying in a pool of blood"></p>

# RIPPS2

> ### 해치우세요: RIPPS2 빌드 171, v1.7.1 베타
> **RIP PS2, ELF 킬러.** 혼자서 동작하고 절대 망가뜨리지 않습니다: 다른 ELF는 [선반](https://ripps2.pages.dev/)에 무사히 남아 있고 (요청하지 않으면 아무것도 지우지 않습니다), 그저 마땅한 휴식을 취할 뿐입니다.
>
> **GitLab으로 이전 (빌드 170).** 빌드 159~169는 여전히 GitHub에 업데이트를 묻고 아무것도 찾지 못합니다: 빌드 170을 한 번만 직접 넣으면 다시 스스로 업데이트합니다.
> 1. **[RIPPS2.elf 다운로드](https://gitlab.com/akilluminati247/RIPPS2/-/releases/permalink/latest/downloads/RIPPS2.elf)** (항상 최신 릴리스) (파일 하나, 2,824 KB), 원하면 **[테마 팩](https://gitlab.com/akilluminati247/RIPPS2-themes/-/releases/permalink/latest)** (테마 6개, PS2의 THEMES에서도 설치 가능; RIPGRID와 RIPFLOW는 내장), 그리고 RIPPS2를 내 언어로 쓰기 위한 **[RIPPS2-languages.zip](https://gitlab.com/akilluminati247/RIPPS2/-/releases/permalink/latest/downloads/RIPPS2-languages.zip)** (33개 언어. 모든 릴리스에 포함).
> 2. USB 메모리나 메모리 카드에 복사하고 FreeMcBoot, PS2BBL, wLaunchELF 등 homebrew를 실행할 때 쓰는 것으로 실행합니다. PCSX2에서는 **System > Start File**에서 `RIPPS2.elf`를 고릅니다.
> 3. 어땠는지 알려 주세요: [psx-place 스레드](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/), [issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues), 또는 개발자 Discord의 **#RIPPS2**, [discord.gg/Z7m9u5kby](https://discord.gg/Z7m9u5kby) (초대는 2026년 12월 1일까지 유효).
>
> [빌드 171의 새 기능](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.1-beta) | [Changelog](CHANGELOG.md) | **[영상](#videos)** | [모든 릴리스](https://gitlab.com/akilluminati247/RIPPS2/-/releases) | [psx-place에서 이야기하기](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/)<br>
> [RIPPS2 테마 만들기](https://gitlab.com/akilluminati247/RIPPS2-themes) (다시 빌드할 필요 없음, 에이전트 친화적) | [AUDIO와 MEDIA 폴더 채우기](#the-sound-ripps2-was-made-with) [RIPPS2 Media Studio](tools/media-studio)로 (사운드, 음악, 영상. [Windows용 다운로드](https://gitlab.com/akilluminati247/RIPPS2/-/releases/media-studio/downloads/RIPPS2-Media-Studio.zip)) | [테마를 진짜 720p와 1080i로 보기: RIPPCSX2](https://gitlab.com/akilluminati247/RIPPCSX2/-/releases/permalink/latest) (HDTV 출력이 있는 PCSX2)

RIPPS2 is a PS2 front end in a single `.elf`: a teardown and rebuild of [RiptOPL](https://github.com/NathanNeurotic/Open-PS2-Loader) legacy (the Open PS2 Loader fork's C tree, whose upstream fixes RIPPS2 keeps merging while RiptOPL's development continues in C++), with its own look, launchers, file browser and save tools. For the widest compatibility it supports rickgaiser's [Neutrino](https://github.com/rickgaiser/neutrino/releases) as a second game core, and krHACKen's [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) and Gageformer's [Ember](https://github.com/Gageformer/Ember/releases) for PS1 games: get them from those links, put them on your drive, and RIPPS2 finds them. Only BIBLE, the boot loader, rides inside the `.elf`. Glass towers stand behind your games and orbit formations behind your files, all drawn live by the PS2.

- **LAUNCH DISC**는 PS2, PS1, DVD 비디오 디스크를 실행하고, 실행하기 전에 드라이브에 든 게임을 알려 주며, 음악 CD를 재생하는 동안 탑이 스펙트럼 분석기로 바뀝니다. **RIPDISC** (빌드 105)는 드라이브의 디스크를 립합니다: 게임은 저장소로, CD나 DVD 비디오는 파일로.
- **STORAGE**는 게임 라이브러리입니다: 모든 드라이브를 하나의 목록에 (All Games는 첫 프레임부터 전부 보여 주며, 아직 응답하지 않은 드라이브도 포함합니다), 커버, 이미지가 스크린샷으로 페이드되는 정보 페이지, 게임별 설정, 그리고 R3로 Starred Games에 별을 붙입니다 (별은 행 앞에 붙습니다. Settings > Game Sources > Starred Games Star에서 옮기거나 숨김. R3를 4.2초 누르면 모든 별을 숨기거나 보임). L2 + R2는 무작위 게임으로 건너뛰고, Recent Games는 최근 실행을 기억합니다. 게임에서 세모는 **Hide Game**, **Delete** (게임 전체: 이미지의 모든 부분, 그 CFG, 커버, 치트. 세이브는 요청할 때만), **Set Metadata (Rename)**, ISO나 ZSO라면 **Compress to ZSO** 또는 **Uncompress to ISO** (실험적: ZSO를 다시 읽어 확인할 때까지 ISO는 남습니다)를 엽니다. 각 드라이브의 게임은 마지막 목록에서 바로 보이고, 그 뒤 드라이브를 다시 읽습니다.
- **MEMORY FILES**는 내장 파일 브라우저입니다: 메모리 카드, USB, MMCE, HDD 사이에서 복사, 이동, 삭제 (모든 복사는 다시 읽어 확인). OPL의 VMC 카드 이미지를 폴더처럼 열기. PSU 세이브 내보내기와 가져오기. 텍스트 파일 편집. 이미지를 열고, AVI 영상을 **전체 화면**으로 **플레이어 조작**과 함께 재생 (Cross 재생/일시 정지, Circle 정지, L1/R1 10초 건너뛰기, L2/R2 볼륨, START 반복. 안내는 재생 중에 사라지고 일시 정지 중에는 남습니다) ([RIPPS2 Media Studio](tools/media-studio)는 휴대폰의 MP4를 포함한 어떤 영상이든 이 형식으로 바꿉니다), `.mp3`, `.ogg`, `.wav`를 재생하거나, 여러 개에 표시하고 함께 열면 Launch Disc의 CD 플레이어에서 디스크처럼 재생됩니다. **`.tar`는 파란 폴더**로, 열어서 이미지를 붙여 넣거나 안의 항목을 복사해 꺼낼 수 있습니다 (빌드 125). `.tar`에서 세모는 다른 ART `.tar`를 그 안에 합칩니다 ([아래](#covers-from-one-file-art-pack)). **열린 폴더가 첫 행**이며, 항목 수, 표시한 수, 전체 크기, 드라이브 여유 공간을 보여 줍니다. 거기서 Cross나 Square를 누르면 모두 표시합니다 (무언가 표시되어 있으면 모두 해제). START는 설정을 열고, 그곳의 **SEARCH FILES**는 시작된 어느 드라이브에서든 파일이나 폴더를 이름으로 찾아 그 자리에서 트리를 엽니다. 메모리 카드에서 Square는 **CARD MANAGER** (카드를 VMC로 백업, VMC의 세이브를 카드에 쓰기, 게임 세이브 지우기, 포맷)를, APA HDD에서 Square는 **HDD MANAGER** (파티션, 그 크기, 파티션 테이블을 모두 확인한 뒤의 삭제)를 엽니다.

빌드 100부터 **베타**입니다: 100개의 알파 빌드를 ripto, nuno6573, zackcage6, eliminator1403, FifthFox, Mr.sus.60이 실기와 PCSX2에서 테스트했고, 베타에서는 lukeatmynose와 ahavasi, 그리고 Discord에서 테스트하는 모든 분이 함께했습니다. YouTube에서 보내 준 모든 사랑에도 특별히 감사드립니다. 평소 쓰는 로더도 곁에 두고, 무엇이 망가지는지 알려 주세요: RIPPS2를 만드는 것은 피드백입니다. **RIPPS2를 업데이트하게 하는 가장 좋은 방법은 [GitLab issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues)입니다**: DarkNerdShawny는 세 개를 열었고, v1.1.7의 FreeMcBoot 수정은 그중 하나에서 나왔습니다. DarkNerdShawny처럼 되세요.

버그 제보는 어디서든 환영합니다: issue, Discord, psx-place 스레드, YouTube 댓글. YouTube 댓글의 질문은 다른 사람들이 배우는 데도 도움이 되니 그곳에서도 질문하거나 제안해 주세요.

<a id="videos"></a>

## 영상

| 영상 | 길이 | 보여 주는 것 |
| --- | --- | --- |
| [투어](https://youtu.be/OEa8b5rbyco) | 10:48 | v1.2.8의 RIPPS2가 하는 모든 것: 시작점이 된 웹 페이지, 각 테마에서의 게임, 파일, 내 콘솔의 사운드, 게임 내 메뉴, 함께 담긴 것. 챕터는 설명란에 |
| [v1.1.5 쇼츠](https://ripps2.pages.dev/media/b115/ripps2-v115-short.mp4) (ripps2.pages.dev에서) | 0:39 | 내 곡을 위한 CD 플레이어, Fast Boot, 립이 가는 곳, Set Metadata (Rename) |
| [v1.1.4 소개 릴](https://youtu.be/UwuKWfRtUEs) | 7:55 | v1.1.4의 모든 것. 챕터는 설명란에 |
| [v1.1.4 휠 쇼츠](https://youtube.com/shorts/iQqR9lsar9Q) ([또는 ripps2.pages.dev에서](https://ripps2.pages.dev/media/b114/ripps2-v114-wheels-short.mp4)) | 1:10 | SELECT를 누르고 있으면 나오는 휠 |
| [v1.1.2 사운드 투어](https://ripps2.pages.dev/media/b112/ripps2-v112-sounds.mp4) (ripps2.pages.dev에서) | 2:11 | 콘솔에서 립한 모든 소리를 한 번에, 부팅 소리부터 게임 실행까지 |
| [v1.1.0 소개 릴](https://youtu.be/Q8ZLd6ArV8s) | 3:57 | Over the Rainbow에 맞춰 편집한 v1.1.0 |
| [베타 소개 릴](https://youtu.be/LPjdK_E1jjM) | 9:45 | 첫 베타 v1.0.0: RIPPS2의 시작점이 된 웹 페이지, 그리고 게임, 파일, 함께 담긴 것 |
| [빌드 99 쇼츠](https://www.youtube.com/shorts/Ov5iA-tMcI8) | Short | 마지막 알파 |
| [빌드 88 쇼츠](https://www.youtube.com/shorts/Sqprz22tdtg) | Short | Slideshow에 맞춘 빌드 88 |
| [빌드 83 소개 릴](https://youtu.be/A27N9s6tumk)과 [그 쇼츠](https://youtube.com/shorts/4QBe5UO2KxM) | | 빌드 83, 알파 |
| [빌드 55 소개 릴](media/ripps2-b55-reel.mp4)과 [빌드 22 데모](media/ripps2-b22-demo.mp4) (GitLab에서) | | 초기 알파 |

<a id="highlights"></a>

## 주요 기능

- **내 것으로 만들 수 있는 테마.** 각 게임의 아트 위에 반투명 유리 패널, 커버를 위한 **Grid** 요소, 오른쪽 스틱 기울기로 화면 전체를 한 장의 종이처럼 움직이는 기능, 그리고 첫 팩 **[RIPPS2-themes](https://gitlab.com/akilluminati247/RIPPS2-themes)**: Adapt와 Adapt Rx. 모든 설정은 모든 키의 용어집으로 시작하며, 더 만들고 싶은 사람 (또는 에이전트)을 위한 검사기와 키 레퍼런스가 있습니다. RIPGRID와 RIPFLOW는 내장이고, Open PS2 Loader용으로 만든 테마도 그대로 동작합니다. 게임 목록에서 **SELECT**를 4.2초 누르면 테마를 고르는 패널이 열립니다 (Settings > Interface > Hold SELECT: List, Cycle로 다음 테마, 또는 Off). RIPGRID와 RIPFLOW에서는 오른쪽 스틱을 0.42초 한쪽으로 밀면 고른 케이스가 뒷면으로 돌아가고, 그리드는 한 번 쓸어 넘겨 페이지를 넘깁니다.
- **카테고리를 원하는 곳에.** Settings > Interface > Layout > Category Layout: LAUNCH DISC, STORAGE, MEMORY FILES를 이름으로 **Across the Top**, 아이콘으로 **Sidebar** (Classic 또는 XL. 목록에서 Left나 Circle로 열고, 각 카테고리에 페이지 서랍이 있습니다), 또는 **Menu**: 바 없이 카테고리는 START 메뉴에, OPL용 테마처럼. Theme에서는 테마가 정합니다: OPL용 테마는 Menu, Adapt는 사이드바가 됩니다.
- **RIPFLOW**, 내장 커버 캐러셀 (RIPGRID도 내장), 그리고 게임이 시작될 때의 디스크 (Layout > Launch Disc): **Pop In**, **Spin**, 디스크를 읽을 수 있을 만큼 키워 그대로 두는 **Zoom** (RIPFLOW와 Adapt의 기본값), 또는 Off. **Hints and Glyphs** (Interface): 안내, 배지, 네 가지 아이콘 세트 (테마의 것, RIPPS2의 것, Standard, White)의 배치와 순서를 자유롭게. **Colors and Text** (Interface): 10가지 Color Themes (RIPPS2, Ember, Blood, Ectoplasm, Amethyst, Bone, Tangerine, Flamingo, Turquoise, Moonlight) 또는 Custom, 다섯 가지 색을 도는 **Color Sweep** (Rainbow, 각 Color Theme으로 만든 것, 또는 내 색 최대 네 가지), 그리고 Text Weight. Layout에는 사라지는 안내와 카테고리 바, 화면 가운데에 크게 뜨는 소스 이름이 있습니다. 테마는 이 모든 것을 스스로 고를 수 있지만, 내 설정이 항상 우선합니다.
- **필요한 것은 함께, 가진 것은 찾아서.** BIBLE은 같은 하나의 `.elf`에 들어 있고 원하는 곳에 설치됩니다. 내 [Neutrino](https://github.com/rickgaiser/neutrino), POPSTARTER, POPS 파일, 내 Ember는 드라이브에서 한 번 찾아 기억하고 있는 그 자리에서 실행합니다. START 메뉴의 **STATUS**는 모든 드라이브, 각 런처를 찾은 곳 (LOOK FOR THEM으로 다시 찾기), homebrew, BIBLE, 사운드를 보여 주고, **SAVE DIAGNOSTICS**는 버그 보고용 `DIAG.TXT`를 씁니다.
- **빠른 부팅.** Settings > Game Sources > Cache > **Fast Boot**는 전원을 켤 때 RIPPS2 자신의 드라이브만 읽습니다: `RIPPS2.ELF` 옆의 설정과 사운드, 그리고 각 목록은 캐시에서. 다른 드라이브는 그 페이지에서 SELECT를 누르거나 그 게임을 고를 때까지 기다립니다. RIPPS2가 읽거나 쓰는 중에 고른 게임은 남은 작업을 알려 주는 패널 뒤에서 기다리므로 (START NOW로 바로 시작) 실행이 쓰기를 중간에 끊는 일은 없습니다.
- **설정을 원하는 곳에**: Settings > General & System > Save Settings To에서 메모리 카드의 RIPPS2 세이브, 내장 HDD의 RIPPS2 폴더 (exFAT, 또는 APA HDD의 OPL 파티션), USB, MX4SIO, iLink, MMCE 드라이브 (부팅 시 가장 먼저 읽힘), 또는 직접 입력한 폴더에 저장합니다.
- **TV가 원하는 위치에 화면을.** Settings > Interface > Screen: Video Mode (720p와 1080i까지), Widescreen, H-POS, V-POS, Overscan. 빌드 124부터 비디오 모드마다 따로 저장되므로 1080i와 480i가 각자의 중앙 정렬을 가집니다.
- **BIBLE과 BOOT LOCK.** Settings > General & System > Boot Loader > **Manage**는 akilluminati47의 부트로더 **BIBLE**(PS2BBL Extended 포크, 모든 빌드를 akilluminati47가 서명)을 메모리 카드, SD2PSX나 MMCE BOOT 카드, 또는 HDD에 설치하고, 이전 버전을 업데이트하며, 전용 메뉴에서 BIBLE의 배경, 스플래시, 비디오 모드를 설정합니다. **Boot Lock**은 콘솔이 실제로 실행하는 부트로더가 RIPPS2를 실행하도록 설정합니다: PS2BBL과 FreeMcBoot는 바로 실행하고, OSDMenu는 메뉴 맨 위에 두며, 끄면 원래 상태로 돌아갑니다.
- **게임 내 메뉴** (Settings > Game Launching > In-Game Menu, 기본값 켜짐): L1+L2+R1+R2+SELECT+START로 게임을 그 화면 위에서 소리 없이 멈추고, 아래에 Resume, Exit Game, **Screenshot** (RIPSHOT, [아래](#screenshots-in-game-ripshot)), Achievements, Power Off (두 번 누르면 그 자리에서 PS2를 끕니다)를 띄웁니다. RESUME은 정확히 같은 프레임으로 돌아가고, Achievements는 남은 업적과 얻는 방법을 나열합니다. **Exit Game은 콘솔 자신의 부팅 경로를 따릅니다:** 그 페이지의 IGR Path가 비어 있으면 (기본값) 리셋은 브라우저로 가서, 설치되어 있으면 부트로더 (FreeMcBoot, PS2BBL, OSDMenu, BIBLE)를, Boot Lock이 켜져 있으면 다시 RIPPS2를 실행합니다. 전원을 켤 때와 똑같습니다. 아무것도 없으면 PS2 브라우저입니다. v1.2.1부터는 절대 검은 화면이 되지 않습니다: IGR Path는 리셋이 불러올 수 있는 경우 (메모리 카드나 FAT32 USB의 ELF)에, RIPPS2 자신이 아닐 때만 쓰이며, 무시되면 STATUS가 알려 줍니다. 빌드 165부터 Pad Emulator가 켜져 있으면 **Controllers**(Resume 아래)에서 각 버튼에 대해 게임이 받는 입력을 정하며, Resume 때 적용됩니다.
- **Achievements** (SpiritofRA): PC의 [xeRAbora](https://github.com/hacan359/xerabora) 클라이언트를 통한 RetroAchievements 텔레메트리 ([v0.1.0-alpha.18](https://github.com/hacan359/xerabora/releases/tag/v0.1.0-alpha.18)에 고정), 추적 중인 게임의 배지, 트레이의 디스크, 그리고 **YOUR ACCOUNT**: 확인한 모든 게임과 해제한 것. xeRAbora가 네트워크에 열려 있으면 **LEFT TO HUNT**: 잠긴 모든 업적과 얻는 방법.
- **GAME ART** (STATUS, 게임의 옵션 또는 Settings > Network): PS2가 직접 내려받습니다 (네트워크 케이블과 인터넷 필요). OPL Manager의 아트 데이터베이스에서 앞·뒤 표지, 책등, 디스크 아이콘, 로고, 스크린샷, 배경을 가져오고, 앞 표지는 **HD** (280 × 400, xlenore의 ps2-covers에서) 또는 **Standard** (140 × 200, Open PS2 Loader 커버와 같음). 각 부분은 켜고 끌 수 있고 다음 게임에도 유지됩니다. SELECT로 라이브러리 전체를 받습니다. 게임에 있는 것은 바꾸지 않습니다. PS1 게임도 됩니다 (빌드 171). **720p와 1080i**는 한 번에 그려집니다: 그 모드의 모든 줄을 가진 폭 640픽셀의 프레임을 콘솔 자신의 디스플레이 회로가 화면에 늘이므로, 모든 애니메이션이 속도를 유지합니다. **RIPFLOW는 16:9 화면에서 커버 다섯 장을 보여 주고** (720p, 1080i, 또는 Widescreen 켜짐) 4:3에서는 세 장을, 수를 고르지 않으면 스스로 넓어집니다 (빌드 125). **AUDIO** 폴더는 어느 드라이브에서든 찾아지며, 탑과 구슬은 밤새 60 fps로 부드럽게 돕니다.
- **안전 난간**: 모든 빌드는 RiptOPL의 호스트 검사와 RIPPS2 자신의 검사를 통과하며, RIPPS2 파일에 새 경고가 하나라도 있으면 실패합니다.

<a id="in-your-language"></a>

## 당신의 언어로

빌드 104부터 RIPPS2가 보여 주는 모든 단어가 번역됩니다. 고유의 화면과 안내도, Open PS2 Loader의 설정도. 모든 릴리스에는 **`RIPPS2-languages.zip`**이 함께 옵니다: 그 `LNG` 폴더를 USB 드라이브의 루트, HDD의 OPL 파티션, MMCE 카드에 복사하고 (또는 안의 파일을 `mc0:/RIPPS2`에), **Settings > Interface > Language**에서 언어를 고르세요. 33개 언어가 RIPPS2를 완전히 읽습니다. 프랑스어, 스페인어, 독일어, 포르투갈어부터 러시아어, 그리스어, 튀르키예어, 베트남어, 라오어, 중국어, 일본어, 한국어까지, 그리고 아랍어와 페르시아어는 오른쪽에서 왼쪽으로, 글자를 이어서. 다른 문자가 필요한 언어는 그 글꼴이 팩 옆에 들어 있습니다. 수정과 새 언어는 [`elf/lang`](elf/lang)으로 (언어마다 `<Language>.yml` 하나. `python3 elf/lang/ripps2lang.py check`로 확인).

<p align="center">
<img src="media/b107/06-arabic.jpg" width="32%" alt="Settings in Arabic: right to left, the letters joined">
<img src="media/b107/07-lao.jpg" width="32%" alt="Storage in Lao, the category bar and hints in Noto Sans Lao">
<img src="media/b107/04-star-left.jpg" width="32%" alt="Storage: a starred game's star at the start of its row, the titles lined up">
</p>

<a id="rip-a-disc"></a>

## 디스크 립하기

디스크를 드라이브에 넣고 **LAUNCH DISC**를 엽니다. 몇 초 뒤 유리 패널이 **RIPDISC**를 권합니다: 링이 찰 때까지 **SELECT**를 누르세요. 다음 단계에서 디스크의 종류, 크기, **걸릴 시간**, 저장 위치를 알려 줍니다. 확인한 뒤 **START**.

- **PS2 게임**은 드라이브의 DVD 또는 CD 폴더에 있는 ISO가 되어 게임 목록에 들어갑니다. FAT32 드라이브로 가는 4 GB가 넘는 게임은 대신 Open PS2 Loader 방식의 1 GB 조각과 ul.cfg로 저장됩니다. exFAT 드라이브 (USB 메모리, MX4SIO, iLink, 내장 HDD)에서는 하나의 ISO로 남습니다. 립을 시작하기 전에 드라이브의 여유 공간을 확인합니다.
- **PS1 게임**은 `EMBER/games/<Title>/`의 BIN과 CUE가 되어 Ember로 플레이할 수 있습니다.
- **음악 CD나 DVD 비디오**는 파일로 갑니다: Memory Files가 **MEDIA** (AUDIO 옆)에서 열리고 디스크는 **RIPPED**로 클립보드에 있습니다. 어느 폴더에서든 PASTE하면 그곳에 립합니다. CD는 WAV로 도착하고 (하나를 AUDIO에 복사하면 메뉴 음악에 들어갑니다), 직접 만든 DVD는 VIDEO_TS 파일로 도착합니다. 구입한 영화는 복사 방지가 있어 드라이브가 읽지 않습니다.

PS2의 USB는 느립니다 (USB 1.1, 초당 약 1 MB): DVD 전체를 USB 메모리에 담으면 한 시간 넘게 걸리고, exFAT 내장 HDD라면 그 몇 분의 일입니다. 예상 시간은 첫 립에서 콘솔의 속도를 학습합니다.

<p align="center">
<img src="media/b107/02-ripdisc-confirm.jpg" width="32%" alt="RIPDISC's confirm step: the game, its size and the ISO it becomes">
<img src="media/b107/03-ripdisc-progress.jpg" width="32%" alt="RIPDISC ripping: how much is done and the minutes left">
<img src="media/b107/05-search.jpg" width="32%" alt="Memory Files settings: SEARCH FILES in place of the MC exploit installer">
</p>

<a id="screenshots-in-game-ripshot"></a>

## 게임 중 스크린샷 (RIPSHOT)

게임 중에 L1+L2+R1+R2+SELECT+START, 그리고 **SCREENSHOT**: 메뉴를 열었을 때 화면에 있던 프레임을, 메뉴 없이. **ART** (게임의 스크린샷 이미지, 250 x 188, `_SCR`, `_SCR2`...), **MEDIA** (원본 크기, 게임 이름의 폴더에), 또는 **BOTH**를 고르세요. 각각 만들어질 파일, 크기, 남은 샷 수를 보여 줍니다. **SAVE**로 메뉴가 사라지고, **KEEP**이나 **DELETE**로 결정합니다.

샷은 게임의 필름으로 `MEDIA/RIPSHOT` (게임당 6장)에서 기다렸다가 8비트 PNG로 현상됩니다: Memory Files에서 직접 (`MEDIA/RIPSHOT`을 열고, 샷에서 VIEW, ACTIONS로 현상), 또는 **Develop Shots: Auto** (Settings > Game Launching > In-Game Menu)로 백그라운드에서 자동으로. 테마는 `SCRn` 키로 게임의 모든 샷을 보여 줍니다: RIPPS2 정보 페이지의 슬라이드쇼, RIPGRID, RIPFLOW, Adapt가 그렇게 합니다. RIPSHOT은 USB, exFAT 내장 HDD, MX4SIO, iLink의 게임에서, 빌드 117부터는 MMCE에서도 동작합니다 (SD2PSX의 SD 카드가 필름을 보관). APA HDD의 게임은 이후 빌드에서 지원됩니다.

<p align="center">
<img src="media/b108/02-where.jpg" width="32%" alt="In the game: SCREENSHOT's choices, ART, MEDIA or BOTH, with the file names, the size and the shots left">
<img src="media/b108/03-keep.jpg" width="32%" alt="The menu faded off over the frame, KEEP or DELETE at the bottom">
<img src="media/b108/06-info-shots.jpg" width="32%" alt="The info page slideshow showing the game's third shot">
</p>
<p align="center">
<img src="media/b108/04-rolls.jpg" width="32%" alt="Memory Files: MEDIA/RIPSHOT lists each game's roll and its shots">
<img src="media/b108/05-view.jpg" width="32%" alt="VIEW: a shot full screen, straight from the roll">
<img src="media/b108/07-settings.jpg" width="32%" alt="The In-Game Menu page (build 108, then under General): In-Game Menu, RIPSHOT and Develop Shots, each choice with its own hint">
</p>

<a id="your-own-sounds-and-music"></a>

## 내 사운드와 음악

`RIPPS2.elf` 옆에 `AUDIO` 폴더를 두세요. 효과음은 이벤트 이름의 `.adp` 파일로 받고 (RiptOPL의 것: `boot`, `cancel`, `confirm`, `cursor`, `message`, `transition`, `bd_connect`, `bd_disconnect`, RIPPS2의 것: `page_in`, `page_out`, `error`, `save`, `launch`, `disc`, `random`), 음악은 아무 `.ogg` (태그 없는 Ogg Vorbis), 16비트 `.wav`, 또는 (빌드 115부터) `.mp3`로 받습니다: `bgm_01 Title.ogg`와 `bgm_02 Title.ogg`로 순서와 제목이 정해지고, 빌드 105부터는 다른 이름도 그대로 나열되므로 CD에서 립한 곡의 이름을 바꿀 필요가 없습니다. Settings > Audio > Music에서 곡을 고릅니다. RIPPS2는 AUDIO (와 MEDIA)에 이 모든 것을 설명하는 `README.txt`를 씁니다. **[RIPPS2 Media Studio](tools/media-studio)**는 이 모든 일을 PC에서 합니다 (그리고 영상을 Memory Files가 재생하는 AVI로 바꿉니다): 어떤 소리나 곡으로든 이동해, 원래 소리와 PS2가 재생할 소리를 들어 보고, 그것 (또는 폴더 전체)을 `output/AUDIO`로 변환한 뒤, USB 메모리와 RIPPS2의 Memory Files로 그 폴더를 `RIPPS2.elf` 옆에 복사합니다. 내 PS2의 BIOS 덤프를 지정하면 콘솔의 메뉴 소리와 시스템 음악을 거기서 만들어 바로 쓸 수 있습니다. (`elf/theme/tools/make_adp.py`와 `make_sound_pack.py`는 여전히 명령줄에서 같은 일을 합니다.) RIPPS2는 사운드도 음악도 함께 담지 않습니다: 빌드 95부터 안에 아무것도 없으므로 `AUDIO` 폴더가 없으면 조용하고, **STATUS > SOUNDS**가 찾은 것을 알려 줍니다.

**AUDIO와 MEDIA를 둘 곳.** `AUDIO`는 `RIPPS2.elf` 옆, RIPPS2가 부팅하는 드라이브에 두세요: 부팅 때 가장 먼저 읽히고, **Fast Boot**가 켜져 있으면 (Settings > Game Sources > Cache) 부팅 소리가 설정과 함께, 드라이브와 목록이 시작되기 전에 읽히므로 탑의 첫 프레임이 나타날 때 이미 울리고 있습니다 (빌드 118부터). RIPPS2는 메모리 카드에, `AUDIO`는 드라이브에 있는 경우: **BIOS Sounds > Rip** 뒤 START가 `boot.adp` (약 360 KB)만 카드의 RIPPS2 옆에 복사하므로, 부팅 소리가 드라이브가 준비될 때가 아니라 기둥이 솟을 때 울립니다 (빌드 121부터). 그곳에는 메뉴가 울리는 것만 두세요. `MEDIA` (립한 CD와 DVD 비디오, 원본 크기 샷)는 가장 큰 드라이브용입니다: 부팅 때 아무것도 읽지 않으므로 그 드라이브의 읽기 속도는 크게 상관없습니다.

<a id="the-sound-ripps2-was-made-with"></a>

### RIPPS2를 만들 때의 소리

RIPPS2에서는 거실을 떠난 적 없는 PS2의 소리가 납니다: **Sony 콘솔 자신의 소리**, Sony의 시스템 음악, 그리고 둘러볼 때의 **Nintendo 곡 하나** (RIPPS2 디자이너 자신의 선택). 그중 어느 것도 RIPPS2에 담겨 있지 않습니다. **[RIPPS2 Media Studio](tools/media-studio)**가 [내 PS2의 BIOS 덤프](https://pcsx2.net/docs/setup/bios/) (PCSX2가 쓰는 파일)와 내가 가진 음악에서 그곳으로 데려갑니다. **Start**는 그 콘솔 소리를 완전한 `AUDIO` 폴더로 립합니다. 이것이 그 배치도입니다. 또는 PC를 건너뛰고: **Settings > Audio > BIOS Sounds > Rip**이 콘솔 자신의 소리를 바로 `AUDIO`에 씁니다: 메뉴 소리와 (빌드 89부터) BIOS 자신의 악보로 연주되는 부팅과 게임 시작 음악. 그 옆의 BIOS Music은 메뉴 음악, 시계의 곡 (또는 빨간 화면의 곡, 또는 둘 다: 빌드 112)을 립합니다. **[v1.1.2 사운드 투어](https://ripps2.pages.dev/media/b112/ripps2-v112-sounds.mp4)**는 부팅 소리부터 게임 실행까지 모두 한 번에 들려줍니다.

| | 순간 | `AUDIO` 파일 | Sony의 소리, 내 PS2에서 (Media Studio > Your BIOS) |
|:-:|---|---|---|
| ▶ | 부팅, 탑이 솟을 때 | `boot.adp` | **boot** ("Bootup") |
| ◆ | 정보 페이지나 Settings에 들어갈 때 | `page_in.adp` | **Menu sound 3** |
| ◇ | 목록으로 돌아갈 때 | `page_out.adp` | **Menu sound 2** |
| ↕ | 커서 | `cursor.adp` | **Menu sound 7** |
| ✕ | 확인 | `confirm.adp` | **Menu sound 5** |
| ○ | 취소 | `cancel.adp` | **Menu sound 13** |
| ⇄ | Launch Disc, Storage, Memory Files | `transition.adp` | **Menu sound 10** |
| ✉ | 메시지, 디스크 읽기 | `message.adp`, `disc.adp` | **Menu sound 11** |
| ✓ | 저장 | `save.adp` | **Menu sound 12** |
| ! | 오류 | `error.adp` | **Menu sound 4** |
| ★ | 게임 시작 | `launch.adp` | **PS2 로고** ("Game Boot") |
| ◀ | 드라이브 연결 | `bd_connect.adp` | **Menu sound 8** |
| ▷ | 드라이브 분리 | `bd_disconnect.adp` | **Menu sound 9** |
| ⚄ | 무작위 게임 (L2 + R2) | `random.adp` | **Menu sound 6** |

<sub>메뉴 소리의 번호는 Media Studio가 SCPH-39001 덤프를 나열하는 순서입니다. Start로 대부분은 이미 제자리에 놓입니다. 이 배치로 하려면 save, error, random, 두 드라이브 소리를 여기 적힌 메뉴 소리에서 변환하세요.</sub>

| 음악 | 곡 | 출처 | 얻는 방법 |
|---|---|---|---|
| `bgm_00 Menu.wav` | **Menu** (시계, 5:04) | PS2 시스템 음악 (Sony): 브라우저의 메인 메뉴, 시계가 연주하는 곡 | RIPPS2에서 립: **Audio Settings > BIOS Music > THE MENU MUSIC** (내 콘솔의 BIOS에서). 다른 곡을 고르지 않았을 때 재생됩니다 |
| `bgm_01 Red Screen.wav` | **Red Screen** (디스크 경고, 5:31) | PS2 시스템 음악 (Sony): 빨간 "디스크를 넣으세요" 화면의 곡 | RIPPS2에서 립: **Audio Settings > BIOS Music > THE RED SCREEN MUSIC** (같은 목록의 BOTH는 메뉴 곡과 빨간 화면 곡을 연달아 립하며, 각각 자기 파일로) |
| `bgm_01 Slideshow.ogg` | **Slideshow (Daytime)** | Wii의 [뉴스 채널](https://en.wikipedia.org/wiki/News_Channel_(Wii)), [토타카 카즈미](https://en.wikipedia.org/wiki/Kazumi_Totaka) 작곡 (Nintendo, 2006): RIPPS2가 그 템포에 맞춰 만들어진 추천곡이며, **RIPPS2 YouTube 영상의 배경 음악** (베타 소개 릴, 빌드 83 소개 릴과 쇼츠, 빌드 88 쇼츠) | 내가 가진 음원을 PC에서 [RIPPS2 Media Studio](tools/media-studio)로 변환 |
| `bgm_02 Details.ogg` | **Details** | x-Radar Portable, [PSP 시스템 음악](https://en.wikipedia.org/wiki/PlayStation_Portable_system_software) (Sony, 2010): Slideshow와 함께 **RIPPS2 YouTube 영상의 배경 음악** (베타 소개 릴이 이것으로 시작하고, 빌드 83 소개 릴과 쇼츠도) | 내가 가진 음원을 PC에서 [RIPPS2 Media Studio](tools/media-studio)로 변환 |

<a id="covers-from-one-file-art-pack"></a>

## 파일 하나로 커버를 (ART Pack)

빌드 118부터 **Settings > Game Sources > Cache > ART Pack**은 시작된 모든 드라이브의 `ART` 폴더를, 고른 드라이브의 `ART` 폴더에 있는 하나의 `art.tar`로 묶습니다. RIPPS2는 각 드라이브가 자기 이미지를 얼마나 빨리 읽는지 재고 가장 빠른 것을 맨 앞에 두므로 X로 고를 수 있습니다 (예를 들어 SD2PSX의 SD 카드). 이미지는 그대로 들어갑니다 (PNG와 JPG는 이미 압축되어 있어서 tar는 나란히 놓을 뿐이고, PC는 다른 tar처럼 엽니다). `ART` 폴더는 건드리지 않습니다. 그 뒤로 커버는 그 하나의 파일에서 인덱스를 통해 불러오며 (인덱스는 팩과 함께 쓰이므로 첫 부팅에 스캔이 필요 없음), 팩을 만든 게임의 `ART` 폴더에는 이미지마다 묻지 않습니다. 빠진 이미지조차도: 음악을 재생하는 드라이브의 읽기가 줄고 커버가 커서를 따라잡습니다. RIPPS2가 나중에 내려받거나 찍은 이미지는 바로 보이고, PC에서 복사한 이미지는 팩을 다시 만든 뒤 보입니다. Memory Files로 `art.tar`를 다른 드라이브의 `ART` 폴더에 복사할 수도 있지만, 둘러보는 드라이브에서 만드세요. 같은 버튼으로 팩을 지웁니다.

**`.tar`를 다른 `.tar`에 합치기** (빌드 123). 큰 드라이브를 한 번 마스터로 묶은 뒤, 나중에는 새 게임의 이미지만 묶어서 그 작은 `.tar`를 합치세요. ART 폴더를 모두 다시 묶을 필요가 없습니다. Memory Files에서 `.tar`에서 세모 > **MERGE A .TAR INTO THIS**: 그 `.tar`가 남길 것이 되고, RIPPS2가 합칠 후보를 나열합니다 (같은 폴더, 시작된 각 드라이브의 ART 폴더와 그 루트에서). Cache > ART Pack은 사용 중인 팩에도, 팩을 만든 직후에도 같은 것을 권합니다. 양쪽에 있는 이미지는 추가하는 쪽에서 오고, 두 게임 목록은 하나가 됩니다. 합친 결과는 남길 `.tar` 옆에 쓰이고 모든 바이트가 드라이브에 있을 때만 그 이름을 가지므로, 멈춤, 가득 찬 드라이브, 뽑힌 카드가 있어도 남길 쪽은 그대로입니다. 마지막에 대화 상자가 두 파일 이름을 보여 주고 추가한 쪽을 지울지 묻습니다 (START는 지우고 Back은 유지). 남길 쪽은 결코 후보가 되지 않습니다.

<a id="udpfs-game-libraries"></a>

## UDPFS 게임 라이브러리

UDPFS Files는 공유 폴더의 루트나 일반 하위 폴더에 있는 ISO와 함께 OPL의 `CD/`와 `DVD/` 폴더도 받아들입니다. 서버가 압축을 푸는 게임은 가상 `.iso` 이름을 유지하므로, 같은 라이브러리를 LUNA와 Neutrino에서도 쓸 수 있습니다. 탐색, 서버 지원, 형식 제한은 [UDPFS 호환성](docs/udpfs-compatibility.md)을 참고하세요.

**IGR 브랜치:** L1 + L2 + R1 + R2 + SELECT + START로 Neutrino LUNA를 거쳐 RIPPS2로 돌아올 수 있으며, MMCE 부트 카드도 복원합니다. 내장 OPL 코어도 돌아오기 전에 기록해 둔 번호 붙은 카드와 채널을 복원합니다. [IGR 설정, 요구 사항, 검증](docs/igr.md)을 참고하세요.

[릴리스와 PR 설명](docs/udpfs-layout-compatibility-release-and-pr.md)에서는 구성 변경, 서버 메타데이터 처리, 실행 시 멈춤 수정, 빌드 145와 146의 검증 결과를 설명합니다.

<a id="your-hardware"></a>

## 당신의 하드웨어

- **네트워크 어댑터와 내장 HDD.** RIPPS2는 어떤 네트워크 어댑터든 PS2SDK 자신의 DEV9 드라이버, 요즘 로더가 쓰는 것과 같은 것으로 시작하며, 두 종류를 스스로 구별합니다: 팻 모델 확장 베이의 어댑터 (SCPH-10281, SCPH-10350, 그것으로 만든 IDE와 SATA 어댑터)와 슬림의 내장 포트, 그리고 초기 일본 콘솔 (SCPH-10000부터 18000)의 PC CARD 어댑터. 고를 예전 드라이버는 없습니다. HDD는 APA든 exFAT든 똑같이 읽히고, HDPro 어댑터는 전용 드라이버를 씁니다. SMB 게임, UDPBD, 이미지 다운로드는 모두 같은 어댑터를 씁니다. 어댑터가 보이지 않으면 어댑터와 콘솔의 모델 번호를 보내 주세요.
- **VMC (가상 메모리 카드).** 게임 자신의 설정 (그 VMC 행)에서 게임 드라이브의 `VMC` 폴더에 있는 카드 이미지를 슬롯 1이나 2에 줍니다. OPL 코어에서는 USB, MX4SIO, iLink, exFAT HDD, APA HDD, SMB, MMCE에서 동작합니다. FAT32나 exFAT 드라이브에서는 카드가 연속된 하나의 파일이어야 하며, RIPPS2는 새 카드를 그렇게 만들고 **Rebuild**로 그렇지 않은 오래된 카드를 고칩니다. Neutrino에서는 USB, MX4SIO, iLink, exFAT HDD에서 동작하지만 APA HDD에서는 동작하지 않으며, 그곳에서는 게임이 그 슬롯의 진짜 카드를 씁니다. SD2PSX는 VMC 없이도 게임마다 스스로 카드를 나눌 수 있습니다 (설정의 GameID).
- **Neutrino.** RIPPS2는 어떤 버전이든 내 Neutrino를 씁니다 (빌드 135부터는 담고 있지 않으며, 찾지 못한 게임은 둘 곳을 알려 줍니다): 그 `neutrino` 폴더를 게임의 드라이브나 메모리 카드에 두거나, Settings > Game Launching > Neutrino Defaults에서 경로를 주면, RIPPS2는 그 버전이 아는 옵션만 보냅니다. 1.1.5부터 RIPPS2가 USB 드라이브에서 시작하고 게임이 exFAT 내장 HDD에 있으면 올바른 드라이브 번호가 전달됩니다 (이 조합에서 Neutrino가 닫히고 콘솔이 재부팅되었습니다).
- **RIPPS2가 몰랐던 USB 컨트롤러** (빌드 129). **Settings > Controllers > Set Up A USB Pad**: 컨트롤러를 꽂고 RIPPS2가 요청하는 각 버튼을 누르면 그 컨트롤러의 `.pad` 프로필이 쓰입니다 (RIPPS2 옆의 `PADS/VVVV_PPPP.pad`, 일반 텍스트: [형식](docs/plans/pad-spec.md)). 프로필이 있는 컨트롤러는 메뉴를 조작하고, Pad Emulator를 켜면 게임을 플레이합니다. `PADS/GAMES/<game ID>.pad`로 게임마다 버튼을 바꿀 수 있습니다. **My Pads**는 각 프로필을 확인하고 거부한 것의 문제를 알려 줍니다.
- **SMS 같은 앱.** 앱은 자신의 경로에서 시작합니다. SMS (Simple Media System)는 그것만 읽으므로 RIPPS2는 재생할 파일을 넘길 수 없습니다. 파일을 받는 SMS가 있다면 RIPPS2가 넘깁니다.

<a id="how-it-is-built"></a>

## 빌드 방식

`elf/build.sh`는 `elf/RIPTOPL_REF`에 적힌 커밋의 RiptOPL을 가져와 `elf/patches`의 패치 묶음을 적용하고, `elf/theme`에서 RIPPS2의 테마, 글꼴, 이미지를 더해 `RIPPS2.elf`를 빌드합니다. GitHub Actions가 푸시할 때마다 실행하며 ("Build RIPPS2.elf"), 그 결과물 ELF가 릴리스입니다.

RIPPS2 follows RiptOPL legacy, the C tree at [NathanNeurotic/Open-PS2-Loader](https://github.com/NathanNeurotic/Open-PS2-Loader). RiptOPL's development continues in C++, and both editions are maintained upstream, so RIPPS2 keeps merging the legacy tree's upstream fixes as they land: the OPL core's compatibility keeps advancing with them. The menus name it "RiptOPL legacy"; About names the upstream commit merged. Every build is tested in [RIPPCSX2](https://gitlab.com/akilluminati247/RIPPCSX2), RIPPS2's PCSX2 fork: a lab an AI can drive, which has already helped move the community's emulators and resource tools forward. Its toolset keeps growing, looking at the PS2 emulators and file managers in use today that have always raised the bar. Stay tuned for more.

<a id="the-web-version"></a>

## 웹 버전

RIPPS2는 웹 테마로 시작했고, 그 버전은 지금도 여기 있습니다: **라이브 데모** https://ripps2.pages.dev/

| 항목 | 여는 것 |
| --- | --- |
| **Launch Disc** | 기둥, 필드 가운데의 이중 폭발과 함께 |
| **Storage** | 기둥 앞의 엘프 선반 |
| **Memory Files** | 구슬 |

PS2 마크는 선택한 항목 아래에서 움직이며 항목 사이를 날아다닙니다: 이웃으로는 한 바퀴, 끝에서 끝으로는 동전 던지기 같은 깊은 다이빙. 라벨은 방문자의 시스템 언어를 따릅니다 (18개 언어, `?lang=fr` 등으로 바꿀 수 있음). 메뉴 글꼴로 그릴 수 없는 것은 단어 단위로 깔끔한 산세리프로 바뀝니다.

**엘프 선반:** Storage의 진열장. 탑 앞의 uOPL 나무판, 그 위에 RIPPS2 마크가 열 개: 죽은 엘프의 펠트 모자가 챙을 아래로 하고 자기 피 웅덩이에 서 있습니다. Color Theme마다 하나 (RIPPS2, Ember, Blood, Ectoplasm, Amethyst, Bone, Tangerine, Flamingo, Turquoise, Moonlight). RIPFLOW가 커버를 보여 주듯 한 번에 세 개가 보이며, 가운데 모자는 커서를 향해 돌고 (가까울수록 빨리 돕니다) 스프링 위에서 흔들립니다. Left / Right나 이웃을 탭하면 선반이 돕니다. 파란 RIPPS2 모자에서 멈춥니다. 누른 모자는 자기 Color Theme을 탑에 보냅니다 (ELF 자신의 색 행렬이므로 탑은 그 테마가 그리는 그대로 보입니다): 탭하면 필드를 가로지르는 색의 분출 후 RIPPS2 파랑으로 돌아오고, 누르고 있으면 놓을 때까지 테마가 화면 전체에 남습니다.

**세로로 든 휴대폰** (`letterbox.js`): 사이트는 화면 위쪽의 레터박스 플레이어에서 재생되며, 그 위에는 카메라 노치와 둥근 모서리뿐입니다. 가로 화면처럼 배치되고 맞게 축소됩니다. 그 아래에는 플레이어를 가리키는 위쪽 화살표, 두 손가락으로 확대하거나 휴대폰을 돌리라는 빛나는 메모, 16:9와 4:3 틀을 바꾸는 버튼 (기억됨)이 있습니다. 오른쪽 아래 각주는 RIPPS2 (vision interactive mock-up)라고 적혀 있습니다. 휴대폰을 돌리면 전체 페이지로 돌아가며, 플레이어가 보여 주던 페이지 그대로입니다. `?letterbox=1`은 데스크톱에서도 플레이어를 보여 줍니다.

**기둥:** 빛나는 모서리, 이음매, 반짝이는 셀, 에너지 펄스를 지닌 유리 데이터 탑이 반사하는 바닥 위에. 탑은 불러올 때 땅에서 솟은 뒤 숨 쉬고 출렁입니다. 커서는 물결을 보내고 클릭은 폭발을 일으킵니다. 느린 기기에서는 해상도를 맞추고, 화면 밖에서는 멈추며, 동작 줄이기 설정을 존중합니다.

**구슬:** 열두 가지 대형 (Browser Orbit, Borromean Rings, Torus Orbit, Icosahedron, Double Helix, Strange Attractor, Trefoil Knot, Mobius Strip, Klein Bottle, Golden Spiral, Lissajous, Seven-Point Star). 각각 필요한 만큼의 구슬을 쓰며, 대형 사이에서 갈라지고 합쳐집니다. ELF의 Memory Files처럼, 탭이 열릴 때와 대형이 자리 잡을 때마다 각 모양의 궤적이 빛으로 그려지고 약 2초 남았다가 사라집니다. 장면을 누르고 있으면 (또는 `L`, 컨트롤러의 L2나 Cross를 누르고 있으면) 궤적 전체를 멈춘 채로 봅니다. 누른 채 끌면 대형이 돌고, 놓으면 미끄러지다 멈춥니다 (컨트롤러의 오른쪽 스틱으로도 돕니다). 스와이프, 이름 옆의 Left / Right 아이콘, 화살표 키, 컨트롤러의 방향 버튼이나 숄더 버튼으로 바꿉니다.

로컬에서 실행하려면 폴더를 서버로 제공하고 (ES 모듈에는 웹 서버가 필요) http://localhost:8000 을 엽니다:

```bash
python -m http.server 8000
```

`?t=12`를 붙이면 기둥 인트로를 건너뛰고, `?f=3#memory-files`로 특정 대형을 엽니다 (예전 `orbs.html` 링크는 Memory Files로 갑니다).

<a id="credits"></a>

## 크레딧

RIPPS2 is designed and directed by akilluminati47 and built with Claude (Anthropic). Testers: ripto, nuno6573, zackcage6, eliminator1403, FifthFox, Mr.sus.60, lukeatmynose, ahavasi, Berion, Warksmith, and everyone testing on Discord. Issues: DarkNerdShawny and everyone who opens one (an issue is the best way to get RIPPS2 updated: be like them and [open one](https://gitlab.com/akilluminati247/RIPPS2/-/issues)). Special thanks to all the YouTube love as well: glad to help however you reach me.

RIPPS2가 기반으로 삼은 작업을 한 분들, 함께 테스트한 분들, 배움을 준 모든 분께 감사드립니다: danielnuld (NULD), darkladark (LUNA), Warksmith, ripto, Roger, thetechnomaniac, El Isra, saildot4k, krHACKen, Gageformer, rickgaiser, xlenore, hacan359, oMrRexD, ffgriever, bucanero, SP193, pcm720, xyzz, Okeanos86, CosmicScale, Thomas Pornin, lieff, Ross Ridge, Florian Maerkl, 그리고 PCSX2, ps2dev, ps2homebrew, Open PS2 Loader 팀.

- [RiptOPL](https://github.com/NathanNeurotic/Open-PS2-Loader) legacy by NathanNeurotic and the [Open PS2 Loader](https://github.com/ps2homebrew/Open-PS2-Loader) team (AFL-3.0), which RIPPS2 is built on. Their full credits are on RIPPS2's About page.
- [Neutrino](https://github.com/rickgaiser/neutrino), [rickgaiser](https://github.com/rickgaiser) (AFL-3.0). 작고 빠른 모듈식 장치 에뮬레이터로 RIPPS2의 두 번째 게임 코어입니다: RIPPS2는 어떤 버전이든 내 Neutrino를 찾아 씁니다. RIPPS2.elf는 빌드 134까지 그 빌드를 담았습니다 ([`elf/neutrino`](elf/neutrino/README.md)). Settings > Game Launching의 Default Loader Core에서 고르세요.
- [xeRAbora](https://github.com/hacan359/xerabora), [hacan359](https://github.com/hacan359): PC의 RetroAchievements 클라이언트와, RIPPS2가 RiptOPL을 통해 물려받은 콘솔 쪽 RetroAchievements 코드 (MIT / AFL-3.0). **LEFT TO HUNT**는 포트 18280의 대시보드에 있는 `GET /state` 엔드포인트를 읽습니다. 이것은 문서화된 콘솔 프로토콜의 일부가 아니어서 알파 사이에 바뀔 수 있으므로, RIPPS2는 제작자가 권하는 **[v0.1.0-alpha.18](https://github.com/hacan359/xerabora/releases/tag/v0.1.0-alpha.18)**에 고정되어 있습니다 (alpha.10은 불안정하고, LEFT TO HUNT가 읽는 `checked_only` 키는 alpha.11 이후의 `/state`에만 있습니다). 그 버전의 `/state` 코드로 확인했으며 다른 버전은 테스트하지 않았습니다.
- [ESR](https://gitlab.com/ffgriever/esr/), ffgriever: Launch Disc는 ESR 디스크에 내 것을 실행합니다.
- [Ember](https://github.com/Gageformer/Ember/releases), Gageformer, PS2용 PS1 에뮬레이터: RIPPS2는 게임이 있는 드라이브의 `EMBER` 폴더에서 내 `ember.elf`를 실행합니다 (빌드 71부터 112까지는 그 Beta-2 빌드를 담았습니다. [`elf/ember`](elf/ember/README.md)). PS1 BIOS는 직접 준비하세요.
- [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/), krHACKen: 내 것으로 PS1 게임을 실행하며, RIPPS2가 드라이브와 메모리 카드에서 찾습니다 ([`elf/popstarter`](elf/popstarter/README.md)).
- [PS2BBL](https://github.com/israpps/PlayStation2-Basic-BootLoader), El Isra (israpps), 그리고 [PS2BBL Extended](https://github.com/saildot4k/PlayStation2-Basic-BootLoader-Extended), saildot4k: BOOT LOCK은 그 설정을 편집해 콘솔이 RIPPS2를 실행하게 합니다 (빌드 116부터 FreeMcBoot와 OSDMenu의 설정도). 빌드 134부터 RIPPS2.elf는 [BIBLE](https://gitlab.com/akilluminati247/BIBLE)을(를) 담고 있습니다. akilluminati47의 PS2BBL Extended 포크로, 모든 빌드를 akilluminati47가 서명했으며, **Boot Loader > Manage**이(가) 설치하고 업데이트합니다 (빌드 69~133은 El Isra의 PS2BBL 1.2.0을 담았습니다). GPL-3.0 라이선스와 소스는 [`elf/bible`](elf/bible/README.md)에 있습니다. 빌드 138부터 카드 연결은 El Isra의 [KELFBinder](https://github.com/israpps/KELFBinder) IOPRP 이미지를 부팅합니다 (GPL-3.0, [`elf/kelfbinder`](elf/kelfbinder/README.md)에 데이터로 포함). 암호화는 본체가 하며 키는 필요 없습니다.
- **MMCE 카드**: SD2PSX의 [sd2psXtd](https://sd2psxtd.github.io/) 펌웨어, 예를 들어 [SD2PSXTD](https://github.com/LinkRetro/SD2PSXTD-Hardware) 카드를 [mmceman](https://github.com/ps2-mmce/mmceman) (ps2-mmce)으로 읽습니다: 게임, VMC, 설정이 카드의 SD에. **펌웨어를 최신으로 유지하세요** ([sd2psxtd.github.io/download](https://sd2psxtd.github.io/download)). 카드에서 게임을 압축하려면 sd2psXtd 1.4.0 이상이 필요합니다 (완성된 이미지를 이름 바꾸기로 배치). RIPPS2는 먼저 카드에 물어보므로, 오래된 펌웨어라면 무엇이든 시작하기 전에 알 수 있고 그곳에서는 압축할 수 없습니다. 카드는 여유 공간을 알려 줄 수 없으므로 1.4.0에서도 압축 전 공간 확인은 없습니다: 게임과 그 ZSO가 나란히 들어갈 공간을 남겨 두세요 (카드가 가득 차면 작업이 멈추고 쓴 것을 지웁니다).
- [wLaunchELF](https://github.com/ps2homebrew/wLaunchELF), ps2homebrew 팀, 그리고 wLaunchELF R3Z, NathanNeurotic: Memory Files 브라우저와 그 설정 그리드의 동작 모델.
- [Apollo Save Tool](https://github.com/bucanero/apollo-ps2), bucanero: 세이브 도구 (PSU, 카드 이미지)의 모델. 코드는 RIPPS2 고유의 것으로 형식을 보고 작성했습니다.
- [ps2sdk](https://github.com/ps2dev/ps2sdk), ps2dev 팀: 메모리 카드 파일 시스템 (mcman)과 USB 키보드 드라이버.
- mymc, Ross Ridge, 그리고 [mymcplus](https://github.com/thestr4ng3r/mymcplus), Florian Maerkl: RIPPS2의 카드 이미지 쓰기는 이것들로 검증합니다.
- [minimp3](https://github.com/lieff/minimp3), lieff (CC0 1.0, 퍼블릭 도메인): Memory Files와 AUDIO의 MP3 재생, 빌드 115부터, RiptOPL의 `thirdparty/minimp3`에 수정 없이.
- Planet N Compact, [Iconian Fonts](https://www.iconian.com) (`assets/master.ttf`), 그리고 Planet N Condensed (`elf/theme/fonts/ripps2_condensed.ttf`, 빌드 115부터 `builtin:ripps2condensed`로 내장, Adapt 목록의 글꼴). [RIPPS2 Sleek](https://gitlab.com/akilluminati247/RIPPS2-fonts) (Regular, Bold, Bold Case)은 RIPPS2를 위해 그렸습니다. 그 저장소가 TTF와 WOFF2 글꼴을 OFL로 제공합니다.
- 웹 버전: [three.js](https://threejs.org) r160, MIT (`vendor/LICENSE` 참고). [Albert Sans](https://github.com/usted/Albert-Sans), SIL Open Font License (`vendor/fonts/OFL.txt` 참고).
- 웹 목업의 엘프 선반 (Storage, [ripps2.pages.dev](https://ripps2.pages.dev/))은 [uOPL](https://github.com/SlimPugGamer/uOPL)의 나무판 위에 서 있습니다 (`gfx/plank.png`, AFL-3.0).
- RIPPS2 마크, 파란 모자를 쓴 죽은 엘프는 오리지널입니다: three.js (MIT)로 `media/deadelf/scene.html`에서 렌더링했으며 (모든 각도와 색은 `media/deadelf`에), 벡터 버전은 `assets/ripps2-deadelf.svg`에 있습니다.
- 빌드 83 소개 릴과 쇼츠 (YouTube)는 Details (x-Radar Portable, PSP 시스템 음악, Sony), Wii 뉴스 채널의 토타카 카즈미가 만든 Slideshow (Daytime) (Nintendo, 2006), PS2 자신의 Menu 테마 (Sony)에 맞춰 만들었습니다. 빌드 66 소개 릴은 Slideshow (Daytime)에 맞췄습니다. 빌드 55 소개 릴의 음악은 오리지널입니다. 테스트에 보이는 게임 이미지는 커뮤니티의 OPL 이미지 데이터베이스에서 온 것으로 RIPPS2의 일부가 아닙니다.

---

비공식 팬 프로젝트입니다. PlayStation, PS1, PS2, PlayStation 로고, PS2 로고는 Sony Interactive Entertainment의 상표입니다. 이 프로젝트는 Sony와 제휴하거나 Sony의 승인을 받지 않았습니다.

<p align="center"><sub><b>RIPPS2</b> <a href="https://ripps2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2/-/releases/permalink/latest/downloads/RIPPS2.elf">download</a> &middot; <a href="https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/">psx-place</a><br><b>BIBLE</b> <a href="https://bible-ps2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/BIBLE">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/BIBLE/-/releases/permalink/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/bible.51524/">psx-place</a><br><b>RIPPCSX2</b> <a href="https://rippcsx2.pages.dev/">site</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPCSX2">repo</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPCSX2/-/releases/permalink/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/rippcsx2.51549/">psx-place</a><br><a href="https://gitlab.com/akilluminati247/RIPPS2-themes">테마</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2-fonts">글꼴</a> &middot; <a href="https://discord.gg/Z7m9u5kby">Discord</a> &middot; <a href="https://gitlab.com/akilluminati247/RIPPS2/-/tree/main/tools/media-studio">Media</a></sub></p>

