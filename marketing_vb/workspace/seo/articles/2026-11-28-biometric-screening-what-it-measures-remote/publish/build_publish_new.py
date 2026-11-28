"""final.md -> WordPress publish files for a NEW post (theme: title / description / featured / intro / content).

Usage: build_publish_new.py <article_dir> <intro_until_heading> <manifest_extra.json>
Writes <article_dir>/publish/{content.html, intro.html, faq-jsonld.html, manifest.json}
"""
import json, re, sys, html
from pathlib import Path
import markdown

A = Path(sys.argv[1])
raw = (A / 'final.md').read_text(encoding='utf-8')
body = raw.split('\n---', 2)[-1] if raw.startswith('---') else raw
body = body.split('\n', 1)[1] if body.startswith('\n') or body.startswith('---') else body
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
lines = [l.rstrip() for l in body.split('\n')]

# drop H1 and the cover image (cover = featured image)
cover = None
out = []
for l in lines:
    if l.startswith('# ') or re.match(r'^By [A-Z][a-z]+ [A-Z][a-z]+$', l.strip()):
        continue
    m = re.match(r'^!\[([^\]]*)\]\((images/[^)]+)\)$', l.strip())
    if m and cover is None:
        cover = (m.group(1), m.group(2).split('/', 1)[1])
        continue
    out.append(l)
text = '\n'.join(out)

SPLIT = '\n' + sys.argv[2]
i = ('\n' + text).find(SPLIT) - 1
intro_md, content_md = text[:i].strip(), text[i:].strip()

def inline(md):
    h = markdown.markdown(md.strip())
    return re.sub(r'^<p>|</p>$', '', h.strip())

images = []
def img_html(alt, src, cap, href=None):
    if src.startswith('images/'):
        f = src.split('/', 1)[1]
        images.append({'file': f, 'alt': alt})
        img = f'<img class="wp-image-{{{{ID:{f}}}}}" src="{{{{SRC:{f}}}}}" alt="{html.escape(alt, quote=True)}"/>'
    else:
        img = f'<img src="{src}" alt="{html.escape(alt, quote=True)}"/>'
    if href:
        img = f'<a href="{href}">{img}</a>'
    capt = f'<figcaption>{inline(cap)}</figcaption>' if cap else ''
    return f'\n\n<figure>{img}{capt}</figure>\n\n'

L = content_md.split('\n')
res, k = [], 0
NONCAP = ('#', '!', '-', '|', '[', '*Disclaimer')
while k < len(L):
    l = L[k].strip()
    m = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$', l)
    m2 = re.match(r'^\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)$', l)
    if m or m2:
        nxt = L[k + 1].strip() if k + 1 < len(L) else ''
        cap = nxt if nxt and not nxt.startswith(NONCAP) else ''
        if m2:
            res.append(img_html(m2.group(1), m2.group(2), cap, m2.group(3)))
        else:
            res.append(img_html(m.group(1), m.group(2), cap))
        k += 2 if cap else 1
        continue
    if re.match(r'^\[Book a demo\]\(([^)]+)\)$', l):
        url = re.match(r'^\[Book a demo\]\(([^)]+)\)$', l).group(1)
        res.append(f'\n\n<p data-wp-button="1"><a href="{url}">Book a demo</a></p>\n\n')
        k += 1
        continue
    res.append(L[k])
    k += 1
content_html = markdown.markdown('\n'.join(res), extensions=['tables'])
content_html = content_html.replace('<p data-wp-button="1">', '<p class="bf-button">')
intro_html = markdown.markdown(intro_md)

# FAQPage JSON-LD from the FAQ section
faq = []
fm = re.search(r'\n## (?:FAQ|Frequently asked questions)\n(.*?)(\n## |\Z)', '\n' + content_md, re.S)
for q, a in re.findall(r'### (.+?)\n\n(.+?)(?=\n### |\Z)', fm.group(1).strip() + '\n', re.S):
    a_txt = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a.strip())
    a_txt = re.sub(r'[*_]{1,2}', '', a_txt)
    faq.append({'@type': 'Question', 'name': q.strip(), 'acceptedAnswer': {'@type': 'Answer', 'text': ' '.join(a_txt.split())}})
jsonld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq}
faq_html = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + '</script>'

P = A / 'publish'
P.mkdir(exist_ok=True)
(P / 'content.html').write_text(content_html, encoding='utf-8')
(P / 'intro.html').write_text(intro_html, encoding='utf-8')
(P / 'faq-jsonld.html').write_text(faq_html, encoding='utf-8')
seen, imgs = set(), []
for im in ([{'file': cover[1], 'alt': cover[0]}] if cover else []) + images:
    if im['file'] not in seen:
        seen.add(im['file'])
        im['title'] = im['file'].rsplit('.', 1)[0].replace('-', ' ')
        imgs.append(im)
man = json.load(open(sys.argv[3], encoding='utf-8'))
man.update({'featured': cover[1] if cover else None, 'images': imgs, 'faq_questions': [x['name'] for x in faq]})
(P / 'manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding='utf-8')
print('images', len(imgs), 'faq', len(faq), 'content chars', len(content_html), 'intro chars', len(intro_html))
print('placeholders', content_html.count('{{SRC:'), 'buttons', content_html.count('bf-button'), 'figures', content_html.count('<figure>'), 'tables', content_html.count('<table>'))
