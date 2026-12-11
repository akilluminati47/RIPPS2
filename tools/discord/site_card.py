"""site_card.py <bible|rippcsx2> <site index.html> <ripps2 index.html> [--write]: a site's Discord card, laid out as
ripps2.pages.dev's (the user, 11/17: "lay them out more like ripps2 embed is with icon in top right and [website capture]",
"make sure the content is very close in character count so the three appear matching"): Discord's Component Embed in
`<script id="discord:component-embed">` (a section with the title link, the line under it and a small line, the bare mark
as its thumbnail at the top right; the loop as the picture; About and three lines; four buttons), and the Open Graph and
Twitter picture tags pointing at the same loop. Every text line is printed beside RIPPS2's with both lengths, and must stay
within 4 characters of it; the JSON stays under Discord's 3000 bytes."""
import json
import re
import sys

V = '20261118'
CARDS = {
    'bible': {
        'site': 'https://bible-ps2.pages.dev/', 'name': 'BIBLE', 'color': 0x2A6BD6,
        'thumb': 'assets/bible-mark-1024.png', 'thumb_alt': 'BIBLE brand icon',
        'gif': 'assets/discord-loop.gif', 'w': 560, 'h': 315,
        'gif_alt': 'A Trinitron shows BIBLE\'s splash and blows up, a BRAVIA comes back in its place, shows it too and blows up',
        'title': 'Here lies the Word . . .',
        'line': 'BIBLE | in the beginning. Starts RIPPS2 or any ELF from your memory card, USB, HDD, MX4SIO or MMCE the moment '
                'it\'s on. Boot Loader for Sony PlayStation 2',
        'small': '(Signed for every PS2 region)',
        'about': [
            'A PlayStation 2 boot loader that starts RIPPS2, an ELF or a browser from any of your drives.',
            'Built on PS2BBL for real PS2 hardware, with signed builds and every setting kept in one file.',
            'Explore the project, get the latest build, or join the community using the links below.'],
        'buttons': [('Website', 'https://bible-ps2.pages.dev/'), ('PSX-Place', 'https://www.psx-place.com/threads/bible.51524/'),
                    ('GitLab', 'https://gitlab.com/akilluminati247/BIBLE'), ('Links', 'https://links.akilluminati47.pages.dev')],
    },
    'rippcsx2': {
        'site': 'https://rippcsx2.pages.dev/', 'name': 'RIPPCSX2', 'color': 0x3C82F0,
        'thumb': 'assets/rippcsx2-logo-1024.png', 'thumb_alt': 'RIPPCSX2 brand icon',
        'gif': 'assets/discord-loop.gif', 'w': 560, 'h': 315,
        'gif_alt': 'A fat PS2 turns, blows up and comes back as a slim, which turns back and blows up in its turn',
        'title': 'Here lie two PS2s . . .',
        'line': 'RIPPCSX2 | the PS2 test lab. Run ELFs, homebrew and OPL as a PS2 does, see true 720p and 1080i, then blow it '
                'up. Test Lab Emulator for Sony PlayStation 2',
        'small': '(PCSX2 2.9.96, Windows + Linux)',
        'about': [
            'A PlayStation 2 emulator for testing ELFs, homebrew, themes and OPL as a real PS2 runs them.',
            'Built on PCSX2, with HD modes shown as an HDTV shows them and the EE\'s breakpoint for menus.',
            'Explore the project, get the latest build, or join the community using the links below.'],
        'buttons': [('Website', 'https://rippcsx2.pages.dev/'), ('PSX-Place', 'https://www.psx-place.com/threads/rippcsx2.51549/'),
                    ('GitLab', 'https://gitlab.com/akilluminati247/RIPPCSX2'), ('Links', 'https://links.akilluminati47.pages.dev')],
    },
}
EMBED = re.compile(r'(<script id="discord:component-embed" type="application/json">)(.*?)(</script>)', re.S)


def card(c):
    gif = c['site'] + c['gif'] + '?v=' + V
    return {'component': {'type': 17, 'accent_color': c['color'], 'components': [
        {'type': 9, 'components': [
            {'type': 10, 'content': '# **[%s](%s)**' % (c['title'], c['site'])},
            {'type': 10, 'content': c['line']},
            {'type': 10, 'content': '-# ' + c['small']}],
         'accessory': {'type': 11, 'media': {'url': c['site'] + c['thumb']}, 'description': c['thumb_alt']}},
        {'type': 12, 'items': [{'media': {'url': gif}, 'description': c['gif_alt']}]},
        {'type': 10, 'content': '**About %s**' % c['name']},
        *({'type': 10, 'content': '• ' + a} for a in c['about']),
        {'type': 1, 'components': [{'type': 2, 'style': 5, 'label': l, 'url': u} for l, u in c['buttons']]},
    ]}}


def texts(j):
    out = []
    def walk(x):
        if x.get('type') == 10:
            t = x['content']
            t = re.sub(r'^# \*\*\[(.*)\]\(.*\)\*\*$', r'\1', t)
            t = re.sub(r'^-# ', '', t)
            out.append(t.replace('**', ''))
        for k in x.get('components', []):
            walk(k)
    walk(j['component'])
    return out


def main():
    kind, page, ref = sys.argv[1], sys.argv[2], sys.argv[3]
    c = CARDS[kind]
    data = card(c)
    text = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    assert len(text.encode('utf-8')) < 3000, len(text.encode('utf-8'))
    assert '—' not in text and '–' not in text
    mine = texts(data)
    theirs = texts(json.loads(EMBED.search(open(ref, encoding='utf-8').read()).group(2)))
    bad = []
    for a, b in zip(theirs, mine):
        off = len(b) - len(a)
        print('%4d %4d %+3d  %s' % (len(a), len(b), off, b[:70]))
        if abs(off) > 4 and not b.startswith('About '):
            bad.append(b[:40])
    print('JSON %d bytes; RIPPS2 lines %d, these %d' % (len(text.encode()), len(theirs), len(mine)))
    if bad or len(mine) != len(theirs):
        sys.exit('lengths differ from RIPPS2\'s by more than 4: %s' % bad)
    if '--write' not in sys.argv:
        return
    s = open(page, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    gif, alt = c['site'] + c['gif'] + '?v=' + V, c['gif_alt']
    tags = [('property="og:image"', gif), ('property="og:image:type"', 'image/gif'), ('property="og:image:width"', str(c['w'])),
            ('property="og:image:height"', str(c['h'])), ('property="og:image:alt"', alt),
            ('name="twitter:image"', gif), ('name="twitter:image:alt"', alt)]
    for attr, val in tags:
        tag = '<meta %s content="%s">' % (attr, val.replace('"', '&quot;'))
        s, n = re.subn(r'<meta %s content="[^"]*">' % re.escape(attr), lambda m: tag, s)
        if not n:  # a new one goes after twitter:card (found again each time: the replacements move it)
            anchor = re.search(r'<meta name="twitter:card"[^>]*>', s)
            s = s[:anchor.end()] + nl + tag + s[anchor.end():]
    script = '<script id="discord:component-embed" type="application/json">%s</script>' % text
    if EMBED.search(s):
        s = EMBED.sub(lambda m: script, s)
    else:
        last = list(re.finditer(r'<meta name="twitter:[^>]*>', s))[-1]
        s = s[:last.end()] + nl + script + s[last.end():]
    open(page, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', page)


if __name__ == '__main__':
    main()
