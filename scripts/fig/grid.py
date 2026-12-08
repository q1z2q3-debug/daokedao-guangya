# -*- coding: utf-8 -*-
"""田字格：300×300，楷字一格。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
PAPER = (247, 244, 238)
INK = (37, 33, 29)
LINE = (150, 140, 126)

CHARS = {1: '诂', 2: '言', 3: '训', 4: '亲', 5: '室',
         6: '器', 7: '乐', 8: '天', 9: '地', 10: '丘',
         11: '山', 12: '水', 13: '草', 14: '木', 15: '虫',
         16: '鱼', 17: '鸟', 18: '兽', 19: '畜'}
SS = 2

def build(n):
    ch = CHARS[n]
    S = 300 * SS
    img = Image.new('RGB', (S, S), PAPER)
    d = ImageDraw.Draw(img)
    m = 24 * SS
    d.rectangle([m, m, S - m, S - m], outline=INK, width=SS)
    cx, cy = S // 2, S // 2
    for i in range(0, S - 2 * m, 6 * SS):
        d.line([m + i, cy, m + i + 3 * SS, cy], fill=LINE, width=max(1, SS // 2))
        d.line([cx, m + i, cx, m + i + 3 * SS], fill=LINE, width=max(1, SS // 2))
    f = ImageFont.truetype(SERIF, int(S * 0.46))
    bb = d.textbbox((0, 0), ch, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), ch, font=f, fill=INK)
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'tian')
    os.makedirs(out, exist_ok=True)
    img.resize((300, 300), Image.LANCZOS).save(os.path.join(out, '%03d.png' % n))
    print('grid', n, ch)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(CHARS)
    for n in ns:
        build(n)
