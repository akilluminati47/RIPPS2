"""RIPPS2 build 167: All Games keeps the game under the cursor when its new rows go in (the user on hardware, 166: the list
came back "a game or so behind where I was" once loading was done). The cursor's game is read again under the GUI lock, with
the old rows still published, right before the page is cleared and the new rows go in."""
import os
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(src, signature):
    start = src.index(signature)
    return src[start:src.index('\n}\n', start) + 3]


umg = body(rd('src/opl.c'), 'static void updateMenuFromGameList(opl_io_module_t *mdl)')
lock = umg.find('mixAtomic = 1;\n        guiLock();')
reread = umg.find('snprintf(keepStartup, sizeof(keepStartup), "%s", s);', lock)
clear = umg.find('clearMenuGameListLocked(mdl);')
publish = umg.find('mixPublishStaged(mdl->support);')
if lock < 0 or reread < 0 or not (lock < reread < clear < publish):
    fail.append('updateMenuFromGameList: the cursor\'s game is not read again under the lock before the new rows go in')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build167: All Games keeps the game under the cursor OK')
