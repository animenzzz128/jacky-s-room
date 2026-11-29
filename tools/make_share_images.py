"""生成网站图标和链接预览图（分享到微信 / LinkedIn / iMessage 时显示的那张图）。

用法（在仓库根目录）：
  pip install fonttools brotli      # 读像素字体用
  python tools/make_share_images.py

输出到 prototype/assets/share/：
  icon-48.png            浏览器标签页图标（角色的脸，原尺寸像素）
  apple-touch-icon.png   180×180，手机「添加到主屏幕」的图标
  og.png                 1200×630，链接预览图（房间放大 2 倍 + 标题）
换了背景图或名字以后重新运行。
"""

from __future__ import annotations

import io
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PROTO = ROOT / 'prototype'
OUT = PROTO / 'assets' / 'share'
FONT = PROTO / 'assets' / 'fonts' / 'fusion-pixel-12px-zh_hans.woff2'

PLUM = (0x2C, 0x16, 0x1A)
INK = (0x1C, 0x12, 0x15)
AMBER = (0xFD, 0xB6, 0x44)
APRICOT = (0xFB, 0xCD, 0xA6)
FACE = (240, 128)  # 角色脸的中心（room-full.png 坐标）


def pixel_font(size: int) -> ImageFont.FreeTypeFont:
    from fontTools.ttLib import TTFont  # woff2 → ttf，Pillow 读不了 woff2

    f = TTFont(str(FONT))
    f.flavor = None
    buf = io.BytesIO()
    f.save(buf)
    buf.seek(0)
    return ImageFont.truetype(buf, size)


def crop_face(room: Image.Image, size: int) -> Image.Image:
    x, y = FACE[0] - size // 2, FACE[1] - size // 2
    return room.crop((x, y, x + size, y + size))


def main() -> None:
    scene = json.loads((PROTO / 'data' / 'scene.json').read_text(encoding='utf-8'))
    content = json.loads((PROTO / 'data' / 'content.json').read_text(encoding='utf-8'))
    name = content['profile']['name']
    name_zh = name['zh'] if isinstance(name, dict) else name
    name_en = name['en'] if isinstance(name, dict) else name
    room = Image.open(PROTO / scene['background']).convert('RGB')
    OUT.mkdir(parents=True, exist_ok=True)

    # 图标：背景图本身就是 wink 的样子，正好当招牌表情
    crop_face(room, 48).save(OUT / 'icon-48.png')
    crop_face(room, 60).resize((180, 180), Image.Resampling.NEAREST).save(OUT / 'apple-touch-icon.png')

    # 链接预览：房间 ×2 放在上面，下面一行像素字标题（字号 24 = 12 的 2 倍，保持清晰）
    og = Image.new('RGB', (1200, 630), PLUM)
    big = room.resize((room.width * 2, room.height * 2), Image.Resampling.NEAREST)
    x0, y0 = (1200 - big.width) // 2, 22
    d = ImageDraw.Draw(og)
    d.rectangle((x0 - 6, y0 - 6, x0 + big.width + 5, y0 + big.height + 5), fill=INK)
    og.paste(big, (x0, y0))
    d.fontmode = '1'  # 不做抗锯齿
    font = pixel_font(24)
    title = f'{name_zh} 的像素小屋'
    sub = f"{name_en}'s Pixel Room"
    tw = d.textlength(title, font=font)
    sw = d.textlength(sub, font=font)
    gap = 36
    tx = (1200 - (tw + gap + sw)) / 2
    ty = y0 + big.height + 16
    d.text((round(tx), ty), title, font=font, fill=AMBER)
    d.text((round(tx + tw + gap), ty), sub, font=font, fill=APRICOT)
    og.save(OUT / 'og.png', optimize=True)

    for p in sorted(OUT.iterdir()):
        print(f'{p.relative_to(ROOT).as_posix()}  {Image.open(p).size}  {p.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
