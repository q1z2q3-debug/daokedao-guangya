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
    s, _ = title_block('釋樂第七　一音兩號')
    names = [('宮', '重'), ('商', '敏'), ('角', '經'), ('徵', '迭'), ('羽', '柳')]
    for i, (a, b) in enumerate(names):
        x = 92 + i * 96
        s += [R(x, 96, 70, 50, 1.4), T(x + 35, 130, a, 20, INK, 'middle', True),
              T(x + 35, 172, b, 15, FADE, 'middle')]
    s += [L(92, 196, 640, 196, 0.8, ZHE)]
    s += [T(96, 224, '大者小者各名　眾者寡者各名　徒作亦各名', 14, INK),
          T(96, 252, '瑟洒琴離　鼓鼖應　鐘鏞　笙巢和　簫言筊', 13, FADE),
          T(96, 278, '鼓瑟曰步　吹曰和　歌曰謠　擊鼓曰咢', 13, FADE)]
    s += [R(496, 222, 202, 62, 1.6, ZHE), T(597, 252, '和樂謂之節', 12, ZHE, 'middle', True)]
    s += [arrow(660, 214, 640, 224)]
    s += concl(316, '樂者，非器之謂，乃和之謂')
    s += [seal()]
    return s

def f8():
    s, _ = title_block('釋天第八　名由象立')
    s += [R(310, 140, 140, 54, 2.0), T(380, 174, '穹蒼', 22, INK, 'middle', True)]
    cells = [('青陽', '春', 96, 82), ('朱明', '夏', 524, 82),
             ('白藏', '秋', 96, 214), ('玄英', '冬', 524, 214)]
    for (nm, ss, x, y) in cells:
        s += [R(x, y, 142, 56, 1.3, FADE), T(x + 71, y + 24, nm, 17, INK, 'middle', True),
              T(x + 71, y + 46, ss, 12, FADE, 'middle')]
    s += [DOT(380, 236, 3), T(380, 262, '玉燭', 15, ZHE, 'middle', True)]
    s += [T(96, 296, '四氣和　玉燭　　四時和　通正・景風　　月陽十月干　月名十二月', 12, FADE)]
    s += concl(316, '天者，非體之謂，乃象之謂')
    s += [seal()]
    return s

def f9():
    s, _ = title_block('釋地第九　名由界立')
    for y, nm in ((96, '河'), (140, '濟'), (184, '漢'), (228, '江')):
        s += [L(76, y, 430, y, 1.0, FADE)]
        s += [T(434, y + 5, nm, 13, FADE)]
    s += [T(240, 84, '冀', 15, INK, 'middle'), T(120, 128, '豫', 14, INK, 'middle'),
          T(340, 128, '兗', 14, INK, 'middle'), T(140, 216, '荊', 14, INK, 'middle'),
          T(320, 258, '楊', 14, INK, 'middle')]
    rows = [('以水界', '冀・豫・雝・荊・楊・兗', 96), ('以日界', '丹穴・空桐・太平・大蒙', 160),
            ('以地界', '醫無閭之珣玗琪', 224)]
    for (lb, ex, y) in rows:
        s += [R(470, y, 190, 52, 1.3, FADE), T(480, y + 22, lb, 14, ZHE),
              T(480, y + 42, ex, 11, INK)]
    s += [T(76, 296, '九州之中八以水界　燕與齊以國　是為變例', 12, FADE)]
    s += concl(316, '地者，非土之謂，乃界之謂')
    s += [seal()]
    return s

def f10():
    s, _ = title_block('釋丘第十　名由形立')
    s += [L(76, 250, 420, 250, 1.0, FADE)]
    s += [L(76, 250, 96, 206, 1.6), L(96, 206, 146, 206, 1.6), L(146, 206, 166, 250, 1.6)]
    s += [L(196, 250, 216, 206, 1.6), L(216, 206, 242, 206, 1.6), L(242, 206, 248, 176, 1.6),
          L(248, 176, 268, 176, 1.6), L(268, 176, 274, 206, 1.6), L(274, 206, 300, 206, 1.6),
          L(300, 206, 320, 250, 1.6)]
    s += [L(350, 250, 366, 220, 1.6), L(366, 220, 386, 220, 1.6), L(386, 220, 390, 196, 1.6),
          L(390, 196, 404, 196, 1.6), L(404, 196, 410, 220, 1.6), L(410, 220, 430, 220, 1.6),
          L(430, 220, 446, 250, 1.6)]
    s += [T(121, 238, '敦', 13, INK, 'middle'), T(258, 238, '融', 12, INK, 'middle'),
          T(398, 238, '崑崙', 11, INK, 'middle')]
    s += [T(96, 278, '一成・再成銳上・三成　絕高為京非人為', 11, FADE)]
    rows = [('成數', 96), ('所據', 130), ('面勢', 164), ('人為', 198)]
    for (lb, y) in rows:
        s += [R(470, y, 190, 28, 1.2, FADE), T(480, y + 19, lb, 13, INK),
              T(530, y + 19, {'成數': '敦・融・崑崙', '所據': '泥・都・宛', '面勢': '咸・阿・後下', '人為': '非人為之丘'}[lb], 11, FADE)]
    s += concl(316, '丘者，非高之謂，乃形之謂')
    s += [seal()]
    return s

def f11():
    s, _ = title_block('釋山第十一　名生於相')
    s += [R(300, 146, 160, 56, 2.0), T(380, 182, '山名', 22, INK, 'middle', True)]
    cells = [('位', '河南華・河西岳', 88, 72), ('形', '崧・岑・嶠・扈・巋', 520, 72),
             ('相包', '垣／霍', 88, 132), ('土石', '崔嵬／砠', 520, 132),
             ('夾', '澗／澞', 88, 192), ('日光', '朝陽／夕陽', 520, 192)]
    for (lb, ex, x, y) in cells:
        s += [R(x, y, 152, 46, 1.2, FADE), T(x + 8, y + 18, lb, 13, ZHE),
              T(x + 8, y + 38, ex, 10, INK)]
    for (x, y) in ((240, 95), (520, 95), (240, 155), (520, 155), (240, 215), (520, 215)):
        s += [L(x, y, 300 if x < 380 else 460, 174, 0.8)]
    s += concl(316, '山者，非高之謂，乃相之謂')
    s += [seal()]
    return s

def f12():
    s, _ = title_block('釋水第十二　以次第名')
    chains = [('遞注', ['溪', '谷', '溝', '澮', '瀆'], 84),
              ('大小', ['洲', '渚', '沚', '坻'], 182),
              ('人次', ['造舟', '維舟', '方舟', '特舟', '泭'], 268)]
    for (lb, items, y) in chains:
        s += [T(70, y + 6, lb, 13, ZHE)]
        for i, it in enumerate(items):
            x = 124 + i * 94
            s += [R(x, y - 16, 64, 34, 1.2, FADE), T(x + 32, y + 6, it, 12, INK, 'middle')]
            if i < len(items) - 1:
                s += [L(x + 66, y, x + 92, y, 0.8, FADE)]
    s += [T(70, 306, '江出為沱　河出為灉　濟出為濋　汶出為灛　深則厲　淺則揭', 11, FADE)]
    s += concl(316, '水者，非流之謂，乃次之謂')
    s += [seal()]
    return s

def f13():
    s, _ = title_block('釋草第十三　一身多名')
    s += [R(310, 82, 140, 50, 2.0), T(380, 114, '荷・芙蕖', 17, INK, 'middle', True)]
    row1 = [('蕸', '葉', 96), ('菡萏', '華', 264), ('蓮', '實', 432), ('薏', '中薏', 600)]
    row2 = [('藕', '根', 96), ('蔤', '本', 264), ('茄', '莖', 432), ('的', '中', 600)]
    for row, y in ((row1, 172), (row2, 244)):
        for (nm, pos, x) in row:
            s += [R(x - 4, y - 18, 96, 44, 1.1, FADE), T(x + 6, y, nm, 13, INK),
                  T(x + 6, y + 16, pos, 9, FADE)]
    s += [T(96, 148, '一株之内　逐處立名', 12, FADE)]
    s += [T(96, 292, '芣苢・馬舄・車前　一名三號', 11, FADE),
          T(380, 292, '華・榮・秀・英　以狀態分', 11, FADE)]
    s += concl(316, '草者，非類之謂，乃體之謂')
    s += [seal()]
    return s

def f14():
    s, _ = title_block('釋木第十四　葉身相錯')
    s += [R(86, 96, 116, 44, 1.3, FADE), T(144, 124, '松葉', 14, INK, 'middle')]
    s += [R(86, 150, 116, 44, 1.3, FADE), T(144, 178, '柏葉', 14, INK, 'middle')]
    s += [R(330, 96, 116, 44, 1.3, FADE), T(388, 124, '柏身', 14, INK, 'middle')]
    s += [R(330, 150, 116, 44, 1.3, FADE), T(388, 178, '松身', 14, INK, 'middle')]
    s += [T(240, 124, '×', 18, ZHE, 'middle')]
    s += [L(216, 160, 264, 190, 1.0, ZHE), L(216, 190, 264, 160, 1.0, ZHE)]
    s += [R(474, 96, 96, 44, 1.6, ZHE), T(522, 124, '樅', 18, ZHE, 'middle', True)]
    s += [R(474, 150, 96, 44, 1.6, ZHE), T(522, 178, '檜', 18, ZHE, 'middle', True)]
    s += [L(446, 118, 474, 118), L(446, 172, 474, 172)]
    s += [T(86, 232, '樅　松葉柏身　　檜　柏葉松身', 12, FADE)]
    s += [T(86, 262, '椔立死　柛自斃　翳蔽者　　灌木叢　喬木高', 11, FADE)]
    s += concl(316, '木者，非種之謂，乃交之謂')
    s += [seal()]
    return s

def f15():
    s, _ = title_block('釋蟲第十五　據處立名')
    s += [L(110, 200, 380, 130, 1.4), L(380, 130, 650, 200, 1.4),
          L(650, 200, 380, 270, 1.4), L(380, 270, 110, 200, 1.4)]
    s += [L(110, 200, 650, 200, 0.9), L(380, 130, 380, 270, 1.0)]
    s += [T(380, 116, '螟　食葉', 13, INK, 'middle', True), T(380, 290, '蟊　食根', 13, INK, 'middle', True),
          T(96, 196, '賊　食節', 12, INK, 'end'), T(606, 172, '蟓　食心', 12, INK, 'middle')]
    s += [T(86, 322, '有足謂之蟲　無足謂之豸　不過・長踦各取一徵', 11, FADE)]
    s += concl(344, '蟲者，非族之謂，乃據之謂')
    s += [seal()]
    return s

def f16():
    s, _ = title_block('釋魚第十六　類與位')
    s += [R(300, 92, 160, 50, 2.0), T(380, 124, '魚', 20, INK, 'middle', True)]
    s += [R(86, 92, 150, 46, 1.2, FADE), T(96, 112, '鱗屬', 12, ZHE), T(96, 130, '蠑螈入魚', 10, INK)]
    s += [R(524, 92, 150, 46, 1.2, FADE), T(534, 112, '身位', 12, ZHE), T(534, 130, '枕丁・尾丙', 10, INK)]
    s += [L(236, 116, 300, 118), L(474, 118, 524, 116)]
    s += [T(86, 176, '遞轉之鏈', 12, ZHE)]
    for i, nm in enumerate(['蠑螈', '蜥蜴', '蝘蜓', '守宮']):
        x = 86 + i * 148
        s += [R(x, 190, 108, 42, 1.2, FADE), T(x + 54, 217, nm, 13, INK, 'middle')]
        if i < 3:
            s += [T(x + 110, 217, '-', 12, FADE, 'start')]
    s += [T(86, 258, '一物四名　節節相轉　不可斷', 11, FADE)]
    s += concl(316, '魚者，非水之謂，乃類之謂')
    s += [seal()]
    return s

def f17():
    s, _ = title_block('釋鳥第十七　禽獸之界')
    s += [R(96, 92, 200, 60, 1.4), T(196, 118, '二足而羽', 15, INK, 'middle', True), T(196, 140, '禽', 12, ZHE, 'middle')]
    s += [R(420, 92, 200, 60, 1.4), T(520, 118, '四足而毛', 15, INK, 'middle', True), T(520, 140, '獸', 12, ZHE, 'middle')]
    s += [L(360, 80, 360, 240, 1.6, ZHE), T(360, 72, '界', 14, ZHE, 'middle', True)]
    s += [R(96, 176, 244, 56, 1.2, FADE), T(104, 198, '雌雄辨', 12, ZHE),
          T(104, 220, '右掩左為雄　左掩右為雌', 11, INK)]
    s += [R(420, 176, 200, 56, 1.2, FADE), T(428, 198, '足分群', 12, ZHE),
          T(428, 220, '蹼者水禽　縮者林禽', 11, INK)]
    s += [T(96, 264, '不以飛走分　只以足與羽分', 11, FADE)]
    s += concl(316, '禽者，非飛之謂，乃羽之謂')
    s += [seal()]
    return s

def f18():
    s, _ = title_block('釋獸第十八　一獸四名')
    s += [R(304, 152, 152, 56, 2.0), T(380, 186, '狼', 22, INK, 'middle', True)]
    cells = [('牡　貛', '據其性', 96, 92), ('牝　狼', '據其性', 96, 152),
             ('子　獥', '據其齡', 96, 212), ('有力　迅', '據其力', 520, 152)]
    for (nm, note, x, y) in cells:
        s += [R(x, y, 152, 50, 1.2, FADE), T(x + 76, y + 22, nm, 13, INK, 'middle', True),
              T(x + 76, y + 40, note, 9, FADE, 'middle')]
    s += [L(248, 177, 304, 177), L(248, 118, 304, 168), L(248, 236, 304, 192), L(520, 176, 456, 182)]
    s += [T(96, 292, '寓屬・鼠屬・齸屬　以屬分群在前', 11, FADE)]
    s += concl(316, '獸者，非形之謂，乃屬之謂')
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
