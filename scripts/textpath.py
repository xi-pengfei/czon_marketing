"""把文字转成 SVG 路径（依赖 fontTools，字体需为 OFL 等允许嵌入的开源字体）。

用法：
    tp = TextPath("Manrope.ttf", weight=700)
    d, width = tp.path("czon", size=120, x=0, baseline=100, tracking=0)
"""
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer


class TextPath:
    def __init__(self, font_file, weight=None):
        font = TTFont(font_file)
        if weight is not None and "fvar" in font:
            font = instancer.instantiateVariableFont(font, {"wght": weight})
        self.font = font
        self.gs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.upm = font["head"].unitsPerEm
        os2 = font["OS/2"]
        self.cap = getattr(os2, "sCapHeight", 0) or self.upm * 0.7
        self.xh = getattr(os2, "sxHeight", 0) or self.upm * 0.5

    def width(self, text, size, tracking=0.0):
        k = size / self.upm
        w = 0.0
        for i, ch in enumerate(text):
            g = self.cmap.get(ord(ch))
            if g is None:
                continue
            w += self.gs[g].width * k
            if i < len(text) - 1:
                w += tracking * size
        return w

    def path(self, text, size, x=0.0, baseline=0.0, tracking=0.0):
        """返回 (路径 d, 宽度)。tracking 以字号为单位，如 0.05 = 5%。"""
        k = size / self.upm
        pen = SVGPathPen(self.gs)
        cur = x
        for i, ch in enumerate(text):
            g = self.cmap.get(ord(ch))
            if g is None:
                continue
            tpen = TransformPen(pen, (k, 0, 0, -k, cur, baseline))
            self.gs[g].draw(tpen)
            cur += self.gs[g].width * k
            if i < len(text) - 1:
                cur += tracking * size
        return pen.getCommands(), cur - x
