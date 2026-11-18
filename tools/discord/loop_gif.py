"""loop_gif.py <frames dir> <out.gif> [width]: the loop capture_site_loop.mjs kept, as a GIF for a site's Discord preview.

Each frame is scaled down (Lanczos, from 1280 x 720) and gets the site's white flash back (an HTML overlay the canvas read
does not see: 0.72 strong, gone in 0.17 s, at every blow and respawn; one at the loop's end carries over into frame 0, so the
join reads as one respawn). ffmpeg gives the loop one palette from every frame, with an ordered dither (no banding in the
dark floor), and keeps only what changes between frames."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

src, out = sys.argv[1], sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 560  # RIPPS2's own preview GIF is 560 x 315
meta = json.load(open(os.path.join(src, 'frames.json')))
L, fps = meta['loop'], meta['fps']
events = [f['at'] + 0.025 for f in meta['flashes']]  # each event is drawn one step (25 ms) after the time it was set off
tmp = tempfile.mkdtemp(prefix='loopgif-')
try:
    for i, tl in enumerate(meta['frames']):
        im = Image.open(os.path.join(src, '%04d.png' % i)).convert('RGB')
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        at = tl + 0.025
        a = 0.0
        for e in events:
            d = (at - e) % L
            if d < 0.17:
                a = max(a, 0.72 * (1 - d / 0.17))
        if a > 0:
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), a)
        im.save(os.path.join(tmp, '%04d.png' % i))
    ff = shutil.which('ffmpeg')
    graph = ('split[a][b];[a]palettegen=max_colors=192:stats_mode=full[p];'
             '[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle')
    subprocess.run([ff, '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(fps), '-i', os.path.join(tmp, '%04d.png'),
                    '-filter_complex', graph, '-loop', '0', '-gifflags', '+transdiff', out], check=True, stdin=subprocess.DEVNULL)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('%s: %d frames, %.2f s, %d KB' % (out, len(meta['frames']), len(meta['frames']) / fps, os.path.getsize(out) // 1024))
