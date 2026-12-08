# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random, math
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)

def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d

def P(x, y):
    return (int(x * SS), int(y * SS))

def ink(d, pts, w=2.2, col=INK, jit=0.7):
    """折线笔触：带轻微抖动，两遍叠画。"""
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))

def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    ink(d, pts, w=w, col=col)

def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)

def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)

def caption(d, x, y, s, size=15, col=FADE):
    """竖排题款，右列先读。"""
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')

def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')

# ---------- 五个场景 ----------

def sc_gui(d):
    """001 释诂：左列尔雅八字、右列广雅八字，中间一「始」相接。"""
    txt(d, 380, 34, '釋詁第一　左立例　右接例', 14, FADE)
    box(d, 272, 172, 328, 220, w=2.4)
    txt(d, 300, 196, '始', 25, INK, True)
    left = ['初', '哉', '首', '基', '肇', '祖', '元', '胎']
    right = ['古', '昔', '先', '創', '作', '造', '朔', '業']
    ys = [70 + i * 36 for i in range(8)]
    for i, ch in enumerate(left):
        y = ys[i]
        txt(d, 104, y, ch, 20, INK)
        ink(d, [(124, y), (272, 196)], w=1.1, col=FADE, jit=0.35)
        dot(d, 104, y + 15, 2.0, FADE)
    for i, ch in enumerate(right):
        y = ys[i]
        txt(d, 596, y, ch, 20, INK)
        ink(d, [(576, y), (328, 196)], w=1.1, col=ZHE, jit=0.35)
        dot(d, 596, y + 15, 2.0, ZHE)
    txt(d, 104, 380, '爾雅　八字', 12, FADE)
    txt(d, 596, 380, '廣雅　十七字', 12, ZHE)
    seal(d, 676, 300)

def sc_yan(d):
    """002 释言：上带同义两字（连线），下带同语两写（只并置）。"""
    txt(d, 380, 40, '釋言第二　上：同義兩字　下：一語兩寫', 14, FADE)
    ups = [('央', '極', '中', 62), ('息', '歸', '返', 266), ('奉', '貢', '獻', 470)]
    for (a, b, xz, x) in ups:
        txt(d, x, 100, a, 19, INK)
        txt(d, x + 40, 100, b, 19, INK)
        ink(d, [(x + 4, 124), (x + 46, 124)], w=1.3, col=INK)
        ink(d, [(x + 76, 100), (x + 104, 100)], w=1.2, col=FADE)
        box(d, x + 112, 84, x + 152, 116, w=1.5, col=FADE)
        txt(d, x + 132, 100, xz, 18, INK, True)
    ink(d, [(56, 156), (704, 156)], w=1.0, col=(200, 188, 172))
    lows = [('經', '徑'), ('害', '割'), ('卦', '挂')]
    for k, (a, b) in enumerate(lows):
        x = 150 + k * 230
        txt(d, x, 214, a, 20, INK)
        txt(d, x, 268, b, 20, ZHE)
        ink(d, [(x + 5, 230), (x + 5, 250)], w=1.6, col=ZHE)
        dot(d, x + 5, 240, 2.0, ZHE)
    txt(d, 380, 320, '連者為義　挨者為語', 13, FADE)
    seal(d, 676, 300)

def sc_xun(d):
    """003 释训：上带叠字（同一字回响），下带联语（二字以声相连）。"""
    txt(d, 380, 34, '釋訓第三　上：疊字　下：聯語', 14, FADE)
    ups = [('顯', '著', 66), ('濟', '敬', 274), ('戰', '懼', 482)]
    for (a, xz, x) in ups:
        txt(d, x, 100, a, 18, INK)
        txt(d, x + 28, 100, a, 18, INK)
        box(d, x - 12, 80, x + 54, 118, w=1.3, col=FADE)
        ink(d, [(x + 68, 100), (x + 94, 100)], w=1.2, col=FADE)
        txt(d, x + 110, 100, xz, 18, INK, True)
    ink(d, [(56, 144), (704, 144)], w=1.0, col=(200, 188, 172))
    lows = [('從', '容', '舉動', 66), ('委', '蛇', '逶衺', 274), ('無', '慮', '都凡', 482)]
    for (a, b, xz, x) in lows:
        txt(d, x, 212, a, 18, INK)
        txt(d, x + 28, 212, b, 18, INK)
        ink(d, [(x - 4, 230), (x + 10, 244), (x + 26, 248), (x + 42, 244), (x + 56, 230)], w=1.5, col=ZHE)
        ink(d, [(x + 68, 212), (x + 94, 212)], w=1.2, col=FADE)
        txt(d, x + 110, 212, xz, 17, INK, True)
    txt(d, 380, 318, '同字曰疊　異字曰聯　皆以聲成', 13, FADE)
    seal(d, 676, 294)

def sc_qin(d):
    """004 释亲：上带四声一称，下带一声一义。"""
    txt(d, 380, 34, '釋親第四　上：四聲一稱　下：一聲一義', 14, FADE)
    for (ch, x) in [('翁', 300), ('爸', 352), ('爹', 404), ('㸙', 456)]:
        txt(d, x, 92, ch, 17, INK)
    ink(d, [(298, 108), (462, 108)], w=1.2, col=FADE)
    ink(d, [(380, 108), (380, 128)], w=1.2, col=FADE)
    box(d, 352, 128, 408, 164, w=1.6, col=ZHE)
    txt(d, 380, 146, '父', 20, ZHE, True)
    ink(d, [(110, 190), (650, 190)], w=1.0, col=(200, 188, 172))
    pairs = [('父', '榘', 125), ('母', '牧', 260), ('妻', '齊', 395), ('婦', '服', 530)]
    for (a, b, x) in pairs:
        txt(d, x, 252, a, 18, INK)
        ink(d, [(x + 18, 252), (x + 36, 252)], w=1.1, col=FADE)
        dot(d, x + 37, 252, 1.6, ZHE)
        ink(d, [(x + 38, 252), (x + 56, 252)], w=1.1, col=FADE)
        box(d, x + 62, 234, x + 106, 270, w=1.4, col=ZHE)
        txt(d, x + 84, 252, b, 18, ZHE, True)
    txt(d, 380, 330, '四聲一稱　一聲一義', 13, FADE)
    seal(d, 676, 306)

def sc_gong(d):
    """005 释室：一宅四剖——门·堂·室·竈，各出其部件。"""
    txt(d, 380, 34, '釋室第五　一宅四剖：門·堂·室·竈', 14, FADE)
    parts = [('門', '闥·扉·牡', 112), ('堂', '堭·壂·坫', 272), ('室', '房·櫳·庉', 432), ('竈', '脣·窗·甄', 592)]
    for (name, sub, x) in parts:
        ink(d, [(x - 46, 138), (x, 106), (x + 46, 138)], w=1.8, col=INK)
        ink(d, [(x - 36, 138), (x, 114), (x + 36, 138)], w=1.0, col=FADE)
        ink(d, [(x - 46, 138), (x - 46, 186)], w=1.1, col=FADE)
        ink(d, [(x + 46, 138), (x + 46, 186)], w=1.1, col=FADE)
        txt(d, x, 170, name, 20, ZHE, True)
        txt(d, x, 212, sub, 12, FADE)
    ink(d, [(56, 240), (704, 240)], w=1.0, col=(200, 188, 172))
    for x in (112, 272, 432):
        ink(d, [(x + 20, 258), (x + 34, 258)], w=1.2, col=FADE)
        ink(d, [(x + 34, 258), (x + 30, 254)], w=1.0, col=FADE)
        ink(d, [(x + 34, 258), (x + 30, 262)], w=1.0, col=FADE)
    txt(d, 380, 300, '自外而內　一宅有序', 13, FADE)
    seal(d, 676, 276)

def sc_qi(d):
    """006 释器：四器四用——盛·炊·饮·藏，器形与用对举。"""
    import math
    def ell(cx, cy, rx, ry, n=44):
        return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    txt(d, 380, 34, '釋器第六　四器四用：盛·炊·飲·藏', 14, FADE)
    cols = [('盛', '罌·瓮·瓿', 110), ('炊', '鬲·鍑·鬹', 270), ('飲', '盞·爵·卮', 430), ('藏', '笥·匵·匧', 590)]
    x, cy = 110, 106
    ink(d, ell(x, cy, 32, 26), w=1.6, col=INK)
    ink(d, [(x - 22, cy - 24), (x - 22, cy - 33), (x + 22, cy - 33), (x + 22, cy - 24)], w=1.3, col=INK)
    ink(d, [(x - 26, cy - 33), (x + 26, cy - 33)], w=1.1, col=FADE)
    ink(d, [(x - 15, cy + 24), (x + 15, cy + 24)], w=1.1, col=FADE)
    x, cy = 270, 100
    ink(d, ell(x, cy, 30, 24), w=1.6, col=INK)
    ink(d, [(x - 24, cy + 21), (x - 29, cy + 42)], w=1.5, col=INK)
    ink(d, [(x, cy + 24), (x, cy + 44)], w=1.5, col=INK)
    ink(d, [(x + 24, cy + 21), (x + 29, cy + 42)], w=1.5, col=INK)
    ink(d, [(x - 14, cy - 23), (x - 11, cy - 32)], w=1.3, col=INK)
    ink(d, [(x + 14, cy - 23), (x + 11, cy - 32)], w=1.3, col=INK)
    x, cy = 430, 106
    ink(d, [(x - 23, cy - 28), (x + 23, cy - 28), (x + 15, cy + 19), (x - 15, cy + 19), (x - 23, cy - 28)], w=1.6, col=INK)
    ink(d, [(x - 22, cy - 24), (x + 22, cy - 24)], w=1.0, col=FADE)
    ink(d, [(x - 11, cy + 19), (x - 11, cy + 33), (x + 11, cy + 33), (x + 11, cy + 19)], w=1.4, col=INK)
    x, cy = 590, 106
    ink(d, [(x - 30, cy - 18), (x + 30, cy - 18), (x + 30, cy + 28), (x - 30, cy + 28), (x - 30, cy - 18)], w=1.6, col=INK)
    ink(d, [(x - 30, cy - 18), (x - 37, cy - 28), (x + 22, cy - 28), (x + 30, cy - 18)], w=1.3, col=FADE)
    ink(d, [(x - 10, cy - 16), (x - 10, cy + 26)], w=1.0, col=FADE)
    ink(d, [(x + 10, cy - 16), (x + 10, cy + 26)], w=1.0, col=FADE)
    for (use, names, xx) in cols:
        txt(d, xx, 196, use, 21, ZHE, True)
        txt(d, xx, 224, names, 12, FADE)
    ink(d, [(56, 258), (704, 258)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 306, '一器一用　用立而器別', 13, FADE)
    seal(d, 676, 294)

def sc_yue(d):
    """007 释乐：鼓以面数，管以孔数——数定则节生。"""
    import math
    def ell(cx, cy, r, n=48):
        return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    txt(d, 380, 34, '釋樂第七　鼓以面數　管以孔數', 14, FADE)
    for (x, ch, name) in [(150, '八', '雷鼓　八面'), (380, '六', '靈鼓　六面'), (610, '四', '路鼓　四面')]:
        ink(d, ell(x, 108, 38), w=1.7, col=INK)
        ink(d, ell(x, 108, 32), w=0.8, col=FADE)
        txt(d, x, 108, ch, 22, ZHE, True)
        txt(d, x, 166, name, 12, FADE)
    ink(d, [(56, 190), (704, 190)], w=1.0, col=(200, 188, 172))
    for (y, n, name) in [(214, 8, '篪　八孔'), (270, 7, '龠（笛）　七孔')]:
        ink(d, [(140, y), (400, y), (400, y + 18), (140, y + 18), (140, y)], w=1.5, col=INK)
        for k in range(n):
            dot(d, 146 + (388 - 146) * k / (n - 1), y + 9, 2.8, FADE)
        txt(d, 420, y + 14, name, 13, FADE, False, 'lm')
    txt(d, 380, 316, '數定則節生', 13, FADE)
    seal(d, 676, 296)

def sc_tian(d):
    """008 释天：周天之度——四方宿度合为一周。"""
    import math
    def ell(cx, cy, r, n=48):
        return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    txt(d, 380, 34, '釋天第八　周天之度', 14, FADE)
    ink(d, ell(380, 118, 42), w=1.7, col=INK)
    ink(d, ell(380, 118, 36), w=0.7, col=FADE)
    for (dx, dy, ch) in [(0, -52, '北'), (0, 60, '南'), (-56, -6, '西'), (56, -6, '東')]:
        txt(d, 380 + dx, 118 + dy, ch, 11, FADE)
    txt(d, 380, 118, '周天', 14, ZHE)
    ink(d, [(56, 196), (704, 196)], w=1.0, col=(200, 188, 172))
    segs = [('東七宿', '七十五', 70, 197), ('南七宿', '一百十二', 197, 387),
            ('西七宿', '八十', 387, 523), ('北七宿', '九十八', 523, 690)]
    for (nm, deg, x0, x1) in segs:
        ink(d, [(x0, 224), (x1, 224)], w=2.2, col=ZHE)
        ink(d, [(x0, 218), (x0, 232)], w=1.0, col=FADE)
        ink(d, [((x0 + x1) / 2, 219), ((x0 + x1) / 2, 235)], w=0.8, col=FADE)
        txt(d, (x0 + x1) / 2, 210, deg, 12, INK)
        txt(d, (x0 + x1) / 2, 254, nm, 12, FADE)
    txt(d, 380, 306, '凡三百六十五度四分度之一', 13, FADE)
    seal(d, 676, 288)

def sc_di(d):
    """009 释地：地之三层——田土在上，石次之，玉珠在下。"""
    txt(d, 380, 34, '釋地第九　地之所產　層各有別', 14, FADE)
    txt(d, 380, 118, '澤藪·陂塘·池也', 12, FADE)
    ink(d, [(84, 140), (676, 140)], w=2.0, col=INK)
    ink(d, [(84, 140), (84, 300)], w=1.2, col=FADE)
    for y in (190, 240, 300):
        ink(d, [(84, y), (676, y)], w=1.2, col=FADE)
    for y in (156, 172):
        ink(d, [(90, y), (670, y)], w=0.6, col=(206, 194, 178))
    import random
    random.seed(9)
    for k in range(30):
        x = 100 + k * 19
        ink(d, [(x, 232), (x + 10, 200)], w=0.8, col=(198, 186, 170))
    for xx in range(110, 660, 24):
        for yy in range(254, 296, 16):
            dot(d, xx + (8 if (yy // 16) % 2 else 0), yy, 2.0, (190, 168, 140))
    txt(d, 662, 166, '田土·耕墾', 12, INK, False, 'rm')
    txt(d, 662, 218, '石之次玉', 12, INK, False, 'rm')
    txt(d, 662, 272, '玉·珠', 12, INK, False, 'rm')
    txt(d, 380, 336, '地之所產　層各有別', 13, FADE)
    seal(d, 678, 316)

def sc_qiu(d):
    """010 释丘：丘之二义——土聚为丘，人聚于丘。"""
    import math
    def arc(cx, cy, rx, ry, n=40):
        return [(cx - rx + 2 * rx * k / n, cy - ry * math.sin(math.pi * k / n)) for k in range(n + 1)]
    txt(d, 380, 34, '釋丘第十　丘有二義：土聚·人聚', 14, FADE)
    ink(d, [(56, 230), (704, 230)], w=1.4, col=FADE)
    ink(d, arc(180, 230, 88, 68), w=1.9, col=INK)
    ink(d, [(180, 162), (180, 128)], w=1.7, col=INK)
    ink(d, [(180, 146), (162, 126)], w=1.2, col=INK)
    ink(d, [(180, 140), (200, 118)], w=1.2, col=INK)
    dot(d, 180, 124, 3.0, ZHE)
    txt(d, 180, 264, '丘上有木為柲', 12, FADE)
    txt(d, 380, 196, '聚', 28, ZHE, True)
    for (x, r) in [(466, 25), (552, 31), (638, 21)]:
        ink(d, arc(x, 230, r, r * 0.9, 30), w=1.6, col=INK)
        ink(d, [(x, 230 - r * 0.9), (x, 230 - r * 0.9 - 20)], w=1.2, col=FADE)
        ink(d, [(x - 9, 230 - r * 0.9 - 20), (x + 9, 230 - r * 0.9 - 20)], w=1.1, col=FADE)
    txt(d, 552, 264, '墳·壟·塚·墓', 12, FADE)
    txt(d, 380, 330, '土聚為丘　人聚於丘', 13, FADE)
    seal(d, 676, 312)

def sc_shan(d):
    """011 释山：五岳为镇——古称与今名并列。"""
    txt(d, 380, 34, '釋山第十一　五岳為鎮', 14, FADE)
    peaks = [('岱宗', '泰山', 106), ('天柱', '霍山', 226), ('岣嶁', '衡山', 346),
             ('常山', '恆山', 466), ('太華', '西岳', 586)]
    for (old, now, x) in peaks:
        ink(d, [(x - 46, 200), (x - 18, 156), (x, 118), (x + 16, 160), (x + 46, 200)], w=1.8, col=INK)
        ink(d, [(x - 28, 200), (x - 6, 168), (x + 12, 178), (x + 30, 200)], w=0.9, col=FADE)
        ink(d, [(x - 50, 200), (x + 50, 200)], w=1.1, col=FADE)
        txt(d, x, 226, old, 14, INK)
        txt(d, x, 248, now, 12, FADE)
    ink(d, [(56, 276), (704, 276)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 302, '凡天下名山五千二百七十', 12, FADE)
    txt(d, 380, 326, '出銅之山四百六十七　出鐵之山三千六百有九', 12, FADE)
    seal(d, 676, 336)

def sc_shui(d):
    """012 释水：昆仑四陬出水——四源归海。"""
    txt(d, 380, 34, '釋水第十二　四陬出水', 14, FADE)
    box(d, 300, 152, 460, 208, w=1.6, col=INK)
    txt(d, 380, 172, '崑崙虛', 16, INK)
    txt(d, 380, 194, '一山四源', 11, FADE)
    corners = [((300, 152), (250, 112), '洋水', '出其西北陬', 'l'),
               ((460, 152), (510, 112), '河水', '出其東北陬', 'r'),
               ((460, 208), (510, 252), '赤水', '出其東南陬', 'r'),
               ((300, 208), (250, 252), '弱水', '出其西南陬', 'l')]
    for (a, b, name, note, side) in corners:
        ink(d, [a, b], w=1.3, col=ZHE)
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / n, dy / n
        tip = (b[0], b[1])
        ink(d, [(b[0] - ux * 10 - uy * 4.5, b[1] - uy * 10 + ux * 4.5), tip], w=1.3, col=ZHE)
        ink(d, [(b[0] - ux * 10 + uy * 4.5, b[1] - uy * 10 - ux * 4.5), tip], w=1.3, col=ZHE)
        tx = b[0] + (-26 if side == 'l' else 26)
        txt(d, tx, b[1] - 12, name, 15, INK)
        txt(d, tx, b[1] + 12, note, 10, FADE)
    ink(d, [(56, 288), (704, 288)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 310, '河水入東海　餘三水入南海', 12, FADE)
    txt(d, 380, 332, '自渭出為澩　自汾出為派', 11, FADE)
    seal(d, 676, 300)

def leaf(d, x, y, ang, L, W=4.5, col=INK, w=1.2):
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    for sgn in (1, -1):
        pts = []
        for i in range(11):
            t = i / 10.0
            pts.append((x + dx * L * t + nx * W * math.sin(math.pi * t) ** 0.7 * sgn,
                        y + dy * L * t + ny * W * math.sin(math.pi * t) ** 0.7 * sgn))
        ink(d, pts, w=w, col=col)


def herb(d, x, by, h, angs, flower=False):
    ink(d, [(x, by), (x, by - h)], w=1.5, col=INK)
    for i, (ang, L, W) in enumerate(angs):
        leaf(d, x, by - h * (0.44 + i * 0.15), ang, L, W)
    if flower:
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.30
            dot(d, x + math.cos(a) * 9, by - h + math.sin(a) * 9, 2.2, ZHE)
        ink(d, [(x, by - h), (x, by - h - 6)], w=1.0, col=ZHE)


def sc_cao(d):
    """013 释草：一草数名——三株并立。"""
    txt(d, 380, 34, '釋草第十三　一草數名', 14, FADE)
    herbs = [(200, [(-0.42, 30, 5.2), (math.pi + 0.42, 28, 5.0), (-0.62, 24, 4.4), (math.pi + 0.62, 24, 4.2)], True),
             (380, [(-0.50, 34, 5.6), (math.pi + 0.50, 30, 5.2), (-0.70, 26, 4.6)], True),
             (560, [(-0.40, 28, 4.8), (math.pi + 0.40, 26, 4.6), (-0.58, 22, 4.2), (math.pi + 0.58, 22, 4.0)], False)]
    names = [(200, '女蘿', '松蘿'), (380, '地髓', '地黃'), (560, '美丹', '甘草')]
    for (x, angs, fl) in herbs:
        herb(d, x, 240, 108, angs, flower=fl)
    for (x, old, now) in names:
        txt(d, x, 262, old, 15, INK)
        txt(d, x, 286, now, 12, FADE)
    ink(d, [(56, 308), (704, 308)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 330, '虎蘭澤蘭也　薰草蕙草也　山蘄當歸也', 12, FADE)
    txt(d, 380, 352, '笁竹也，其表曰笢，其里曰本', 11, FADE)
    seal(d, 676, 116)

def sc_mu(d):
    """014 释木：一木之解剖——干、柯、梢、蘀。"""
    txt(d, 380, 34, '釋木第十四　一木之解剖', 14, FADE)
    # 干（带横纹）
    ink(d, [(402, 296), (398, 240), (394, 180), (396, 118)], w=5.0, col=INK)
    for y in (152, 176, 200, 226, 252):
        ink(d, [(388, y), (406, y - 4)], w=0.8, col=FADE)
    # 二枝
    ink(d, [(396, 186), (316, 148), (296, 140)], w=2.6, col=INK)
    ink(d, [(398, 216), (474, 182), (492, 176)], w=2.4, col=INK)
    # 枝端叶
    for (bx, by, ang) in [(292, 136, -1.05), (306, 132, -0.45), (496, 176, 0.20), (486, 166, -0.30), (394, 116, -1.45), (400, 118, -1.70)]:
        leaf(d, bx, by, ang, 24, 7.0, col=FADE, w=1.1)
    # 落蘀
    for (x, y, ang) in [(330, 320, -0.25), (368, 332, 0.2), (546, 314, -0.1)]:
        leaf(d, x, y, ang, 22, 6.0, col=ZHE, w=1.1)
    # 注：幹
    ink(d, [(386, 246), (300, 258)], w=0.8, col=FADE)
    txt(d, 262, 252, '幹', 17, INK)
    txt(d, 262, 274, '木本也', 10, FADE)
    # 注：柯
    ink(d, [(340, 162), (296, 196)], w=0.8, col=FADE)
    txt(d, 262, 208, '柯', 17, INK)
    txt(d, 262, 230, '枝也', 10, FADE)
    # 注：梢
    ink(d, [(462, 182), (516, 208)], w=0.8, col=FADE)
    txt(d, 548, 212, '梢', 17, INK)
    txt(d, 548, 234, '枝末也', 10, FADE)
    # 注：蘀
    ink(d, [(330, 300), (300, 330)], w=0.8, col=FADE)
    txt(d, 250, 322, '蘀', 17, ZHE)
    txt(d, 250, 344, '落也', 10, FADE)
    txt(d, 452, 342, '下支謂之㯅㯕', 11, FADE)
    ink(d, [(330, 304), (500, 304)], w=1.2, col=FADE)
    txt(d, 380, 374, '楚荊也　穀楮也　含桃櫻桃也　榝欓茱萸也', 12, FADE)
    seal(d, 676, 116)

def inchworm(d, x, y, w, h, col=INK):
    """尺蠖：拱形一体，头尾各一点。"""
    pts = []
    for i in range(21):
        t = i / 20.0
        pts.append((x + w * t, y - h * math.sin(math.pi * t) ** 0.8))
    ink(d, pts, w=2.2, col=col)
    for k in range(1, 9):
        t = k / 9.0
        px = x + w * t
        py = y - h * math.sin(math.pi * t) ** 0.8
        dy = -h * math.pi * math.cos(math.pi * t) * 0.8 * math.sin(math.pi * t) ** -0.2
        dx = w
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = -dy / n, dx / n
        ink(d, [(px - ux * 6, py - uy * 6), (px + ux * 6, py + uy * 6)], w=0.8, col=FADE)
    dot(d, x, y, 2.8, col)
    dot(d, x + w, y, 2.8, col)


def sc_chong(d):
    """015 释虫：尺蠖之屈伸——四态一进。"""
    txt(d, 380, 34, '釋蟲第十五　屈而後伸', 14, FADE)
    for (x, w, h) in [(96, 76, 6), (256, 76, 20), (416, 76, 28), (576, 76, 12)]:
        inchworm(d, x, 246, w, h)
    ink(d, [(90, 282), (664, 282)], w=1.2, col=ZHE)
    ink(d, [(654, 275), (664, 282)], w=1.2, col=ZHE)
    ink(d, [(654, 289), (664, 282)], w=1.2, col=ZHE)
    txt(d, 380, 302, '一屈一伸，而後有進', 12, FADE)
    ink(d, [(56, 318), (704, 318)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 340, '蟬／蜩／馬蜩／蚻／蟪蛄／蛁蟟——一物七名', 12, FADE)
    txt(d, 380, 362, '螽蝗蚯蚓，蜿蟺引无也', 11, FADE)
    seal(d, 676, 116)

def dragon(d, x, y, w, h, kind=''):
    body = []
    for i in range(25):
        t = i / 24.0
        body.append((x + w * t, y - h * math.sin(math.pi * 2 * t)))
    ink(d, body, w=2.4, col=INK)
    if kind == 'lin':
        for i in range(1, 24):
            t = i / 24.0
            px = x + w * t
            py = y - h * math.sin(math.pi * 2 * t)
            ink(d, [(px - 3.4, py - 2.6), (px, py - 5.0), (px + 3.4, py - 2.6)], w=0.7, col=FADE)
            ink(d, [(px - 3.4, py + 2.6), (px, py + 5.0), (px + 3.4, py + 2.6)], w=0.7, col=FADE)
    if kind == 'yi':
        px = x + w * 0.45
        py = y - h * math.sin(math.pi * 2 * 0.45)
        ink(d, [(px - 14, py - 2), (px + 2, py - 22), (px + 16, py - 2)], w=1.4, col=ZHE)
    if kind == 'jiao':
        px = x + w * 0.02
        py = y
        ink(d, [(px, py), (px - 6, py - 13)], w=1.4, col=INK)
        ink(d, [(px + 4, py - 2), (px + 1, py - 16)], w=1.4, col=INK)
    hx, hy = x + w, y
    ink(d, [(hx - 9, hy - 6), (hx + 9, hy), (hx - 9, hy + 6)], w=1.6, col=INK)
    dot(d, hx - 3, hy - 2, 1.5, INK)


def sc_yu(d):
    """016 释鱼：四龙之辨——鳞、翼、角、无角。"""
    txt(d, 380, 34, '釋魚第十六　四龍之辨', 14, FADE)
    specs = [(104, 'lin', '蛟龍', '有鱗'), (270, 'yi', '應龍', '有翼'),
             (436, 'jiao', '有角之龍', ''), (602, '', '無角之龍', '')]
    for (x, kind, name, note) in specs:
        dragon(d, x, 170, 132, 16, kind)
        txt(d, x + 66, 216, name, 14, INK)
        if note:
            txt(d, x + 66, 238, note, 10, FADE)
    ink(d, [(56, 272), (704, 272)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 296, '能高能下　能小能巨　能幽能明　能短能長', 12, FADE)
    txt(d, 380, 320, '淵深是藏　敷和其光', 11, FADE)
    txt(d, 380, 352, '鯸䱌河魠　鱺鰑鮦　鰱鱮　石首鯼　黑鯉謂之䱝', 11, FADE)
    seal(d, 676, 116)

def sc_niao(d):
    """017 释鸟：凤皇六形——一物六取。"""
    txt(d, 380, 34, '釋鳥第十七　鳳皇六形', 14, FADE)
    d.ellipse([(196 - 9) * SS, (114 - 8) * SS, (196 + 9) * SS, (114 + 8) * SS], outline=INK, width=int(1.4 * SS))
    ink(d, [(188, 112), (172, 120), (188, 122)], w=1.4, col=INK)
    dot(d, 200, 111, 1.6, INK)
    ink(d, [(202, 122), (216, 142), (234, 162), (262, 182)], w=2.2, col=INK)
    d.ellipse([(300 - 54) * SS, (204 - 26) * SS, (300 + 54) * SS, (204 + 26) * SS], outline=INK, width=int(1.6 * SS))
    # 翼：骨架＋三羽
    ink(d, [(300, 180), (352, 152), (386, 148)], w=1.6, col=INK)
    for (x0, y0, x1, y1) in [(316, 178, 350, 138), (330, 180, 366, 146), (344, 184, 378, 160)]:
        ink(d, [(x0, y0), (x1, y1)], w=1.1, col=FADE)
    ink(d, [(350, 138), (382, 140), (386, 148)], w=1.0, col=FADE)
    # 三尾
    ink(d, [(352, 198), (456, 156), (498, 148)], w=1.8, col=INK)
    ink(d, [(354, 206), (470, 202), (508, 204)], w=1.8, col=ZHE)
    ink(d, [(352, 214), (452, 236), (496, 240)], w=1.8, col=INK)
    # 腿
    ink(d, [(292, 230), (286, 268)], w=1.3, col=INK)
    ink(d, [(316, 230), (320, 268)], w=1.3, col=INK)
    notes = [(118, 100, '雞頭', 176, 110), (110, 136, '燕頷', 180, 124), (108, 178, '蛇頸', 222, 148),
             (300, 288, '鴻身', 300, 232), (428, 120, '駢翼', 372, 146), (548, 268, '魚尾', 500, 240)]
    for (tx, ty, lab, lx, ly) in notes:
        ink(d, [(tx + (20 if tx < 300 else -6), ty), (lx, ly)], w=0.8, col=FADE)
        txt(d, tx, ty - 2, lab, 13, INK)
    ink(d, [(56, 296), (704, 296)], w=1.0, col=(200, 188, 172))
    txt(d, 380, 318, '首德　翼順　背義　腹信　膺仁', 12, FADE)
    txt(d, 380, 340, '昬固常　晨發明　晝保長　舉上翔　集歸昌', 12, FADE)
    txt(d, 380, 362, '雄鳴即即　雌鳴足足', 11, FADE)
    seal(d, 676, 96)

def sc_shou(d):
    """018 释兽：麒麟之性——一角而十二不。"""
    txt(d, 380, 34, '釋獸第十八　麒麟之性', 14, FADE)
    # 身
    d.ellipse([(330 - 78) * SS, (200 - 40) * SS, (330 + 78) * SS, (200 + 40) * SS], outline=INK, width=int(1.7 * SS))
    # 四腿
    for x0 in (276, 306, 356, 384):
        ink(d, [(x0, 236), (x0 - 3, 262), (x0 - 1, 286)], w=2.2, col=INK)
        ink(d, [(x0 - 7, 286), (x0 + 5, 286)], w=1.4, col=INK)
    # 颈与头
    ink(d, [(392, 176), (424, 148), (452, 130)], w=3.0, col=INK)
    d.ellipse([(452 - 20) * SS, (122 - 14) * SS, (452 + 20) * SS, (122 + 14) * SS], outline=INK, width=int(1.4 * SS))
    ink(d, [(470, 116), (484, 108), (472, 104)], w=1.3, col=INK)
    dot(d, 458, 116, 1.8, INK)
    # 肉角
    ink(d, [(456, 108), (460, 84)], w=2.0, col=ZHE)
    dot(d, 460, 82, 2.4, ZHE)
    # 尾（弯）
    tp = []
    for i in range(13):
        t = i / 12.0
        tp.append((254 - 46 * t, 186 + 46 * math.sin(math.pi * t * 0.9)))
    ink(d, tp, w=2.0, col=INK)
    # 毛纹
    for i in range(14):
        t = i / 14.0
        a = math.pi * 2 * t
        px = 330 + 66 * math.cos(a)
        py = 200 + 32 * math.sin(a)
        ink(d, [(px, py), (px + 3.4 * math.cos(a), py + 3.4 * math.sin(a))], w=0.9, col=FADE)
    # 六行性
    for k, line in enumerate(['含仁懷義', '音中鐘呂', '步中規　折中榘', '不履生蟲　不折生草',
                              '不羣居　不旅行', '不入穽陷　不羅罘']):
        txt(d, 556, 96 + k * 24, line, 10, INK if k < 2 else FADE)

    txt(d, 380, 316, '狼題肉角　一角而戴肉', 12, FADE)
    txt(d, 380, 340, '於□李耳，虎也　貔貍，貓也　猱狙，獼猴也', 11, FADE)
    txt(d, 380, 362, '豨豠豭彘，豕也　䮪犗羯豶，去勢也', 11, FADE)
    seal(d, 676, 262)

def _body(d, cx, cy, rx, ry):
    d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], outline=INK, width=int(1.5 * SS))


def _legs(d, cx, cy, ry, rx):
    for x0 in (cx - rx * 0.62, cx - rx * 0.18, cx + rx * 0.2, cx + rx * 0.62):
        ink(d, [(x0, cy + ry - 2), (x0, cy + ry + 22)], w=1.5, col=INK)


def _head(d, cx, cy, rx, ry, w=20, h=16):
    hx, hy = cx - rx - 4, cy - ry + 4
    ink(d, [(cx - rx + 4, cy - ry + 8), (hx - 2, hy + 2)], w=1.8, col=INK)
    d.ellipse([(hx - w) * SS, (hy - h) * SS, (hx + 4) * SS, (hy + h) * SS], outline=INK, width=int(1.1 * SS))
    dot(d, hx - 3, hy - 3, 1.4, INK)
    return hx, hy


def _horse(d, cx, cy):
    _body(d, cx, cy, 46, 15)
    hx, hy = _head(d, cx, cy, 46, 15, 22, 10)
    for k in range(4):
        t = 0.15 + k * 0.22
        px = (hx + 6) + (cx - 42 - hx - 6) * t
        py = (hy + 8) + (cy - 8 - hy - 8) * t
        ink(d, [(px, py), (px - 4, py - 7)], w=0.9, col=FADE)
    tp = []
    for i in range(7):
        t = i / 6.0
        tp.append((cx + 44 + 16 * t, cy - 8 + 22 * t * t))
    ink(d, tp, w=1.5, col=INK)
    _legs(d, cx, cy, 15, 46)


def _ox(d, cx, cy):
    _body(d, cx, cy, 46, 17)
    hx, hy = _head(d, cx, cy, 46, 17, 19, 15)
    ink(d, [(hx - 12, hy - 10), (hx - 20, hy - 22), (hx - 10, hy - 18)], w=1.4, col=INK)
    ink(d, [(hx - 4, hy - 16), (hx - 4, hy - 26), (hx + 6, hy - 18)], w=1.4, col=INK)
    ink(d, [(cx + 44, cy - 4), (cx + 56, cy + 10)], w=1.2, col=FADE)
    _legs(d, cx, cy, 17, 46)


def _sheep(d, cx, cy):
    d.ellipse([(cx - 30) * SS, (cy - 20) * SS, (cx + 30) * SS, (cy + 18) * SS], outline=INK, width=int(1.5 * SS))
    for k in range(6):
        ink(d, [(cx - 22 + k * 9, cy - 18), (cx - 17 + k * 9, cy - 26), (cx - 11 + k * 9, cy - 18)], w=0.9, col=FADE)
    hx, hy = _head(d, cx, cy, 30, 18, 14, 12)
    pts = []
    for n in range(13):
        a = n / 12.0 * 2.4 * math.pi
        r = 9 * (1 - n / 18.0)
        pts.append((hx - 6 + r * math.cos(a), hy - 12 + r * math.sin(a) * 0.8))
    ink(d, pts, w=1.2, col=ZHE)
    for x0 in (cx - 22, cx - 6, cx + 8, cx + 22):
        ink(d, [(x0, cy + 16), (x0, cy + 38)], w=1.5, col=INK)


def _pig(d, cx, cy):
    _body(d, cx, cy, 42, 21)
    hx, hy = _head(d, cx, cy, 42, 21, 15, 14)
    dot(d, hx - 10, hy - 3, 1.3, INK)
    dot(d, hx - 10, hy + 4, 1.3, INK)
    ink(d, [(cx + 40, cy - 10), (cx + 52, cy - 16), (cx + 50, cy - 4)], w=1.2, col=FADE)
    for x0 in (cx - 30, cx - 10, cx + 10, cx + 26):
        ink(d, [(x0, cy + 18), (x0, cy + 34)], w=1.6, col=INK)


def _dog(d, cx, cy):
    _body(d, cx, cy, 38, 15)
    hx, hy = _head(d, cx, cy, 38, 15, 15, 13)
    ink(d, [(hx - 8, hy - 12), (hx - 14, hy - 24), (hx - 2, hy - 14)], w=1.3, col=INK)
    ink(d, [(cx + 36, cy - 8), (cx + 50, cy - 22), (cx + 44, cy - 30)], w=1.5, col=ZHE)
    _legs(d, cx, cy, 15, 38)


def _cock(d, cx, cy):
    d.ellipse([(cx - 24) * SS, (cy - 14) * SS, (cx + 20) * SS, (cy + 20) * SS], outline=INK, width=int(1.5 * SS))
    hx, hy = cx - 34, cy - 18
    ink(d, [(cx - 16, cy - 12), (hx + 8, hy + 6)], w=1.8, col=INK)
    d.ellipse([(hx - 9) * SS, (hy - 8) * SS, (hx + 9) * SS, (hy + 8) * SS], outline=INK, width=int(1.1 * SS))
    dot(d, hx - 3, hy - 2, 1.3, INK)
    for k in range(3):
        ink(d, [(hx - 7 + k * 5, hy - 8), (hx - 5 + k * 5, hy - 18), (hx - 1 + k * 5, hy - 8)], w=1.2, col=ZHE)
    ink(d, [(hx - 8, hy + 2), (hx - 15, hy + 4)], w=1.0, col=INK)
    for k in range(3):
        pts = []
        for i in range(7):
            t = i / 6.0
            pts.append((cx + 16 + 26 * t, cy - 4 - k * 6 - 16 * t * t))
        ink(d, pts, w=1.3, col=INK)
    for x0 in (cx - 6, cx + 10):
        ink(d, [(x0, cy + 18), (x0, cy + 38)], w=1.4, col=INK)


def sc_chu(d):
    """019 释畜：六畜之役。"""
    txt(d, 380, 34, '釋畜第十九　六畜之役', 14, FADE)
    txt(d, 380, 60, '獸一嵗為豵　二嵗為豝　三嵗為肩　四嵗為特', 11, FADE)
    grid = [(60, 86, _horse, '馬屬', '飛黄·騕䮍·汗血'), (300, 86, _ox, '牛屬', '㸯·犖'),
            (540, 86, _sheep, '羊屬', '牡翔·牂·羖'), (60, 216, _pig, '豕屬', '豲·重顱'),
            (300, 216, _dog, '犬屬', '晉獒·楚黄·宋㱱'), (540, 216, _cock, '鷄屬', '杜艾·季蜀')]
    for (gx, gy, fn, name, note) in grid:
        ink(d, [(gx, gy), (gx + 190, gy), (gx + 190, gy + 118), (gx, gy + 118), (gx, gy)], w=0.9, col=(206, 194, 178))
        fn(d, gx + 86, gy + 50)
        txt(d, gx + 95, gy + 92, name, 11, INK)
        txt(d, gx + 95, gy + 108, note, 9, FADE)
    seal(d, 660, 352)

SCENES = {1: sc_gui, 2: sc_yan, 3: sc_xun, 4: sc_qin, 5: sc_gong,
          6: sc_qi, 7: sc_yue, 8: sc_tian, 9: sc_di, 10: sc_qiu,
          11: sc_shan, 12: sc_shui, 13: sc_cao, 14: sc_mu, 15: sc_chong,
          16: sc_yu, 17: sc_niao, 18: sc_shou, 19: sc_chu}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig1')
    os.makedirs(out, exist_ok=True)
    img, d = canvas()
    SCENES[n](d)
    img = img.resize((1328, 699), Image.LANCZOS)
    p = os.path.join(out, '%03da-tu1.jpg' % n)
    img.save(p, quality=92)
    print('fig1', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(SCENES)
    for n in ns:
        if n in SCENES:
            build(n)
