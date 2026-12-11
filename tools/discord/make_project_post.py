"""Rich Discord posts for BIBLE and RIPPCSX2, as detailed as RIPPS2's Test me (make_test_embed.py; the user, 11/17: "update
the bible and rippcsx2 rich embeds so they match the level of detail the ripps2 embed gets"): two cards. The first has the
project's mark as its author icon, the title, the pitch, where to get it, and the animated banner (make_card_gif.py); the
second what is new in sections, a numbered test list, how to report, and a footer with the mark. Files ride along (Discord
here: 20 MB a file, 10 files a message); --split cuts a bigger one into 20 MB parts (name.001, .002 ...: 7-Zip joins them).

    python make_project_post.py --project bible --notes notes/bible-moved.md [--gif banner.gif] --release URL
        [--right WORD] [--under LINE] [--attach FILE ...] [--split FILE ...] [--out DIR] [--post]

Without --gif the banner is drawn: "Kill it | BIBLE" (or --right), the GitLab address (or --under) typed under it.

notes.md as make_test_embed.py reads it (# pitch, ## sections, ## Test list, ## Report). {sha256:NAME} and {mb:NAME} in it
become the SHA-256 and size of an attached or split file. --post sends to the project's webhook, read from the environment
(RIPPS2_DISCORD_WEBHOOK_BIBLE, RIPPCSX2_WEBHOOK: ~/.ripps2/discord.env), never written to a file or printed."""
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
import uuid

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_test_embed import parse_notes  # noqa: E402  the same notes format

PROJECTS = {
    'bible': {'name': 'BIBLE', 'mark': 'bible-mark.png', 'color': 0x2A6BD6, 'site': 'https://bible-ps2.pages.dev/',
              'env': 'RIPPS2_DISCORD_WEBHOOK_BIBLE', 'test': 'What to test on your PS2'},
    'rippcsx2': {'name': 'RIPPCSX2', 'mark': 'rippcsx2-mark.png', 'color': 0x3C82F0, 'site': 'https://rippcsx2.pages.dev/',
                 'env': 'RIPPCSX2_WEBHOOK', 'test': 'What to test'},
}
PART = 20 * 1000 * 1000
MAX_FILES = 10


def icon(project, size=256):
    """The bare mark (the user, 11/17: "i like the bare icons branding"): trimmed to what it draws, fitted into a
    size x size square, transparent round it, scaled premultiplied so its edges keep their colour."""
    m = Image.open(os.path.join(HERE, 'marks', PROJECTS[project]['mark'])).convert('RGBA')
    m = m.crop(m.getchannel('A').getbbox())
    k = size / max(m.size)
    m = m.convert('RGBa').resize((max(1, round(m.width * k)), max(1, round(m.height * k))), Image.LANCZOS).convert('RGBA')
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    im.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
    return im


def split(path, out):
    """path in PART-byte parts in out (name.001 ...), each checked back: the parts joined are the file."""
    data = open(path, 'rb').read()
    name = os.path.basename(path)
    parts = []
    for i in range((len(data) + PART - 1) // PART):
        p = os.path.join(out, '%s.%03d' % (name, i + 1))
        open(p, 'wb').write(data[i * PART:(i + 1) * PART])
        parts.append(p)
    assert b''.join(open(p, 'rb').read() for p in parts) == data, name
    return parts


def fill(text, sources):
    def sub(m):
        kind, name = m.group(1), m.group(2)
        path = sources[name]
        if kind == 'sha256':
            return hashlib.sha256(open(path, 'rb').read()).hexdigest()
        return '%.1f' % (os.path.getsize(path) / 1e6)
    return re.sub(r'\{(sha256|mb):([^}]+)\}', sub, text)


def payload(project, notes_text, gif_name, release, footer):
    p = PROJECTS[project]
    tmp = os.path.join(os.path.dirname(gif_name) or '.', '.notes.md')
    open(tmp, 'w', encoding='utf-8').write(notes_text)
    pitch, sections = parse_notes(tmp)
    os.remove(tmp)
    news, tests, report = [], [], ''
    for title, lines in sections:
        if title.lower() == 'test list':
            tests = [l[2:] if l.startswith('- ') else l for l in lines]
        elif title.lower() == 'report':
            report = '\n'.join(lines)
        else:
            news.append((title, lines))
    # the bare mark at the card's top right, as the sites' own Discord cards have it (ripps2.pages.dev)
    head = {'color': p['color'], 'author': {'name': p['name'], 'url': p['site']},
            'thumbnail': {'url': 'attachment://%s-icon.png' % project},
            'title': pitch, 'url': release, 'image': {'url': 'attachment://' + os.path.basename(gif_name)},
            'description': '**[Release page](%s)**  |  **[Website](%s)**  |  **[Source](https://gitlab.com/akilluminati247/%s)**'
                           % (release, p['site'], p['name'])}
    body = {'color': p['color'], 'fields': []}
    for title, lines in news[:6]:
        value = '\n'.join(lines)
        assert len(value) <= 1024, (title, len(value))
        body['fields'].append({'name': title, 'value': value, 'inline': False})
    chunk, start, n = '', 1, 1
    for t in tests:
        line = '`%2d` %s\n' % (n, t)
        if len(chunk) + len(line) > 1000:
            body['fields'].append({'name': '%s (%d to %d)' % (p['test'], start, n - 1), 'value': chunk, 'inline': False})
            chunk, start = '', n
        chunk += line
        n += 1
    if chunk:
        body['fields'].append({'name': p['test'] + (' (%d to %d)' % (start, n - 1) if start > 1 else ''), 'value': chunk, 'inline': False})
    if report:
        body['fields'].append({'name': 'Tell us', 'value': report[:1024], 'inline': False})
    body['footer'] = {'text': footer, 'icon_url': 'attachment://%s-icon.png' % project}
    size = sum(len(e.get('title', '')) + len(e.get('description', '')) + len(e.get('footer', {}).get('text', '')) +
               sum(len(f['name']) + len(f['value']) for f in e.get('fields', [])) for e in (head, body))
    assert size <= 6000, size
    text = json.dumps([head, body], ensure_ascii=False)
    assert '—' not in text and '–' not in text, 'no em or en dashes'
    return {'content': '', 'embeds': [head, body], 'allowed_mentions': {'parse': []}}, size


def post(project, data, files):
    url = os.environ.get(PROJECTS[project]['env'], '')
    if not url.startswith('https://discord.com/api/webhooks/'):
        sys.exit('%s is not set to a Discord webhook URL (load ~/.ripps2/discord.env)' % PROJECTS[project]['env'])
    b = uuid.uuid4().hex
    parts = [('--%s\r\nContent-Disposition: form-data; name="payload_json"\r\nContent-Type: application/json\r\n\r\n' % b).encode() +
             json.dumps(data).encode() + b'\r\n']
    for i, path in enumerate(files):
        kind = {'.gif': 'image/gif', '.png': 'image/png'}.get(os.path.splitext(path)[1].lower(), 'application/octet-stream')
        parts.append(('--%s\r\nContent-Disposition: form-data; name="files[%d]"; filename="%s"\r\nContent-Type: %s\r\n\r\n'
                      % (b, i, os.path.basename(path), kind)).encode() + open(path, 'rb').read() + b'\r\n')
    parts.append(('--%s--\r\n' % b).encode())
    req = urllib.request.Request(url + '?wait=true', data=b''.join(parts), method='POST',
                                 headers={'Content-Type': 'multipart/form-data; boundary=%s' % b,
                                          'User-Agent': 'RIPPS2-research/1.0 (links.akilluminati47.pages.dev)'})
    with urllib.request.urlopen(req, timeout=1800) as r:
        msg = json.loads(r.read().decode())
    print('posted, message id', msg.get('id'), 'with', len(msg.get('attachments', [])), 'files')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--project', choices=sorted(PROJECTS), required=True)
    ap.add_argument('--notes', required=True)
    ap.add_argument('--gif', default='', help='a ready banner; without it: "Kill it | <NAME>" animated (make_card_gif.py)')
    ap.add_argument('--right', default='', help="the banner's right word (default: the project's name)")
    ap.add_argument('--under', default='', help="the banner's line (default: the project's GitLab address)")
    ap.add_argument('--release', required=True)
    ap.add_argument('--footer', required=True)
    ap.add_argument('--attach', action='append', default=[])
    ap.add_argument('--split', action='append', default=[], help='a file over 20 MB: sent in 20 MB parts')
    ap.add_argument('--out', default='.')
    ap.add_argument('--post', action='store_true')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if not a.gif:  # the user, 11/17: every project's banner says Kill it, animated over its night
        from make_card_gif import render
        name = PROJECTS[a.project]['name']
        a.gif = os.path.join(a.out, '%s-kill-it.gif' % a.project)
        render(a.project, 'Kill it', a.right or name, a.under or 'gitlab.com/akilluminati247/' + name, a.gif)
    ic = os.path.join(a.out, '%s-icon.png' % a.project)
    icon(a.project).save(ic, optimize=True)
    sources, files = {}, [a.gif, ic]
    for f in a.attach:
        sources[os.path.basename(f)] = f
        files.append(f)
    for f in a.split:
        sources[os.path.basename(f)] = f
        files += split(f, a.out)
    assert len(files) <= MAX_FILES and all(os.path.getsize(f) <= PART for f in files), 'over 10 files or 20 MB a file'
    data, size = payload(a.project, fill(open(a.notes, encoding='utf-8').read(), sources), a.gif, a.release, a.footer)
    jp = os.path.join(a.out, 'post-%s.json' % a.project)
    json.dump(data, open(jp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('%s: card text about %d of 6000; %d files (%s)' % (jp, size, len(files), ', '.join(os.path.basename(f) for f in files)))
    if a.post:
        post(a.project, data, files)


if __name__ == '__main__':
    main()
