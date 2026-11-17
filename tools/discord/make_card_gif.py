"""Animated banners for the Discord posts of BIBLE and RIPPCSX2 (the user, 11/17: "animated text on a perfect quality gif like
we got for uandroid webcam, use the sleek font for both"): the RIPPS2 banner's layout (make_test_embed.py: the mark at the
left, "Left | Right" in RIPPS2 Sleek, a line under it), each over its own night, with the words animated. From build 171
RIPPS2's Test me banner is one too, and every project's says "Kill it" (make_test_embed.py, make_project_post.py).

    python make_card_gif.py --kind ripps2|bible|rippcsx2 --left "Kill it" --right BIBLE --under "gitlab.com/..." --out banner.gif

The loop: the mark's light breathes; the left word's letters rise in one by one, the bar grows, the right word's letters
follow, the line under it types out behind a caret, a light runs across the title, it holds, then the words fade for the
next loop. Every frame is drawn at twice the size and halved (smooth edges at sub-pixel motion), and ffmpeg gives the
whole loop one 256-colour palette from every frame with an ordered dither (no banding in the skies), as uAndroid Webcam's
og.gif is made. The background is the same in every frame, so only what moves is stored again."""
import argparse
import math
import os
import random
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'elf', 'theme', 'fonts')
W, H, SS, FPS = 1280, 480, 2, 25  # the RIPPS2 banner's size; drawn at SS times, 25 frames a second

KINDS = {
    # name: (mark file from here, sky top, sky horizon, the haze, title colour, bar colour, right word colour, line colour)
    'bible': ('marks/bible-mark.png', (2, 6, 22), (10, 34, 96), (42, 107, 214), (246, 249, 255), (64, 136, 255), (168, 204, 255), (150, 170, 212)),
    'rippcsx2': ('marks/rippcsx2-mark.png', (3, 5, 14), (12, 26, 70), (60, 130, 240), (246, 249, 255), (96, 150, 255), (176, 200, 255), (150, 165, 205)),
    # RIPPS2's Test me banner from build 171 (the user, 11/17: this style, "Kill it", for RIPPS2 and the others): the dead
    # elf, in the static banner's colours (make_test_embed.py)
    'ripps2': ('../../media/deadelf/ripps2-deadelf-bluehat.png', (2, 5, 18), (12, 33, 108), (20, 60, 160), (245, 248, 255), (90, 140, 255), (160, 195, 255), (150, 165, 205)),
}


def font(size, name='ripps2_sleek_case.ttf'):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease_out(t):
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = min(1.0, max(0.0, t))
    return 3 * t * t - 2 * t * t * t


def mark(kind, box):
    """The project's mark alone, trimmed to what it draws, fitted into box x box, scaled premultiplied (no dark fringe)."""
    m = Image.open(os.path.join(HERE, KINDS[kind][0])).convert('RGBA')
    m = m.crop(m.getchannel('A').getbbox())
    k = box / max(m.size)
    m = m.convert('RGBa').resize((max(1, round(m.width * k)), max(1, round(m.height * k))), Image.LANCZOS).convert('RGBA')
    out = Image.new('RGBA', (box, box), (0, 0, 0, 0))
    out.alpha_composite(m, ((box - m.width) // 2, (box - m.height) // 2))
    return out


def background(kind):
    """The night behind the words, at SS times: a sky to a hazy horizon, stars, a floor running to the horizon, and the
    kind's own touch (BIBLE: a soft band of light like its boot splash's; RIPPCSX2: its emblem large and faint, and a
    fine grid, a lab's bench)."""
    _, top, hor, haze, *_ = KINDS[kind]
    w, h = W * SS, H * SS
    sky = Image.new('RGB', (1, h))
    for y in range(h):
        t = (y / h) ** 2.1
        sky.putpixel((0, y), tuple(int(top[i] + (hor[i] - top[i]) * t) for i in range(3)))
    im = sky.resize((w, h)).convert('RGBA')
    glow = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((w * 0.12, h * 0.6, w * 0.88, h * 1.35), fill=haze + (120,))
    if kind == 'bible':  # the splash's band of light across the screen
        gd.rectangle((0, h * 0.66, w, h * 0.72), fill=haze + (90,))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70 * SS)))
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))  # ImageDraw writes RGBA pixels as they are: draw on a layer, composite it
    d = ImageDraw.Draw(lay)
    rnd = random.Random(kind)
    for _ in range(170):  # stars
        x, y = rnd.uniform(0, w), rnd.uniform(0, h * 0.62)
        r = rnd.choice((0.6, 0.8, 1.0, 1.4)) * SS
        d.ellipse((x - r, y - r, x + r, y + r), fill=(205, 220, 255, rnd.randint(50, 170)))
    horizon, cx = h * 0.7, w / 2
    for k in range(-16, 17):  # the floor, brighter toward the middle
        a = int(120 - 70 * min(1, abs(k) / 16))
        d.line((cx + k * 22 * SS, horizon, cx + k * 230 * SS, h), fill=haze + (a,), width=SS)
    im.alpha_composite(lay)  # the floor's cross lines move: floor() draws them in each frame
    line = Image.new('RGBA', (w, h), (0, 0, 0, 0))  # the horizon: a thin bright line in its own glow
    ImageDraw.Draw(line).rectangle((0, horizon - SS, w, horizon + SS), fill=tuple(min(255, c + 90) for c in haze) + (230,))
    im.alpha_composite(line.filter(ImageFilter.GaussianBlur(9 * SS)))
    im.alpha_composite(line.filter(ImageFilter.GaussianBlur(2 * SS)))
    im.alpha_composite(line)
    if kind == 'rippcsx2':  # its emblem, large and faint at the right, and a fine grid over the sky
        em = mark(kind, int(h * 0.95))
        em.putalpha(em.getchannel('A').point(lambda a: a * 0.10))
        im.alpha_composite(em.filter(ImageFilter.GaussianBlur(2 * SS)), (int(w * 0.70), int(h * 0.05)))
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for x in range(0, w, 40 * SS):
            d.line((x, 0, x, horizon), fill=(90, 130, 220, 14), width=SS)
        for y in range(0, int(horizon), 40 * SS):
            d.line((0, y, w, y), fill=(90, 130, 220, 14), width=SS)
        im.alpha_composite(lay)
    elif kind == 'bible':  # BIBLE: a faint light falling from the top, behind the title (RIPPS2: the night alone)
        beam = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(beam).polygon([(w * 0.30, 0), (w * 0.52, 0), (w * 0.62, h * 0.7), (w * 0.12, h * 0.7)], fill=haze + (34,))
        im.alpha_composite(beam.filter(ImageFilter.GaussianBlur(40 * SS)))
    shade = Image.new('RGBA', (w, h), (0, 0, 0, 0))  # a dark band behind the words, as the RIPPS2 banner has
    ImageDraw.Draw(shade).rectangle((0, 0, w, h * 0.5), fill=(1, 4, 14, 140))
    im.alpha_composite(shade.filter(ImageFilter.GaussianBlur(40 * SS)))
    return im


def floor(kind, phase):
    """The floor's cross lines, at SS times, `phase` (0 to 1) of the way toward the viewer: drawn into the floor's strip
    only (the horizon down), each frame, so the floor runs and the sky stays still."""
    haze = KINDS[kind][3]
    w, h = W * SS, H * SS
    horizon = int(h * 0.7)
    strip = Image.new('RGBA', (w, h - horizon), haze + (0,))
    d = ImageDraw.Draw(strip)
    for r in range(0, 9):
        k = (r + phase) / 8.0
        if k <= 0:
            continue
        y = (h - horizon) * k ** 1.8
        d.line((0, y, w, y), fill=haze + (int(30 + 80 * k),), width=SS)
    return strip, horizon


def glyphs(text, size, colour, x, y):
    """Each letter of `text` as its own sprite (the word's kerning kept: a letter sits where the whole word puts it)."""
    f = font(size * SS)
    out, pen = [], 0.0
    for i, ch in enumerate(text):
        adv = f.getlength(text[:i + 1]) - f.getlength(text[:i])
        if ch.strip():
            box = f.getbbox(ch)
            pad = 6 * SS
            # the letter's own colour at no alpha under it, so its smoothed edges keep their colour (no dark fringe)
            im = Image.new('RGBA', (int(box[2] - box[0]) + 2 * pad, int(box[3] - box[1]) + 2 * pad), colour + (0,))
            ImageDraw.Draw(im).text((pad - box[0], pad - box[1]), ch, font=f, fill=colour + (255,))
            out.append((im, x * SS + f.getlength(text[:i]) + box[0] - pad, y * SS + box[1] - pad))
        pen += adv
    return out, f.getlength(text) / SS


def put(frame, sprite, x, y, alpha):
    if alpha <= 0.003:
        return
    s = sprite if alpha >= 0.997 else sprite.copy()
    if alpha < 0.997:
        s.putalpha(s.getchannel('A').point(lambda a: int(a * alpha)))
    frame.alpha_composite(s, (int(round(x)), int(round(y))))


def render(kind, left, right, under, out):
    _, _, _, haze, c_title, c_bar, c_right, c_line = KINDS[kind]
    bg = background(kind)
    m = mark(kind, 140 * SS)
    big, small = 104, 40
    lg, lw = glyphs(left, big, c_title, 232, 58)
    bar_x = 232 + lw + 34
    rg, rw = glyphs(right, big, c_right, bar_x + 30 + 34, 58)
    fsmall = font(small * SS)
    title_box = (232 * SS, 50 * SS, int((bar_x + 64 + rw) * SS) + 20, 170 * SS)

    t_left, stagger = 0.15, 0.07
    t_bar = t_left + stagger * len(left) + 0.15
    t_right = t_bar + 0.3
    t_line = t_right + 0.05 * len(right) + 0.35
    t_glint = t_line + 0.04 * len(under) + 0.5
    t_fade = t_glint + 3.6
    total = t_fade + 0.5
    frames = int(round(total * FPS))
    # the mark's light, blurred once: each frame only scales how strong it is
    halo = Image.new('RGBA', (320 * SS, 300 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((40 * SS, 30 * SS, 236 * SS, 226 * SS), fill=haze + (110,))
    halo = halo.filter(ImageFilter.GaussianBlur(26 * SS))
    halo_a = halo.getchannel('A')

    tmp = tempfile.mkdtemp(prefix='cardgif-')
    try:
        for n in range(frames):
            t = n / FPS
            fade = 1 - ease_in_out((t - t_fade) / 0.4)
            im = bg.copy()
            strip, horizon = floor(kind, (t / total * 3) % 1.0)  # three runs a loop, so it joins up
            im.alpha_composite(strip, (0, horizon))
            # the mark: its light breathes, the mark itself always there
            pulse = 0.55 + 0.45 * (0.5 - 0.5 * math.cos(2 * math.pi * t / total))
            h = halo.copy()
            h.putalpha(halo_a.point(lambda a: int(a * pulse)))
            im.alpha_composite(h)
            im.alpha_composite(m, (66 * SS, 56 * SS))
            # the left word, letter by letter: up and in
            for i, (g, x, y) in enumerate(lg):
                k = ease_out((t - t_left - i * stagger) / 0.45)
                put(im, g, x, y + (1 - k) * 34 * SS, k * fade)
            # the bar grows from its middle
            fx = Image.new('RGBA', im.size, c_line + (0,))  # the bar, the line and its caret, opaque, put in at `fade`
            d = ImageDraw.Draw(fx)
            k = ease_out((t - t_bar) / 0.3)
            if k > 0:
                mid, half = 112 * SS, 46 * SS * k
                d.rounded_rectangle((bar_x * SS, mid - half, (bar_x + 9) * SS, mid + half), radius=4 * SS, fill=c_bar + (255,))
            # the right word, letter by letter: in from the right
            for i, (g, x, y) in enumerate(rg):
                k = ease_out((t - t_right - i * 0.05) / 0.4)
                put(im, g, x + (1 - k) * 46 * SS, y, k * fade)
            # the line under it types out, a caret ahead of it
            typed = int(max(0, min(len(under), (t - t_line) / 0.04)))
            if t >= t_line:
                d.text((236 * SS, 178 * SS), under[:typed], font=fsmall, fill=c_line + (255,))
                if typed < len(under) or (t - t_line - len(under) * 0.04) % 0.5 < 0.25 and t < t_glint + 0.6:
                    cx = 236 * SS + fsmall.getlength(under[:typed]) + 4 * SS
                    d.rectangle((cx, 186 * SS, cx + 4 * SS, 220 * SS), fill=c_bar + (230,))
            put(im, fx, 0, 0, fade)
            # a light runs across the title once
            g = (t - t_glint) / 0.7
            if 0 < g < 1:
                x0, y0, x1, y1 = title_box
                band = Image.new('L', (x1 - x0, y1 - y0), 0)
                bx = (x1 - x0 + 300 * SS) * ease_in_out(g) - 150 * SS
                ImageDraw.Draw(band).polygon([(bx - 40 * SS, 0), (bx + 40 * SS, 0), (bx + 10 * SS, y1 - y0), (bx - 70 * SS, y1 - y0)], fill=200)
                band = band.filter(ImageFilter.GaussianBlur(14 * SS))
                text = Image.new('L', band.size, 0)  # where the title's letters are, now
                for g2, x, y in lg + rg:
                    text.paste(g2.getchannel('A'), (int(x) - x0, int(y) - y0), g2.getchannel('A'))
                light = Image.new('RGBA', band.size, (255, 255, 255, 0))
                light.putalpha(Image.composite(band, Image.new('L', band.size, 0), text))
                im.alpha_composite(light, (x0, y0))
            im.convert('RGB').reduce(SS).save(os.path.join(tmp, '%04d.png' % n))
        ff = shutil.which('ffmpeg')
        if not ff:
            raise SystemExit('make_card_gif: ffmpeg is needed for the palette')
        graph = ('split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];'
                 '[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle')
        subprocess.run([ff, '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                        '-filter_complex', graph, '-loop', '0', '-gifflags', '+transdiff', out], check=True, stdin=subprocess.DEVNULL)
        still = os.path.splitext(out)[0] + '-still.png'  # the held frame, for README headers and previews
        shutil.copy(os.path.join(tmp, '%04d.png' % int((t_glint + 1.5) * FPS)), still)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('%s: %d frames, %.2f s, %d KB' % (out, frames, frames / FPS, os.path.getsize(out) // 1024))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kind', choices=sorted(KINDS), required=True)
    ap.add_argument('--left', required=True)
    ap.add_argument('--right', required=True)
    ap.add_argument('--under', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    render(a.kind, a.left, a.right, a.under, a.out)


if __name__ == '__main__':
    main()
