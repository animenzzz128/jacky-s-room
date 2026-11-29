"""发布前把像素字体裁成「网站实际用到的字」，从 ~700 KB 降到一百多 KB。

GitHub Pages 发布时自动运行（.github/workflows/pages.yml），只改发布用的副本，仓库里保留完整字体。
用法：
  pip install fonttools brotli
  python tools/subset_font.py _site          # _site = prototype/ 的副本

收集的文字：站点里所有 .json / .js / .html / .css 文件中的字符，再加上 ASCII 和常用中英文标点。
网站的文字都来自这些文件（照片摆件的文字在 data/memories.json），所以裁完不会缺字；
真缺字时浏览器会退回系统字体，不会显示方块。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from fontTools import subset

FONT = Path('assets/fonts/fusion-pixel-12px-zh_hans.woff2')
EXTRA = ''.join(chr(c) for c in range(0x20, 0x7F)) + '，。、！？：；“”‘’（）【】《》〈〉「」『』…—–·～￥％＋－×÷→←↑↓★☆♪♫✓✗①②③④⑤'


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for k, x in v.items():
            yield k
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def collect(site: Path) -> set[str]:
    chars = set(EXTRA)
    for p in site.rglob('*'):
        if p.suffix not in {'.json', '.js', '.html', '.css'} or not p.is_file():
            continue
        text = p.read_text(encoding='utf-8')
        chars.update(text)
        if p.suffix == '.json':  # 也解开 \\uXXXX 转义
            for s in strings(json.loads(text)):
                chars.update(s)
    return {c for c in chars if ord(c) >= 0x20}


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit('用法：python tools/subset_font.py <站点目录>')
    site = Path(sys.argv[1])
    font = site / FONT
    before = font.stat().st_size
    chars = collect(site)
    opts = subset.Options()
    opts.flavor = 'woff2'
    opts.layout_features = ['*']
    opts.name_IDs = ['*']
    opts.notdef_outline = True
    f = subset.load_font(str(font), opts)
    s = subset.Subsetter(opts)
    s.populate(text=''.join(sorted(chars)))
    s.subset(f)
    subset.save_font(f, str(font), opts)
    after = font.stat().st_size
    print(f'字体裁剪：{len(chars)} 个字符，{before / 1024:.0f} KB → {after / 1024:.0f} KB')


if __name__ == '__main__':
    main()
