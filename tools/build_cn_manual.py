#!/usr/bin/env python3
"""Build the Chinese DipStick manuals (H4 and H / Lite) as PDFs.

Text is laid out with PyMuPDF, screenshots come from tools/sim/out and
out_lite (the real firmware screen code), and the body font is a subset of
Noto Sans SC (SIL OFL 1.1) made on the fly.
"""
import os
import sys

import fitz
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'doc', 'cn', 'images')
OUT = os.path.join(ROOT, 'doc')
def _default_font():
    """First usable Noto Sans SC source: CN_FONT, then the Windows font, then the
    Linux Noto CJK (the SC face is extracted from the .ttc collection)."""
    cands = [os.environ.get('CN_FONT'),
             r'C:\Windows\Fonts\NotoSansSC-VF.ttf',
             os.path.join(ROOT, 'doc', 'cn', 'NotoSansSC-Regular.otf'),
             '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc']
    for c in cands:
        if c and os.path.exists(c):
            return c
    return cands[1]


FONT_SRC = _default_font()
FONT_SUB = os.path.join(ROOT, 'doc', 'cn', 'manual-font.ttf')

W, H = 595, 842                 # A4, points
ML, MR, MT, MB = 58, 58, 64, 58
BODY = W - ML - MR
ACCENT = (0.72, 0.42, 0.02)
INK = (0.10, 0.10, 0.10)
MUTED = (0.42, 0.42, 0.42)


def to_truetype(font):
    """PyMuPDF embeds a CFF subset with the original CID keys, so the glyph ids
    no longer match and Chinese text renders as the wrong glyphs. Converting the
    outlines to a plain TrueType `glyf` table fixes that (and the file is smaller)."""
    if 'glyf' in font:
        return font
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.ttLib import newTable
    glyphs = font.getGlyphSet()
    glyf = newTable('glyf')
    glyf.glyphOrder = font.getGlyphOrder()
    glyf.glyphs = {}
    for name in glyf.glyphOrder:
        pen = TTGlyphPen(glyphs)
        glyphs[name].draw(Cu2QuPen(pen, 2.0, reverse_direction=True))
        glyf[name] = pen.glyph()
    font['glyf'] = glyf
    font['loca'] = newTable('loca')
    for tag in ('CFF ', 'CFF2', 'VORG'):
        if tag in font:
            del font[tag]
    font.sfntVersion = '\0\1\0\0'
    # A CFF font carries a version 0.5 maxp; version 1.0 (TrueType) requires
    # the extra hinting fields, so rebuild the table rather than patch it.
    maxp = newTable('maxp')
    maxp.tableVersion = 0x00010000
    maxp.numGlyphs = len(glyf.glyphOrder)
    maxp.maxPoints = 0
    maxp.maxContours = 0
    for g in glyf.glyphs.values():
        nc = getattr(g, 'numberOfContours', 0) or 0
        if nc > 0:
            maxp.maxContours = max(maxp.maxContours, nc)
            maxp.maxPoints = max(maxp.maxPoints, sum(len(c) for c in g.coordinates))
    maxp.maxCompositePoints = maxp.maxCompositeContours = 0
    maxp.maxComponentElements = maxp.maxComponentDepth = 0
    maxp.maxZones = 2
    maxp.maxTwilightPoints = 0
    maxp.maxStorage = maxp.maxFunctionDefs = maxp.maxInstructionDefs = 0
    maxp.maxStackElements = maxp.maxSizeOfInstructions = 0
    font['maxp'] = maxp
    return font


def pick_font(chars):
    if FONT_SRC.lower().endswith('.ttc'):
        from fontTools.ttLib import TTCollection
        coll = TTCollection(FONT_SRC)
        picked = None
        for f in coll.fonts:
            if f['name'].getDebugName(4) == 'Noto Sans CJK SC':
                picked = f
                break
        font = picked if picked is not None else coll.fonts[0]
    else:
        font = TTFont(FONT_SRC)
    if 'fvar' in font:
        font = instantiateVariableFont(font, {'wght': 400})
    chars = set(chars) | set('目录第页·•DipStick 中文手册 Dude Tested GPL v3 本中文手册由本项目维护，固件与截图均来自当前中文版。上游项目：HamRadioDude/NanoVNA-DipStick 字体：Fusion Pixel Noto Sans SC（SIL OFL）')
    text = ''.join(sorted(chars)) + ' 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.,;:!?()[]{}<>/\\-+*=#%&@_|~^"\'' + '，。、；：？！“”‘’（）《》【】…—·×÷±≈≤≥°Ωμ'
    opts = subset.Options()
    opts.layout_features = ['*']
    opts.name_IDs = ['*']
    opts.notdef_outline = True
    opts.cid = 0                       # never keep CID-keyed names in the subset
    sub = subset.Subsetter(options=opts)
    sub.populate(text=text)
    sub.subset(font)
    to_truetype(font)
    font.save(FONT_SUB)


class Flow:
    def __init__(self, doc, font, toc=None, first_chapter=None):
        self.doc = doc
        self.font = font
        self.toc = toc                 # list to fill (pass 1) or to read (pass 2)
        self.page = None
        self.y = 0
        self.chapter = ''
        self.new_page()
        self.first_chapter = first_chapter

    # ---- page furniture -------------------------------------------------
    def new_page(self):
        self.page = self.doc.new_page(width=W, height=H)
        self.y = MT
        self.header()
        self.footer()

    def header(self):
        if self.chapter:
            self.text(self.chapter, W - MR, MT - 26, 8.5, MUTED, align=1)

    def footer(self):
        n = self.doc.page_count
        self.text(f'DipStick 中文手册 · {n}', ML, H - 34, 8.5, MUTED)
        self.text('Dude Tested · GPL v3', W - MR, H - 34, 8.5, MUTED, align=1)

    # ---- primitives -----------------------------------------------------
    def text(self, s, x, y, size, color=INK, align=0):
        w = self.font.text_length(s, size)
        if align == 1:
            x -= w
        elif align == 2:
            x -= w / 2
        self.page.insert_text((x, y), s, fontname='cn', fontfile=FONT_SUB,
                              fontsize=size, color=color)

    def wrap(self, s, size, width):
        lines, line = [], ''
        for ch in s:
            if ch == '\n':
                lines.append(line)
                line = ''
                continue
            if self.font.text_length(line + ch, size) > width and line:
                if ch in '。，、；：？！）】》”’':
                    line += ch
                    lines.append(line)
                    line = ''
                else:
                    lines.append(line)
                    line = ch
            else:
                line += ch
        if line:
            lines.append(line)
        return lines

    def need(self, h):
        if self.y + h > H - MB:
            self.new_page()

    def para(self, s, size=10.5, gap=7, color=INK):
        lines = self.wrap(s, size, BODY)
        lh = size * 1.62
        for i, line in enumerate(lines):
            self.need(lh)
            self.text(line, ML, self.y, size, color)
            self.y += lh
        self.y += gap

    def h1(self, s):
        self.doc and None
        if self.chapter:
            self.new_page()
        self.chapter = s
        self.page = self.doc[-1]
        # cover the old header area and redraw with the new chapter
        self.page.draw_rect(fitz.Rect(W - MR - 200, MT - 40, W - MR, MT - 18), color=None, fill=(1, 1, 1))
        self.header()
        self.text(s, ML, self.y + 14, 20, ACCENT)
        self.y += 34
        if self.toc is not None and self.first_pass:
            self.toc.append((1, s, self.doc.page_count))

    def h2(self, s):
        self.need(30)
        self.y += 6
        self.text(s, ML, self.y + 10, 12.5, ACCENT)
        self.y += 24
        if self.toc is not None and self.first_pass:
            self.toc.append((2, s, self.doc.page_count))

    def bullets(self, items, size=10.5):
        for it in items:
            lines = self.wrap(it, size, BODY - 16)
            lh = size * 1.55
            self.need(lh)
            self.text('•', ML + 2, self.y, size, ACCENT)
            for j, line in enumerate(lines):
                self.need(lh)
                self.text(line, ML + 16, self.y, size, INK)
                self.y += lh
            self.y += 2
        self.y += 5

    def note(self, s, size=9.5):
        lines = self.wrap(s, size, BODY - 24)
        lh = size * 1.5
        h = lh * len(lines) + 16
        self.need(h)
        self.page.draw_rect(fitz.Rect(ML, self.y - 3, W - MR, self.y + h - 6), color=None, fill=(0.97, 0.95, 0.90))
        yy = self.y + 9
        for line in lines:
            self.text(line, ML + 12, yy, size, (0.45, 0.30, 0.10))
            yy += lh
        self.y += h

    def image(self, path, caption, width=300):
        img = fitz.open(path)
        iw, ih = img[0].rect.width, img[0].rect.height
        img.close()
        h = width * ih / iw
        if self.y + h + 30 > H - MB:
            self.new_page()
        x = ML + (BODY - width) / 2
        self.page.insert_image(fitz.Rect(x, self.y, x + width, self.y + h), filename=path)
        self.y += h + 13
        self.text(caption, W / 2, self.y, 8.5, MUTED, align=2)
        self.y += 20

    def table(self, headers, rows, widths=None):
        size = 9.5
        lh = size * 1.45
        colw = widths or [BODY * 0.38, BODY * 0.62]
        # header
        self.need(lh + 14)
        self.page.draw_rect(fitz.Rect(ML, self.y - 2, W - MR, self.y + lh + 2), color=None, fill=(0.95, 0.93, 0.88))
        self.text(headers[0], ML + 6, self.y + size, size, ACCENT)
        self.text(headers[1], ML + colw[0] + 6, self.y + size, size, ACCENT)
        self.y += lh + 6
        for a, b in rows:
            la = self.wrap(a, size, colw[0] - 12)
            lb = self.wrap(b, size, colw[1] - 12)
            rh = max(len(la), len(lb)) * lh
            self.need(rh + 6)
            yy = self.y
            for line in la:
                self.text(line, ML + 6, yy + size, size, INK)
                yy += lh
            yy = self.y
            for line in lb:
                self.text(line, ML + colw[0] + 6, yy + size, size, INK)
                yy += lh
            self.y += rh + 5
        self.y += 6

    def step(self, n, s, size=10.5):
        lines = self.wrap(s, size, BODY - 26)
        lh = size * 1.55
        self.need(lh * len(lines))
        self.page.draw_circle((ML + 7, self.y - 3), 8, color=None, fill=ACCENT)
        self.text(str(n), ML + 7, self.y + 1, 8.5, (1, 1, 1), align=2)
        for line in lines:
            self.text(line, ML + 24, self.y, size, INK)
            self.y += lh
        self.y += 3


def cover(doc, font, title, subtitle, version, hero):
    page = doc.new_page(width=W, height=H)
    page.draw_rect(fitz.Rect(0, 0, W, 10), color=None, fill=ACCENT)
    page.insert_text((ML, 120), title, fontname='cn', fontfile=FONT_SUB, fontsize=30, color=INK)
    page.insert_text((ML, 156), subtitle, fontname='cn', fontfile=FONT_SUB, fontsize=14, color=MUTED)
    page.insert_text((ML, 196), version, fontname='cn', fontfile=FONT_SUB, fontsize=10.5, color=ACCENT)
    img = fitz.open(hero)
    iw, ih = img[0].rect.width, img[0].rect.height
    img.close()
    h = 300 * ih / iw
    x = (W - 300) / 2
    page.insert_image(fitz.Rect(x, 230, x + 300, 230 + h), filename=hero)
    page.insert_text((ML, 760), '本中文手册由本项目维护，固件与截图均来自当前中文版。', fontname='cn',
                     fontfile=FONT_SUB, fontsize=9, color=MUTED)
    page.insert_text((ML, 778), '上游项目：HamRadioDude/NanoVNA-DipStick · 字体：Fusion Pixel / Noto Sans SC（SIL OFL）',
                     fontname='cn', fontfile=FONT_SUB, fontsize=9, color=MUTED)


def toc_pages(doc, font, entries):
    for _ in range(1):
        page = doc.new_page(width=W, height=H)
        page.insert_text((ML, H - 34), f'DipStick 中文手册 · {doc.page_count}', fontname='cn',
                         fontfile=FONT_SUB, fontsize=8.5, color=MUTED)
    page = doc[1]
    y = MT + 14
    page.insert_text((ML, y), '目录', fontname='cn', fontfile=FONT_SUB, fontsize=20, color=ACCENT)
    y += 32
    for lvl, title, pno in entries:
        x = ML + (0 if lvl == 1 else 18)
        size = 10 if lvl == 1 else 9
        page.insert_text((x, y), title, fontname='cn', fontfile=FONT_SUB, fontsize=size,
                         color=INK if lvl == 1 else MUTED)
        page.insert_text((W - MR, y), str(pno), fontname='cn', fontfile=FONT_SUB, fontsize=size,
                         color=INK if lvl == 1 else MUTED, )
        y += 15.5 if lvl == 1 else 13


def build(name, title, subtitle, version, hero, blocks, outfile):
    chars = set(title + subtitle + version)
    for b in blocks:
        for part in b[1:]:
            if isinstance(part, str):
                chars.update(part)
            elif isinstance(part, (list, tuple)):
                for x in part:
                    if isinstance(x, str):
                        chars.update(x)
                    elif isinstance(x, (list, tuple)):
                        for y in x:
                            chars.update(str(y))
    pick_font(chars)

    # pass 1: lay out the body and collect chapter start pages
    doc = fitz.open()
    cover(doc, None, title, subtitle, version, hero)
    toc_pages(doc, None, [])
    font = fitz.Font(fontfile=FONT_SUB)
    f = Flow(doc, font, toc=[])
    f.first_pass = True
    for b in blocks:
        kind = b[0]
        if kind == 'h1':
            f.h1(b[1])
        elif kind == 'h2':
            f.h2(b[1])
        elif kind == 'p':
            f.para(b[1])
        elif kind == 'b':
            f.bullets(b[1])
        elif kind == 'n':
            f.note(b[1])
        elif kind == 'img':
            f.image(b[1], b[2], b[3] if len(b) > 3 else 300)
        elif kind == 't':
            f.table(b[1], b[2])
        elif kind == 's':
            for i, item in enumerate(b[1], 1):
                f.step(i, item)
        elif kind == 'pb':
            f.new_page()
    entries = f.toc
    doc.close()

    # pass 2: same body, with the real table of contents filled in
    doc = fitz.open()
    cover(doc, None, title, subtitle, version, hero)
    toc_pages(doc, None, entries)
    font = fitz.Font(fontfile=FONT_SUB)
    f = Flow(doc, font, toc=entries)
    f.first_pass = False
    for b in blocks:
        kind = b[0]
        if kind == 'h1':
            f.h1(b[1])
        elif kind == 'h2':
            f.h2(b[1])
        elif kind == 'p':
            f.para(b[1])
        elif kind == 'b':
            f.bullets(b[1])
        elif kind == 'n':
            f.note(b[1])
        elif kind == 'img':
            f.image(b[1], b[2], b[3] if len(b) > 3 else 300)
        elif kind == 't':
            f.table(b[1], b[2])
        elif kind == 's':
            for i, item in enumerate(b[1], 1):
                f.step(i, item)
        elif kind == 'pb':
            f.new_page()
    doc.set_metadata({'title': title, 'author': 'Dude Tested / 中文版维护者', 'subject': subtitle})
    doc.save(outfile, deflate=True, garbage=3)
    print(outfile, doc.page_count, 'pages', os.path.getsize(outfile), 'bytes')
    doc.close()


def h4_blocks():
    I = lambda n: os.path.join(IMG, f'h4_{n}.png')
    return [
        ('h1', '1 简介'),
        ('p', 'DipStick 把 NanoVNA-H4 变成一台手持天线分析仪：把接口朝上握持，选好频段，直接读驻波比。本中文版固件在 H4（STM32F303，4 英寸屏）上运行，界面与手册均为简体中文。'),
        ('p', '截图由固件自身的屏幕代码在 PC 上渲染，分辨率与 H4 竖屏一致（320×480）。'),
        ('h2', '1.1 包装与要求'),
        ('t', ('项目', '说明'), [
            ('NanoVNA-H4', '4 英寸机型（STM32F303）。不支持 2.8 英寸 NanoVNA-H，请改用 H 版固件。'),
            ('硬件版本 4.3 或更新', '仅 micro-SD 备份需要；更早的 H4 其他功能不受影响。'),
            ('OPEN / SHORT / LOAD 校准件', '包装内三个 SMA 校准插头。'),
            ('USB-C 数据线与电脑', '仅安装或更新固件时使用。'),
            ('micro-SD 卡（≤32 GB，FAT32）', '可选，用于备份校准。'),
        ]),
        ('h1', '2 安全须知'),
        ('n', '警告 — 发射功率：绝不要把 H4 接到发射机、功放或正在发射的天线接口。几瓦功率就会损坏测量输入。连接前先把天线从电台拆下。'),
        ('n', '警告 — 雷电与静电：雷雨时不要测量。连接长天线或同轴线前先放电（把芯线短暂碰一下屏蔽层），风和附近雷暴积累的静电可能损坏端口 1。'),
        ('p', '注意 — 接头：SMA 接头只需手指拧紧。过度用力或在接口处弯折电缆会损坏接头。电池：只用 USB 充电器充电；电池鼓包或外壳发热时停止使用。'),
        ('p', '说明：H4 的输出信号只有毫瓦级，正常使用不会干扰其他电台。'),
        ('h1', '3 部件与操作'),
        ('img', I('01_menu_first_run'), '主菜单：接口朝上，顶部为状态栏，底部为四个软键。', 280),
        ('h2', '3.1 接口与屏幕布局'),
        ('p', 'DipStick 只用端口 1（S11，反射测量）。端口 2 用于双端口测量，本固件不使用。屏幕顶部状态栏显示当前频段、校准状态与电量。'),
        ('h2', '3.2 其他控件'),
        ('t', ('控件', '用途'), [
            ('旋钮（jog）', '上下拨动移动，按下选择，长按返回。'),
            ('电源开关', '开关 H4。'),
            ('USB-C', '充电、固件更新，以及 NanoVNA-Saver 等上位机程序。'),
            ('micro-SD 槽', '备份校准（硬件 4.3 及以后）。'),
            ('触摸屏', '点按列表、按键和图表；精细操作建议用塑料触控笔。'),
        ]),
        ('h1', '4 使用 ZeenkoVNA 更新固件'),
        ('p', '推荐用 ZeenkoVNA 的固件更新功能刷写：不需要命令行，也不必安装 STM32 工具。更新前确认下载的是 H4 文件，并保持 USB 连接稳定。'),
        ('img', os.path.join(IMG, 'zeenko_main_zh.png'), 'ZeenkoVNA 主界面：右侧“设备”面板是固件更新入口（红框）。', 330),
        ('h2', '4.1 准备'),
        ('s', [
            '从本仓库 Releases 下载 NanoVNA-H4_DipStick-zh_CN.bin，并核对 SHA-256。',
            '给 H4 充电，使用可靠的数据线连接电脑。',
            '关闭其他占用串口的程序（NanoVNA-Saver 等）。',
        ]),
        ('h2', '4.2 打开固件更新'),
        ('p', '启动 ZeenkoVNA，点右侧“设备”，再点“固件更新（DFU）…”。如果设备已经处于 DFU 模式，ZeenkoVNA 检测到后会自动打开这个窗口。'),
        ('img', os.path.join(IMG, 'zeenko_device_panel.png'), '“设备”面板中的“固件更新（DFU）…”入口（红框）。', 270),
        ('img', os.path.join(IMG, 'zeenko_firmware_dialog.png'), '固件更新窗口：选择固件文件后点“上传”。', 330),
        ('h2', '4.3 让 H4 进入 DFU'),
        ('p', '关机时按住旋钮再开机，屏幕保持黑色即进入 DFU；已装 DipStick 时也可在“设置 → 固件更新”连按两次。回到 ZeenkoVNA 点“刷新”，“DFU 设备”下拉框应出现设备；若仍显示“未找到 DFU 设备”，换一个 USB 口或数据线再试。'),
        ('h2', '4.4 选择文件并上传'),
        ('s', [
            '点“浏览…”，选择 NanoVNA-H4_DipStick-zh_CN.bin。',
            '确认“DFU 设备”已选中。',
            '点“上传”，等待进度完成；期间不要拔线或关机。',
            '完成后设备自动重启；若没有重启，关机再开机。',
        ]),
        ('h2', '4.5 刷写之后'),
        ('p', '关机再开机，H4 会以竖屏进入主菜单。请到“设置 → 信号发生器芯片”确认型号：多数新机为 MS5351，较老机型为 Si5351，4.4_ZK 为 SWC5351。选错会导致 300 MHz 以上读数异常。'),
        ('p', '无法开机：按住旋钮再开机进入 DFU，按上述步骤重新刷写。'),
        ('h1', '5 基本操作'),
        ('h2', '5.1 旋钮'),
        ('p', '拨动旋钮移动选择，按下打开；长按返回上一级。列表移动时持续拨动可连续滚动。'),
        ('h2', '5.2 触摸'),
        ('p', '可直接点按列表行、底部按键和图表。屏幕标题带「?」时，点标题可打开该页帮助。'),
        ('h2', '5.3 顶部状态栏'),
        ('p', '左侧显示当前频段或页面标题，中间显示校准状态（已校准 / 预置 / 未校准），右侧为电量。当前扫描范围超出已加载校准的范围、无法逐点插值时，也会显示红色「未校准」。'),
        ('h2', '5.4 主菜单'),
        ('p', '主菜单包含：天线检测、多频段扫描、调谐模式、驻波比曲线、电缆检测、已存结果、校准、高级、设置。'),
        ('img', I('08_bands_hf'), '频段列表：每个频段右侧显示覆盖它的校准槽；未校准的频段会先进入校准。', 280),
        ('h1', '6 校准'),
        ('h2', '6.1 初始状态'),
        ('p', '首次开机，HF、VHF/UHF、LoRa/33cm 三个范围带有内置预置校准，可以立即粗略测量。要获得可信读数，请用包装内的校准件重新校准。'),
        ('h2', '6.2 校准范围'),
        ('t', ('范围', '频率'), [
            ('HF 全段', '1.5 – 31 MHz'),
            ('VHF/UHF', '45 – 475 MHz'),
            ('LoRa/33cm', '800 – 1000 MHz'),
            ('仅此频段', '校准当前频段，占用一个独立槽位'),
        ]),
        ('p', 'H4 共 7 个校准槽：三个范围预设，加上「仅此频段」按频段选择槽位。ADS-B 978/1090、航空、海上等其它频段请用「仅此频段」单独校准。'),
        ('p', '「仅此频段」会优先使用空闲槽位，频段列表会显示每个频段使用的槽位；如果保存会覆盖其他频段正在使用的校准，该行会显示“再按一次”，再按「开始」才执行。'),
        ('h2', '6.3 分步校准'),
        ('s', [
            '进入「校准」，选择范围；若已选频段，最后一行是「仅此频段」。',
            '按「开始」。屏幕提示「连接：开路」，把 OPEN 校准件接到端口 1，按「测量」。',
            '提示「换接：短路」时换上 SHORT，按「测量」。',
            '提示「换接：负载」时换上 LOAD，按「测量」。',
            '完成后显示校准完成页，按「天线检测」直接开始测量。',
        ]),
        ('img', I('03_cal_setup'), '校准范围选择。', 280),
        ('img', I('04_cal_open'), '开路步骤：箭头指向端口 1，底部为「测量」。', 280),
        ('h2', '6.4 接错校准件'),
        ('p', '如果在某一步接错，屏幕会提示读数像开路、短路或负载，并给出「重测开路」或「重新测量」。按提示更换校准件后重测即可；也可以按「忽略」继续，但读数可能不可信。'),
        ('img', I('05_cal_wrong_part'), '接错校准件时的提示。', 280),
        ('h1', '7 天线检测'),
        ('h2', '7.1 打开'),
        ('p', '在主菜单选择「天线检测」，或在校准完成后直接进入。用「频段」键选择频段；已存校准缺失时会提示先校准。'),
        ('h2', '7.2 读数'),
        ('img', I('02_check_starter'), '天线检测：大号字为目标频点驻波比，下方为细节行。', 280),
        ('t', ('行', '含义'), [
            ('目标点驻波比', '目标频点处的驻波比，并以五格评级。'),
            ('最低驻波比', '整个扫描范围内的最低点及其频率；在边缘时会标出「低端边缘 / 高端边缘」。'),
            ('目标点阻抗', '目标频点的 R + jX。'),
            ('2:1 带宽', '驻波比不超过 2:1 的频带宽度。'),
            ('频段边缘', '频段低端与高端的驻波比。'),
            ('目标频点', '点按可输入精确频率。'),
            ('模式', 'CW / 数字 / SSB / AM / FM / 频段，按模式移动目标频点。'),
        ]),
        ('h2', '7.3 修剪天线'),
        ('p', '若谐振点低于目标频点，屏幕给出「缩短」；高于目标频点则给出「加长」，并显示偏差百分比。若谐振点在扫描范围外，会提示「谐振点超出扫描范围」。'),
        ('h2', '7.4 按键'),
        ('p', '「菜单」返回主菜单；左右方向键切换频段；「频段」打开频段列表；「保存」保存本次结果；未校准时最后一键为「校准」。'),
        ('h1', '8 多频段扫描'),
        ('p', '对一组频段逐段扫描，显示每段的最低驻波比与频率，适合多频段天线。用「分组」选择 HF、VHF/UHF、LoRa/ISM 或其他业务；按「扫描」重新扫描；选一行按「打开」进入该频段的天线检测。'),
        ('img', I('25_multi_hf'), '多频段扫描结果。', 280),
        ('h1', '9 调谐模式'),
        ('p', '单一频率实时测量，适合边看边调天调器、匹配网络或鞭状天线。屏幕显示驻波比、阻抗、串联 L/C、回波损耗、|Z|、相位与 Q，以及带最佳标记的驻波比表。'),
        ('img', I('18_tune'), '调谐模式：按「频率」可输入精确频率，按「步进」改变步长。', 280),
        ('h2', '9.1 改变频率'),
        ('p', '按「频率」或点按频率数字输入；旋钮或 - / + 按键按当前步进调整。驻波比表上的白线表示进入本页以来的最低驻波比。'),
        ('h1', '10 图表'),
        ('p', '图表页提供驻波比曲线、史密斯圆图与 R+jX 曲线。转动旋钮或点按图表移动标记，顶部显示标记处的频率、驻波比与阻抗；按「图表」切换类型，方向键切换频段。'),
        ('img', I('34_chart_swr'), '驻波比曲线与标记。', 280),
        ('img', I('35_chart_smith'), '史密斯圆图，绿色圆为 2:1 驻波比边界。', 280),
        ('h1', '11 电缆检测'),
        ('h2', '11.1 测量'),
        ('p', '把同轴线接到端口 1，末端保持开路。按「同轴线」选择线缆类型，或按「自定义」输入速度因子；再按「测量」。长度按所选线缆的速度因子换算。'),
        ('img', I('39_cable_start'), '电缆检测：未测量时的提示。', 280),
        ('h2', '11.2 结果'),
        ('p', '结果页显示长度、末端状态（开路 / 短路）、所用同轴线与 VF、当前频段的损耗，以及 28 MHz 和 146 MHz 的单程损耗。'),
        ('img', I('48_coaxt_result'), '同轴线测试结果：Z0、VF 与延迟。', 280),
        ('h2', '11.3 损耗表'),
        ('p', '「损耗表」列出 160m 到 70cm 各频段以及 LoRa 868/915 的损耗。LoRa 行需要 LoRa/33cm 校准。'),
        ('h2', '11.4 提示信息'),
        ('bullets', [
            '末端检测为短路：显示的长度就是到短路点的距离，可据此查找短路或压伤位置。',
            '末端接有负载：测量前请取下天线或负载。',
            '长度超限：电缆过长，当前扫描无法覆盖，建议分段检查。',
            '需要校准：先完成 HF 全段校准；短线与 146 MHz 损耗还需 VHF/UHF 校准。',
        ]),
        ('h2', '11.5 同轴线测试'),
        ('p', '同轴线测试用开路与短路两次读数计算特性阻抗 Z0，不需要长度或 VF；输入实际长度后还会给出速度因子。按「使用 VF」可把它保存为电缆检测的自定义 VF。'),
        ('h1', '12 已存结果'),
        ('p', '在天线检测中按「保存」保存当前结果（保留最近 10 条）。在「已存结果」中选择一条，按「比较」，即可把保存曲线叠加到同频段的实时扫描上，查看调整前后的变化。'),
        ('img', I('16_saved_list'), '已存结果列表。', 280),
        ('h1', '13 设置'),
        ('t', ('设置项', '说明'), [
            ('主题', '界面配色。'),
            ('亮度', '屏幕背光。'),
            ('屏幕方向', '接口朝上或翻转。'),
            ('旋钮方向', '正常或反向。'),
            ('触屏校准', '用触控笔或指甲完成三点校准。'),
            ('备份到 SD / 从 SD 恢复', '把校准写入卡内 DIPSTICK 文件夹，或从卡恢复。'),
            ('参考阻抗', '50 Ω 或 75 Ω；75 Ω 用于电视同轴与 75 Ω 天线。'),
            ('ITU 区域', '选择 IARU 区域，影响模式目标频点与部分频段边界。'),
            ('信号发生器芯片', '必须与实际芯片一致。'),
            ('固件更新', '按两次进入 DFU。'),
        ]),
        ('img', I('31_settings'), '设置页。', 280),
        ('h1', '14 故障排除'),
        ('t', ('现象', '处理'), [
            ('屏幕显示「未接负载」', '检查同轴线与接头，确认天线已接好。'),
            ('提示「尚未校准」', '按「校准」完成对应范围的校准。'),
            ('没有谐振点 / 曲线平坦', '可能是宽带天线、假负载或高损耗同轴线。'),
            ('300 MHz 以上读数异常', '检查「信号发生器芯片」是否选对。'),
            ('刷写后黑屏', '按住旋钮开机进入 DFU，重新刷写或刷回备份。'),
            ('SD 卡无法识别', '确认 FAT32、容量 ≤32 GB；H4 硬件需 4.3 以上。'),
            ('触摸点偏', '重新做触屏校准，使用触控笔或指甲。'),
        ]),
        ('h1', '15 规格与快捷参考'),
        ('bullets', [
            '屏幕：320 × 480 竖屏。',
            '扫描点数：201 点。',
            '测量端口：端口 1（S11）；端口 2 不使用。',
            '校准槽：7 个。',
            '数据接口：USB-C；校准备份：micro-SD（硬件 4.3+）。',
        ]),
        ('h2', '15.1 各屏按键'),
        ('p', '「返回 / 菜单」始终在最右侧，主要操作紧挨在它左边；其余按键保持原有顺序。'),
        ('t', ('页面', '按键（屏幕从左到右）'), [
            ('主菜单', '上移、下移、打开、返回'),
            ('天线检测', '▼、频段、▲、保存/校准、菜单'),
            ('调谐模式', '步进、-、+、频率、菜单'),
            ('图表', '▼、▲、图表、菜单/返回'),
            ('电缆检测', '同轴线、米/英尺、损耗表、测量、菜单'),
            ('校准步骤', '测量、忽略、重测、返回'),
        ]),
        ('h2', '15.2 支持'),
        ('p', '问题与建议请发到本仓库的 Issues，并注明机型、固件版本与硬件版本。'),
        ('h1', '16 许可与致谢'),
        ('p', '本固件与手册基于 HamRadioDude/NanoVNA-DipStick，遵循 GNU GPL v3 或更高版本发布；上游为 DiSlord 的 NanoVNA-D 与 edy555 的原始 NanoVNA。中文字形来自 Fusion Pixel Font（SIL OFL 1.1），手册字体为 Noto Sans SC（SIL OFL 1.1）。'),
        ('p', '欢迎在自行搭建或销售的主机上安装本固件，并随附本手册；请保留完整手册与致谢，并按 GPL 提供源码。'),
    ]


def lite_blocks():
    I = lambda n: os.path.join(IMG, f'lite_{n}.png')
    return [
        ('h1', '1 简介'),
        ('p', 'DipStick Lite 是面向 2.8 英寸 NanoVNA-H（STM32F072，320×240）的简化版固件：保留天线检测、调谐、驻波比曲线、HF 总览、电缆检测、同轴线测试与校准向导，界面为简体中文。'),
        ('p', 'H 的 Flash 与 RAM 都很紧张，因此 Lite 去掉了 SD 卡界面、主题与部分 H4 功能，扫描点数为 101 点。'),
        ('h1', '2 安全须知'),
        ('n', '警告：绝不要把 H 接到发射机或正在发射的天线。测量前先给长天线和同轴线放电。SMA 接头只用手拧紧。雷雨时不要测量。'),
        ('p', '与任何第三方固件一样，刷写风险自负；H 的 DFU 模式固化在芯片中，刷写失败通常可以恢复。'),
        ('h1', '3 使用 ZeenkoVNA 更新固件'),
        ('p', '推荐用 ZeenkoVNA 的固件更新功能刷写，不需要命令行。更新前确认下载的是 2.8 英寸 H 的文件。'),
        ('img', os.path.join(IMG, 'zeenko_main_zh.png'), 'ZeenkoVNA 主界面：右侧“设备”面板是固件更新入口（红框）。', 330),
        ('h2', '3.1 准备'),
        ('s', [
            '从本仓库 Releases 下载 NanoVNA-H_DipStick-Lite-zh_CN.bin，并核对 SHA-256。',
            '给 H 充电，使用可靠的数据线连接电脑。',
            '关闭其他占用串口的程序。',
        ]),
        ('h2', '3.2 打开固件更新'),
        ('p', '启动 ZeenkoVNA，点右侧“设备”，再点“固件更新（DFU）…”。'),
        ('img', os.path.join(IMG, 'zeenko_device_panel.png'), '“设备”面板中的“固件更新（DFU）…”入口（红框）。', 270),
        ('h2', '3.3 进入 DFU 并上传'),
        ('p', '关机时按住旋钮再开机，屏幕保持黑色即进入 DFU；已装 Lite 时也可在“设置 → 固件”连按两次。回到 ZeenkoVNA 点“刷新”，“DFU 设备”下拉框出现设备后，点“浏览…”选择 NanoVNA-H_DipStick-Lite-zh_CN.bin，再点“上传”。期间不要拔线或关机。'),
        ('img', os.path.join(IMG, 'zeenko_firmware_dialog.png'), '固件更新窗口：选择固件文件后点“上传”。', 330),
        ('h2', '3.4 校准槽'),
        ('p', 'H 版有 4 个校准槽：HF 全段、VHF/UHF、LoRa/33cm 和 ADS-B（940–1120 MHz，覆盖 978 与 1090）。不再有“仅此频段”槽位；旧版第 4 槽存的“仅此频段”升级后会按 ADS-B 解释，因此建议升级后重新校准需要的范围，此后升级会保留校准。'),
        ('h1', '4 控件与界面'),
        ('img', I('01_menu'), '主菜单：顶部状态栏，底部软键。', 250),
        ('t', ('控件', '用途'), [
            ('旋钮', '拨动移动，按下选择，长按返回。'),
            ('触摸屏', '点按列表、按键与图表；建议用触控笔。'),
            ('电源开关', '开关机。'),
            ('USB-C', '充电、固件更新与上位机连接。'),
        ]),
        ('p', '屏幕为竖屏、接口朝上。状态栏显示标题、频段、校准状态与电量；底部四个软键随页面变化。'),
        ('h1', '5 校准'),
        ('p', '首次使用前请校准要用的范围。主菜单进入「校准」，选择 HF 全段、VHF/UHF、LoRa/33cm 或 ADS-B。'),
        ('s', [
            '按「开始」，按提示把开路件接到端口 1，按「测量」。',
            '换上短路件，按「测量」。',
            '换上负载，按「测量」。',
            '完成后进入「校准完成」，可直接打开天线检测。',
        ]),
        ('img', I('02_cal_setup'), '校准范围选择（H 版四个预设）。', 250),
        ('img', I('03_cal_open'), '开路步骤。接错时屏幕会提示并允许重测。', 250),
        ('h1', '6 天线检测'),
        ('p', '选择频段后进入天线检测：大号数字为目标频点驻波比，配五格评级；下方依次为最低驻波比、目标点阻抗、目标频点与模式。'),
        ('img', I('07_check_20m'), '天线检测：目标点驻波比、最低驻波比与修剪建议。', 250),
        ('p', '「频段- / 频段+」切换频段，「模式」在 CW/数字/SSB/AM/FM 之间切换目标频点。若谐振点低于目标，提示「缩短」；高于目标提示「加长」。'),
        ('h1', '7 调谐模式'),
        ('p', '单频实时测量驻波比与阻抗，配驻波比表与最佳标记。按「频率」输入精确频率，按「步进」改变步长；未校准时页面会提示。'),
        ('img', I('17_tune'), '调谐模式。', 250),
        ('h1', '8 驻波比曲线'),
        ('p', '显示当前频段的驻波比曲线与标记，转动旋钮或点按图表移动标记，顶部显示标记处读数。'),
        ('img', I('12_chart'), '驻波比曲线。', 250),
        ('h1', '9 HF 总览'),
        ('p', '一次查看 HF 各频段的最低驻波比，适合快速判断多频段天线；选择某一行可进入该频段的天线检测。'),
        ('img', I('14_hf_overview'), 'HF 总览。', 250),
        ('h1', '10 电缆检测'),
        ('p', '同轴线接端口 1，末端开路。选择线缆类型或自定义 VF，按「测量」。结果包括长度、末端状态、当前频段损耗与 28/146 MHz 损耗；「损耗表」列出各频段损耗。'),
        ('img', I('18_cable_start'), '电缆检测。', 250),
        ('bullets', [
            '末端短路：显示到短路点的距离。',
            '末端接有负载：请先取下。',
            '长度超限：建议分段测量。',
            '需要 HF 校准；短线与 146 MHz 损耗需 VHF/UHF 校准。',
        ]),
        ('h1', '11 同轴线测试'),
        ('p', '开路、短路两次测量得到 Z0；输入实际长度可计算速度因子（VF）。按「使用 VF」保存为电缆检测的自定义值。'),
        ('img', I('26_coax_result'), '同轴线测试结果。', 250),
        ('h1', '12 设置'),
        ('t', ('设置项', '说明'), [
            ('屏幕方向', '接口朝上或翻转。'),
            ('旋钮', '正常或反向。'),
            ('电源', '开机进入上次频段或主菜单。'),
            ('ITU 区域', '影响模式目标与部分频段边界。'),
            ('PC 连接', 'USB 或串口；一般保持 USB。'),
            ('触屏校准', '按屏幕提示完成校准。'),
            ('固件', '按两次进入 DFU。'),
            ('关于', '版本与致谢。'),
        ]),
        ('img', I('33_about'), '关于页。', 250),
        ('h1', '13 故障排除'),
        ('t', ('现象', '处理'), [
            ('未接负载 / 无读数', '检查同轴线、接头与天线。'),
            ('尚未校准', '按「校准」完成对应范围。'),
            ('HF 总览全部为空', '先完成 HF 全段校准。'),
            ('PC 程序连不上', '检查「PC 连接」是否为 USB，换数据线。'),
            ('触摸点偏', '重新做触屏校准。'),
            ('刷写后黑屏', '按住旋钮开机进入 DFU，重新刷写或刷回备份。'),
        ]),
        ('h1', '14 与完整版差异、许可'),
        ('bullets', [
            '屏幕 320×240，扫描 101 点。',
            '4 个校准槽；无 SD 卡界面、无主题设置。',
            '保留天线检测、调谐、驻波比曲线、HF 总览、电缆/同轴线测试与校准向导。',
        ]),
        ('p', '本固件与手册基于 HamRadioDude/NanoVNA-DipStick（GPL v3+），上游为 DiSlord 的 NanoVNA-D 与 edy555 的 NanoVNA。中文字形为 Fusion Pixel Font（SIL OFL 1.1），手册字体为 Noto Sans SC（SIL OFL 1.1）。'),
    ]


if __name__ == '__main__':
    build('h4', 'DipStick 使用说明书', 'NanoVNA-H4 简体中文版', '固件 DT-1.17 · 中文手册 1.1 · 2026-12-15',
          os.path.join(IMG, 'h4_01_menu_first_run.png'), h4_blocks(),
          os.path.join(OUT, 'DipStick-User-Manual-zh_CN.pdf'))
    build('lite', 'DipStick Lite 使用说明书', '2.8 英寸 NanoVNA-H 简体中文版', 'Lite 0.16 中文版 · 中文手册 1.0 · 2026-12-12',
          os.path.join(IMG, 'lite_01_menu.png'), lite_blocks(),
          os.path.join(OUT, 'DipStick-Lite-User-Manual-zh_CN.pdf'))
