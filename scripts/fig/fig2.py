# -*- coding: utf-8 -*-
"""图二：义理 SVG，viewBox 760×400，纸墨五色，一图一断语。
用法：python3 scripts/fig/fig2.py [n...]
"""
import os, sys

PAPER = '#F5EEDE'
INK = '#34302C'
FADE = '#766C62'
ZHE = '#A45C30'

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')

def T(x, y, s, size=18, col=INK, anchor='start', bold=False, weight=None):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, size, col, anchor, w, esc(s)))

def R(x, y, w, h, sw=1.4, col=INK):
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, col, sw)

def L(x1, y1, x2, y2, sw=1.2, col=FADE, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, sw, d)

def DOT(x, y, r=3, col=ZHE):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col)

def arrow(x1, y1, x2, y2, col=FADE, sw=1.2):
    return L(x1, y1, x2, y2, sw, col) + '<path d="M%d,%d l-7,-3 l0,6 z" fill="%s"/>' % (x2, y2, col)

def frame():
    out = ['<rect x="0" y="0" width="760" height="400" fill="%s"/>' % PAPER]
    out.append(R(30, 20, 700, 360, 1.2, ZHE))
    out.append(R(38, 28, 684, 344, 0.6, ZHE))
    return out

def title_block(t):
    y = 62
    parts = []
    for ch in t:
        parts.append(T(700, y, ch, 17, FADE, 'middle'))
        y += 21
    return [''.join(parts)], y

def concl(y, s):
    return [L(120, y - 8, 640, y - 8, 0.6, ZHE), T(380, y + 22, s, 19, ZHE, 'middle', True)]

def seal():
    return ('<rect x="672" y="322" width="26" height="26" fill="%s"/>'
            '<text x="685" y="336" font-size="11" fill="%s" text-anchor="middle">潤</text>'
            '<text x="685" y="347" font-size="11" fill="%s" text-anchor="middle">澤</text>' % (ZHE, PAPER, PAPER))

# ---------- 五帧 ----------

def f1():
    s, _ = title_block('釋詁第一　三級接法')
    # 三级台阶：词→义→语，级级向右加宽
    steps = [('語', 176, 156, 344, 34, '漢魏新語・方俗之名'),
             ('義', 140, 212, 300, 34, '舊字別義・爾雅未立'),
             ('詞', 104, 268, 256, 34, '爾雅未收・箋注所出')]
    for (lab, x, y, w, h, note) in steps:
        s += [R(x, y, w, h, 1.6), T(x + 26, y + 24, lab, 22, INK, 'middle', True),
              T(x + w + 14, y + 24, note, 11, FADE, 'start')]
    s += [L(120, 302, 120, 320), L(120, 320, 560, 320)]
    s += [T(120, 342, '底：爾雅立例（八）', 11, FADE, 'start'),
          T(560, 342, '廣雅接例（十七）', 11, FADE, 'end')]
    s += concl(122, '詁者，非古之謂，乃廣之謂')
    s += [seal()]
    return s

def f2():
    s, _ = title_block('釋言第二　一口二寫')
    s += [R(300, 182, 160, 52, 2.0), T(380, 216, '言', 26, INK, 'middle', True)]
    up = [('正體', 210, '—'), ('俗體', 550, '—')]
    for (lab, x, _d) in up:
        s += [R(x - 56, 88, 112, 44, 1.3, FADE), T(x, 116, lab, 15, INK, 'middle')]
        s += [L(x, 132, 380, 182, 1.1)]
    s += [R(340, 288, 80, 40, 1.4, ZHE), T(380, 315, '訓', 20, ZHE, 'middle', True)]
    s += [L(380, 234, 380, 288, 1.3, ZHE)]
    s += [T(150, 300, '同語', 13, FADE, 'middle'), T(610, 300, '異寫', 13, FADE, 'middle')]
    s += concl(330, '言者，非字之謂，乃語之謂')
    s += [seal()]
    return s

def f3():
    s, _ = title_block('釋訓第三　聲成而貌見')
    s += [R(300, 178, 160, 52, 2.0), T(380, 212, '聲', 26, INK, 'middle', True)]
    for (x, lab, sub) in [(200, '疊', '同字重出'), (560, '聯', '異字相連')]:
        s += [R(x - 58, 84, 116, 46, 1.3, FADE), T(x, 104, lab, 19, INK, 'middle', True), T(x, 121, sub, 11, FADE, 'middle')]
        s += [L(x, 132, 380, 178, 1.1)]
    s += [R(344, 280, 72, 36, 1.1, FADE), T(380, 305, '貌', 17, FADE, 'middle'), L(380, 230, 380, 280, 1.1, FADE)]
    s += concl(332, '訓者，非貌之謂，乃聲之謂')
    s += [seal()]
    return s

def f4():
    s, _ = title_block('釋親第四　名與質皆親')
    s += [R(300, 178, 160, 52, 2.0), T(380, 212, '親', 26, INK, 'middle', True)]
    for (x, lab, sub) in [(200, '稱', '翁·爸·爹'), (560, '身', '十月而生')]:
        s += [R(x - 58, 84, 116, 46, 1.3, FADE), T(x, 104, lab, 19, INK, 'middle', True), T(x, 121, sub, 11, FADE, 'middle')]
        s += [L(x, 132, 380, 178, 1.1)]
    s += [R(344, 282, 72, 38, 1.5, ZHE), T(380, 309, '族', 17, ZHE, 'middle', True), L(380, 230, 380, 282, 1.2, ZHE)]
    s += concl(332, '親者，非血脈之謂，乃族之謂')
    s += [seal()]
    return s

def f5():
    s, _ = title_block('釋室第五　由屋而居')
    s += [R(46, 96, 112, 84, 1.3, FADE), T(102, 122, '外', 20, INK, 'middle', True), T(102, 150, '門·牆·街', 11, FADE, 'middle')]
    s += [R(566, 96, 112, 84, 1.3, FADE), T(622, 122, '內', 20, INK, 'middle', True), T(622, 150, '堂·室·竈', 11, FADE, 'middle')]
    s += [R(300, 96, 160, 84, 2.0), T(380, 144, '宅', 27, INK, 'middle', True)]
    for (x1, x2) in [(160, 298), (564, 462)]:
        s += [L(x1, 138, x2, 138, 1.2)]
        s += [L(x2, 138, x2 - (8 if x1 < x2 else -8), 132, 1.0), L(x2, 138, x2 - (8 if x1 < x2 else -8), 144, 1.0)]
    s += [T(380, 250, '自外而內　一宅有序', 12, FADE, 'middle')]
    s += concl(322, '室者，非屋之謂，乃居之謂')
    s += [seal()]
    return s

def f6():
    s, _ = title_block('釋器第六　物與用')
    s += [R(300, 100, 160, 80, 2.0), T(380, 148, '器', 27, INK, 'middle', True)]
    s += [R(56, 100, 130, 80, 1.2, FADE), T(121, 132, '物', 21, FADE, 'middle', True), T(121, 160, '形·質', 11, FADE, 'middle')]
    s += [R(554, 100, 130, 80, 1.3, ZHE), T(619, 132, '用', 21, ZHE, 'middle', True), T(619, 160, '盛·炊·飲', 11, ZHE, 'middle')]
    for (x1, x2) in [(188, 298), (552, 462)]:
        s += [L(x1, 140, x2, 140, 1.1)]
        st = 1 if x1 < x2 else -1
        s += [L(x2, 140, x2 - 8 * st, 134, 1.0), L(x2, 140, x2 - 8 * st, 146, 1.0)]
    s += [T(380, 232, '去物則名虛　廢用則器死', 12, FADE, 'middle')]
    s += concl(310, '器者，非物之謂，乃用之謂')
    s += [seal()]
    return s

def f7():
    s, _ = title_block('釋樂第七　數定則節生')
    for (x, lab, sub) in [(150, '八佾', '天子'), (380, '六佾', '諸公'), (610, '四佾', '諸矦')]:
        s += [R(x - 52, 90, 104, 66, 1.4, ZHE), T(x, 116, lab, 19, INK, 'middle', True), T(x, 142, sub, 11, ZHE, 'middle')]
    s += [L(380, 156, 380, 208, 1.0, FADE)]
    for x in (150, 610):
        s += [L(x, 156, x, 176, 0.8, FADE), L(x, 176, 380, 208, 0.8, FADE)]
    s += [R(300, 208, 160, 54, 2.0), T(380, 248, '節', 26, INK, 'middle', True)]
    s += [T(380, 288, '鼓以面　管以孔　舞以列', 12, FADE, 'middle')]
    s += concl(330, '樂者，非器之謂，乃節之謂')
    s += [seal()]
    return s

def f8():
    s, _ = title_block('釋天第八　象與時')
    s += [R(76, 84, 122, 72, 1.2, FADE), T(137, 112, '象', 20, FADE, 'middle', True), T(137, 140, '日月·宿度', 11, FADE, 'middle')]
    s += [R(562, 84, 112, 72, 1.4, ZHE), T(618, 112, '數', 20, ZHE, 'middle', True), T(618, 140, '紀年·度數', 11, ZHE, 'middle')]
    s += [R(300, 190, 160, 56, 2.0), T(380, 228, '時', 26, INK, 'middle', True)]
    s += [L(137, 156, 137, 176, 0.8, FADE), L(137, 176, 380, 190, 0.8, FADE)]
    s += [L(618, 156, 618, 176, 0.8, FADE), L(618, 176, 380, 190, 0.8, FADE)]
    s += [T(380, 272, '象無時則不成　時無象則不驗', 12, FADE, 'middle')]
    s += concl(322, '天者，非象之謂，乃時之謂')
    s += [seal()]
    return s

def f9():
    s, _ = title_block('釋地第九　土與產')
    s += [R(320, 76, 120, 46, 1.2, FADE), T(380, 104, '土', 20, FADE, 'middle', True)]
    s += [R(300, 148, 160, 56, 2.0), T(380, 186, '地', 26, INK, 'middle', True)]
    s += [R(320, 224, 120, 46, 1.4, ZHE), T(380, 252, '產', 20, ZHE, 'middle', True)]
    s += [L(380, 122, 380, 148, 1.0, FADE), L(380, 204, 380, 224, 1.0, ZHE)]
    s += [T(470, 104, '形·質', 11, FADE, 'middle'), T(470, 252, '玉·珠·澤·田', 11, ZHE, 'middle')]
    s += concl(320, '地者，非土之謂，乃產之謂')
    s += [seal()]
    return s

def f10():
    s, _ = title_block('釋丘第十　二聚為一')
    s += [R(96, 84, 144, 62, 1.2, FADE), T(168, 112, '土聚', 19, FADE, 'middle', True), T(168, 136, '陵·京·阿', 11, FADE, 'middle')]
    s += [R(520, 84, 144, 62, 1.4, ZHE), T(592, 112, '人聚', 19, ZHE, 'middle', True), T(592, 136, '墳·壟·葬地', 11, ZHE, 'middle')]
    s += [R(300, 186, 160, 58, 2.0), T(380, 224, '丘', 26, INK, 'middle', True)]
    s += [L(168, 146, 168, 168, 0.8, FADE), L(168, 168, 300, 186, 0.8, FADE)]
    s += [L(592, 146, 592, 168, 0.8, FADE), L(592, 168, 460, 186, 0.8, FADE)]
    s += concl(316, '丘者，非高之謂，乃聚之謂')
    s += [seal()]
    return s

def f11():
    s, _ = title_block('釋山第十一　形與鎮')
    s += [R(320, 76, 120, 46, 1.2, FADE), T(380, 104, '形', 20, FADE, 'middle', True), T(470, 104, '高·石', 11, FADE, 'middle')]
    s += [R(300, 146, 160, 56, 2.0), T(380, 184, '山', 26, INK, 'middle', True)]
    s += [R(320, 226, 120, 46, 1.4, ZHE), T(380, 254, '鎮', 20, ZHE, 'middle', True), T(470, 254, '五岳·崑崙', 11, ZHE, 'middle')]
    s += [L(380, 122, 380, 146, 0.9, FADE), L(380, 202, 380, 226, 0.9, ZHE)]
    s += [T(380, 302, '高者其形　鎮者其位', 12, FADE, 'middle')]
    s += concl(326, '山者，非形之謂，乃鎮之謂')
    s += [seal()]
    return s

def f12():
    s, _ = title_block('釋水第十二　名·水·源')
    s += [T(380, 96, '海，晦也　江，貢也　河，何也　淮，均也', 11, FADE, 'middle'),
          T(380, 116, '洛，驛也　瀍，理也　澗，間也　涇，徑也', 11, FADE, 'middle')]
    s += [R(86, 152, 130, 58, 1.4), T(151, 174, '名', 20, INK, 'middle', True), T(151, 196, '聲即其義', 9, FADE, 'middle')]
    s += [R(300, 142, 160, 68, 2.0), T(380, 172, '水', 26, INK, 'middle', True), T(380, 196, '流者其迹', 9, FADE, 'middle')]
    s += [R(534, 152, 130, 58, 1.5, ZHE), T(599, 174, '源', 20, ZHE, 'middle', True), T(599, 196, '崑崙四陬', 9, ZHE, 'middle')]
    s += [L(216, 181, 300, 176, 1.0, INK), L(460, 176, 534, 181, 1.0, ZHE)]
    s += [T(380, 258, '一山出四水　四水入二海', 12, FADE, 'middle')]
    s += concl(300, '水者，非流之謂，乃源之謂')
    s += [seal()]
    return s

def f13():
    s, _ = title_block('釋草第十三　名·類·用·細')
    s += [L(380, 84, 380, 248, 0.9, FADE), L(90, 166, 670, 166, 0.9, FADE)]
    cells = [(104, 90, '名', '女蘿即松蘿　地髓即地黃', INK),
             (392, 90, '類', '草蒿即青蒿　游冬即苦菜', INK),
             (104, 174, '用', '美丹即甘草　山蘄即當歸', ZHE),
             (392, 174, '細', '笁竹：表曰笢，裏曰本', ZHE)]
    for (x, y, big, sub, col) in cells:
        s += [R(x, y, 268, 68, 1.2, ZHE if col == ZHE else INK)]
        s += [T(x + 136, y + 24, big, 20, col, 'middle', True), T(x + 136, y + 48, sub, 10, FADE, 'middle')]
    s += concl(304, '草者，非卉之謂，乃藥之謂')
    s += [seal()]
    return s

def f14():
    s, _ = title_block('釋木第十四　木與器')
    s += [T(380, 92, '楚荊　穀楮　含桃櫻桃　榝欓茱萸', 11, FADE, 'middle'),
          T(380, 112, '株　支　條　梢　校　柴　薪　柯　莖　幹　枿　蘀', 10, FADE, 'middle')]
    s += [R(110, 146, 150, 62, 1.2), T(185, 170, '木', 22, INK, 'middle', True), T(185, 194, '其名與其構', 9, FADE, 'middle')]
    s += [R(300, 140, 160, 74, 2.0), T(380, 168, '器', 26, INK, 'middle', True), T(380, 194, '析而後成', 9, FADE, 'middle')]
    s += [R(500, 146, 150, 62, 1.4, ZHE), T(575, 170, '用', 22, ZHE, 'middle', True), T(575, 194, '材之所歸', 9, ZHE, 'middle')]
    s += [L(260, 177, 300, 176, 1.0, INK), L(460, 176, 500, 177, 1.0, ZHE)]
    s += [T(380, 250, '不能析，則木只是木', 12, FADE, 'middle')]
    s += concl(292, '木者，非材之謂，乃器之謂')
    s += [seal()]
    return s

def f15():
    s, _ = title_block('釋蟲第十五　名·蟲·動')
    s += [T(380, 94, '蟬／蜩／馬蜩／蚻／蟪蛄／蛁蟟', 11, FADE, 'middle')]
    s += [R(86, 150, 140, 58, 1.2), T(156, 172, '名', 20, INK, 'middle', True), T(156, 194, '一物七名', 9, FADE, 'middle')]
    s += [R(300, 140, 160, 78, 2.0), T(380, 166, '虫', 30, INK, 'middle', True), T(380, 198, '小動物之總', 9, FADE, 'middle')]
    s += [R(534, 150, 140, 58, 1.4, ZHE), T(604, 172, '動', 20, ZHE, 'middle', True), T(604, 194, '屈伸·蜿蟺', 9, ZHE, 'middle')]
    s += [L(226, 179, 300, 179, 1.0, INK), L(460, 179, 534, 179, 1.0, ZHE)]
    s += [T(380, 250, '眼見其名　身見其動', 12, FADE, 'middle')]
    s += concl(292, '蟲者，非族之謂，乃動之謂')
    s += [seal()]
    return s

def f16():
    s, _ = title_block('釋魚第十六　魚與鱗')
    s += [T(380, 64, '有鱗曰蛟　有翼曰應　有角曰□　無角曰□', 10, FADE, 'middle')]
    for k, (x, t) in enumerate([(74, '蛟'), (194, '應'), (314, '角'), (434, '無角')]):
        s += [R(x, 82, 104, 42, 1.0, FADE), T(x + 52, 108, t, 16, FADE, 'middle', True)]
    s += [R(300, 152, 160, 74, 2.0), T(380, 180, '魚', 28, INK, 'middle', True), T(380, 208, '水族之總', 9, FADE, 'middle')]
    s += [R(318, 252, 124, 44, 1.6, ZHE), T(380, 280, '鱗', 20, ZHE, 'middle', True)]
    s += [L(380, 124, 380, 152, 0.9, FADE), L(380, 226, 380, 252, 0.9, ZHE)]
    s += [T(452, 274, '龍亦魚屬　以鱗得名', 11, FADE)]
    s += concl(330, '魚者，非水之謂，乃鱗之謂')
    s += [seal()]
    return s

def f17():
    s, _ = title_block('釋鳥第十七　鳴以應時')
    times = [('昬', '固常'), ('晨', '發明'), ('晝', '保長'), ('舉', '上翔'), ('集', '歸昌')]
    for k, (t, note) in enumerate(times):
        x = 74 + k * 120
        s += [R(x, 84, 100, 56, 1.0, FADE), T(x + 50, 104, t, 16, FADE, 'middle', True), T(x + 50, 126, note, 9, FADE, 'middle')]
    s += [R(300, 164, 160, 66, 2.0), T(380, 190, '鳥', 28, INK, 'middle', True), T(380, 214, '鳴者其候', 9, FADE, 'middle')]
    s += [R(322, 248, 116, 42, 1.6, ZHE), T(380, 274, '候', 20, ZHE, 'middle', True)]
    s += [L(380, 140, 380, 164, 0.9, FADE), L(380, 230, 380, 248, 0.9, ZHE)]
    s += [T(96, 262, '五時五鳴', 11, FADE)]
    s += [T(96, 282, '鳴不違時', 11, FADE)]
    s += concl(326, '鳥者，非羽之謂，乃候之謂')
    s += [seal()]
    return s

def f18():
    s, _ = title_block('釋獸第十八　形與性')
    s += [R(238, 78, 284, 54, 1.2, FADE), T(380, 100, '形', 18, FADE, 'middle', True), T(380, 120, '狼題·肉角·蹄爪', 9, FADE, 'middle')]
    s += [R(240, 146, 280, 66, 2.0), T(380, 172, '獸', 28, INK, 'middle', True), T(380, 198, '四足而毛之總', 9, FADE, 'middle')]
    s += [R(238, 226, 284, 54, 1.6, ZHE), T(380, 248, '性', 18, ZHE, 'middle', True), T(380, 268, '含仁懷義·十二不', 9, ZHE, 'middle')]
    s += [L(380, 132, 380, 146, 0.9, FADE), L(380, 212, 380, 226, 0.9, ZHE)]
    s += [T(80, 172, '虎：於□李耳', 10, FADE), T(80, 192, '貓：貔貍', 10, FADE),
          T(80, 212, '豕：豨豠豭彘', 10, FADE), T(548, 172, '麋：麋麞', 10, FADE),
          T(548, 192, '兔：娩□', 10, FADE), T(548, 212, '去勢：䮪犗羯', 10, FADE)]
    s += concl(304, '獸者，非形之謂，乃性之謂')
    s += [seal()]
    return s

def f19():
    s, _ = title_block('釋畜第十九　名從人來')
    s += [R(96, 96, 200, 56, 1.4, FADE), T(196, 118, '野　為獸', 13, INK, 'middle'), T(196, 140, '四足而毛', 9, FADE, 'middle')]
    s += [T(316, 128, '→', 14, ZHE, 'middle')]
    s += [R(360, 96, 200, 56, 1.4, ZHE), T(460, 118, '家　為畜', 13, INK, 'middle', True), T(460, 140, '人所畜', 9, FADE, 'middle')]
    s += [T(96, 186, '以數名', 12, ZHE)]
    for i, (nm, n) in enumerate([('豵', '三'), ('師', '二'), ('特', '一')]):
        x = 96 + i * 120
        s += [R(x, 200, 96, 44, 1.2, FADE), T(x + 48, 222, nm, 14, INK, 'middle', True),
              T(x + 48, 238, '生' + n, 9, FADE, 'middle')]
    s += [T(476, 186, '以色以角名', 12, ZHE)]
    s += [T(476, 214, '黑唇　犉', 11, INK), T(476, 238, '黑喙　驪', 11, INK), T(476, 262, '角一俯一仰　觭', 11, INK)]
    s += concl(316, '畜者，非獸之謂，乃人之謂')
    s += [seal()]
    return s

FIGS = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5,
        6: f6, 7: f7, 8: f8, 9: f9, 10: f10,
        11: f11, 12: f12, 13: f13, 14: f14, 15: f15,
        16: f16, 17: f17, 18: f18, 19: f19}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig2')
    os.makedirs(out, exist_ok=True)
    body = frame() + FIGS[n]()
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400">'
           + ''.join(body) + '</svg>')
    p = os.path.join(out, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(svg)
    print('fig2', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(FIGS)
    for n in ns:
        build(n)
