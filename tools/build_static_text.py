"""发布前把文字内容写进 index.html，给搜索引擎和不运行 JavaScript 的访客看。

GitHub Pages 发布时自动运行（.github/workflows/pages.yml），只改发布用的副本：
  1. <noscript> 里换成完整的文字版（中文 + English），内容来自 data/content.json 和 data/memories.json
  2. <head> 里加一段 JSON-LD（schema.org Person），让搜索引擎知道这是谁的主页、有哪些链接
用法：
  python tools/build_static_text.py _site
"""

from __future__ import annotations

import json
import re
import sys
from html import escape
from pathlib import Path


def pick(v, lang):
    if isinstance(v, dict) and ('zh' in v or 'en' in v):
        return v.get(lang) or v.get('zh') or v.get('en')
    return v


def text_version(c: dict, memories: list, lang: str) -> str:
    t = lambda v: pick(v, lang)  # noqa: E731
    h = lambda s: escape(str(s or ''))  # noqa: E731
    zh = lang == 'zh'
    out = [f'<section lang="{"zh-CN" if zh else "en"}">']
    name = t(c['profile']['name'])
    out.append(f'<h1>{h(name)}{" 的像素小屋" if zh else "’s Pixel Room"}</h1>')
    out.append(f'<p>{h(t(c["profile"]["tagline"]))}</p>')
    out += [f'<p>{h(p)}</p>' for p in t(c['profile'].get('intro')) or []]

    if c.get('experience'):
        out.append(f'<h2>{"经历" if zh else "Experience"}</h2><ul>')
        for e in c['experience']:
            bullets = ''.join(f'<li>{h(b)}</li>' for b in t(e.get('bullets')) or [])
            out.append(f'<li><b>{h(t(e["role"]))} · {h(t(e["org"]))}</b> {h(e.get("period"))}<ul>{bullets}</ul></li>')
        out.append('</ul>')
    if c.get('projects'):
        out.append(f'<h2>{"项目" if zh else "Projects"}</h2><ul>')
        for p in c['projects']:
            name_html = h(t(p['name']))
            if p.get('link'):
                name_html = f'<a href="{h(p["link"])}">{name_html}</a>'
            out.append(f'<li><b>{name_html}</b>: {h(t(p.get("oneLiner")))}</li>')
        out.append('</ul>')
    if c.get('timeline'):
        out.append(f'<h2>{"时间线" if zh else "Timeline"}</h2><ul>')
        for e in c['timeline']:
            out.append(f'<li>{h(e.get("period"))} {h(t(e.get("title")))} · {h(t(e.get("org")))}: {h(t(e.get("text")))}</li>')
        out.append('</ul>')
    if c.get('skills'):
        out.append(f'<h2>{"技能" if zh else "Skills"}</h2><ul>')
        for g in c['skills']:
            out.append(f'<li>{h(t(g["name"]))}: {h(" / ".join(i["name"] for i in g.get("items", [])))}</li>')
        out.append('</ul>')
    titles = {'education': ('教育', 'Education'), 'awards': ('荣誉', 'Awards'), 'now': ('最近在忙', 'Now'),
              'hobbies': ('爱好', 'Hobbies'), 'reading': ('书单', 'Reading'), 'learning': ('正在学习', 'Learning'),
              'goals': ('今年想做的事', 'Goals')}
    for sid, (tz, te) in titles.items():
        items = ((c.get('sections') or {}).get(sid) or {}).get('items') or []
        if not items:
            continue
        out.append(f'<h2>{tz if zh else te}</h2><ul>')
        for it in items:
            bits = [h(t(it.get('title')))]
            if it.get('meta'):
                bits.append(h(t(it['meta'])))
            line = ' · '.join(bits) + (f': {h(t(it["text"]))}' if it.get('text') else '')
            out.append(f'<li>{line}</li>')
        out.append('</ul>')
    if memories:
        out.append(f'<h2>{"照片和故事" if zh else "Photos and stories"}</h2><ul>')
        for m in memories:
            out.append(f'<li><b>{h(t(m.get("title")))}</b> {h(m.get("date"))}: {h(t(m.get("story")))}</li>')
        out.append('</ul>')
    ct = c.get('contact') or {}
    out.append(f'<h2>{"联系我" if zh else "Contact"}</h2><ul>')
    if ct.get('email'):
        out.append(f'<li><a href="mailto:{h(ct["email"])}">{h(ct["email"])}</a></li>')
    for link in ct.get('links') or []:
        out.append(f'<li><a href="{h(link["url"])}">{h(link["label"])}</a></li>')
    if ct.get('resume'):
        out.append(f'<li><a href="{h(ct["resume"])}">{"简历" if zh else "Résumé"}</a></li>')
    out.append('</ul></section>')
    return '\n'.join(out)


def person_ld(c: dict, site_url: str) -> str:
    ct = c.get('contact') or {}
    data = {
        '@context': 'https://schema.org',
        '@type': 'Person',
        'name': pick(c['profile']['name'], 'en'),
        'description': pick(c['profile'].get('tagline'), 'en'),
        'url': site_url,
        'sameAs': [link['url'] for link in ct.get('links') or []],
    }
    if ct.get('email'):
        data['email'] = f'mailto:{ct["email"]}'
    return json.dumps({k: v for k, v in data.items() if v}, ensure_ascii=False).replace('</', '<\\/')


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit('用法：python tools/build_static_text.py <站点目录>')
    site = Path(sys.argv[1])
    content = json.loads((site / 'data' / 'content.json').read_text(encoding='utf-8'))
    scene = json.loads((site / 'data' / 'scene.json').read_text(encoding='utf-8'))
    mem_file = site / 'data' / 'memories.json'
    memories = json.loads(mem_file.read_text(encoding='utf-8')).get('memories', []) if mem_file.exists() else []
    site_url = (scene.get('site') or {}).get('url', '')

    index = site / 'index.html'
    html = index.read_text(encoding='utf-8')
    body = '\n'.join([
        '<style>#app{display:none}.static-text{max-width:720px;margin:0 auto;padding:24px;color:#fbcda6;'
        'font:16px/1.6 system-ui,"Microsoft YaHei","PingFang SC",sans-serif}.static-text a{color:#fdb644}'
        '.static-text h1,.static-text h2{color:#fdb644}</style>',
        '<div class="static-text">',
        '<p>这个小屋需要 JavaScript 才能逛；下面是文字版。This room needs JavaScript; here is the text version.</p>',
        text_version(content, memories, 'zh'),
        text_version(content, memories, 'en'),
        '</div>',
    ])
    html, n = re.subn(r'<noscript>.*?</noscript>', lambda _: f'<noscript>\n{body}\n</noscript>', html, count=1, flags=re.S)
    if n != 1:
        sys.exit('index.html 里没找到 <noscript>')
    ld = f'  <script type="application/ld+json">{person_ld(content, site_url)}</script>\n</head>'
    html = html.replace('</head>', ld, 1)
    index.write_text(html, encoding='utf-8', newline='\n')
    print(f'文字版：已写入 {index}（{len(body) // 1024} KB），并加上 JSON-LD')


if __name__ == '__main__':
    main()
