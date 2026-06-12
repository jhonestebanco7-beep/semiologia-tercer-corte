# -*- coding: utf-8 -*-
"""
Generador de imagenes PNG en Python puro (solo stdlib: zlib, struct).
Incluye primitivas de dibujo y una fuente bitmap 5x7 para etiquetas.
Pensado para diagramas esquematicos didacticos.
"""
import zlib
import struct
import math

# ---------------------------------------------------------------------------
# Fuente bitmap 5x7 (cada glifo = 7 filas de 5 columnas). '#' = pixel encendido
# ---------------------------------------------------------------------------
_FONT = {
    'A': ["01110","10001","10001","11111","10001","10001","10001"],
    'B': ["11110","10001","10001","11110","10001","10001","11110"],
    'C': ["01110","10001","10000","10000","10000","10001","01110"],
    'D': ["11110","10001","10001","10001","10001","10001","11110"],
    'E': ["11111","10000","10000","11110","10000","10000","11111"],
    'F': ["11111","10000","10000","11110","10000","10000","10000"],
    'G': ["01110","10001","10000","10111","10001","10001","01111"],
    'H': ["10001","10001","10001","11111","10001","10001","10001"],
    'I': ["01110","00100","00100","00100","00100","00100","01110"],
    'J': ["00111","00010","00010","00010","00010","10010","01100"],
    'K': ["10001","10010","10100","11000","10100","10010","10001"],
    'L': ["10000","10000","10000","10000","10000","10000","11111"],
    'M': ["10001","11011","10101","10101","10001","10001","10001"],
    'N': ["10001","11001","10101","10011","10001","10001","10001"],
    'O': ["01110","10001","10001","10001","10001","10001","01110"],
    'P': ["11110","10001","10001","11110","10000","10000","10000"],
    'Q': ["01110","10001","10001","10001","10101","10010","01101"],
    'R': ["11110","10001","10001","11110","10100","10010","10001"],
    'S': ["01111","10000","10000","01110","00001","00001","11110"],
    'T': ["11111","00100","00100","00100","00100","00100","00100"],
    'U': ["10001","10001","10001","10001","10001","10001","01110"],
    'V': ["10001","10001","10001","10001","10001","01010","00100"],
    'W': ["10001","10001","10001","10101","10101","11011","10001"],
    'X': ["10001","10001","01010","00100","01010","10001","10001"],
    'Y': ["10001","10001","01010","00100","00100","00100","00100"],
    'Z': ["11111","00001","00010","00100","01000","10000","11111"],
    '0': ["01110","10001","10011","10101","11001","10001","01110"],
    '1': ["00100","01100","00100","00100","00100","00100","01110"],
    '2': ["01110","10001","00001","00010","00100","01000","11111"],
    '3': ["11110","00001","00001","01110","00001","00001","11110"],
    '4': ["00010","00110","01010","10010","11111","00010","00010"],
    '5': ["11111","10000","11110","00001","00001","10001","01110"],
    '6': ["00110","01000","10000","11110","10001","10001","01110"],
    '7': ["11111","00001","00010","00100","01000","01000","01000"],
    '8': ["01110","10001","10001","01110","10001","10001","01110"],
    '9': ["01110","10001","10001","01111","00001","00010","01100"],
    ' ': ["00000","00000","00000","00000","00000","00000","00000"],
    '.': ["00000","00000","00000","00000","00000","00000","00100"],
    ',': ["00000","00000","00000","00000","00000","00100","01000"],
    '-': ["00000","00000","00000","11111","00000","00000","00000"],
    '+': ["00000","00100","00100","11111","00100","00100","00000"],
    ':': ["00000","00100","00000","00000","00000","00100","00000"],
    '/': ["00001","00001","00010","00100","01000","10000","10000"],
    '(': ["00010","00100","01000","01000","01000","00100","00010"],
    ')': ["01000","00100","00010","00010","00010","00100","01000"],
    '?': ["01110","10001","00001","00010","00100","00000","00100"],
    '!': ["00100","00100","00100","00100","00100","00000","00100"],
    "'": ["00100","00100","01000","00000","00000","00000","00000"],
    '"': ["01010","01010","01010","00000","00000","00000","00000"],
    '#': ["01010","01010","11111","01010","11111","01010","01010"],
    '=': ["00000","00000","11111","00000","11111","00000","00000"],
    '*': ["00000","10101","01110","11111","01110","10101","00000"],
}


def _approx(ch):
    u = ch.upper()
    if u in _FONT:
        return u
    return '?'


class Canvas:
    def __init__(self, width, height, bg=(255, 255, 255)):
        self.w = width
        self.h = height
        self.buf = bytearray()
        for _ in range(width * height):
            self.buf.extend(bg)

    # -------------------- primitivas base --------------------
    def px(self, x, y, color):
        x = int(round(x)); y = int(round(y))
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i] = color[0]; self.buf[i + 1] = color[1]; self.buf[i + 2] = color[2]

    def disk(self, cx, cy, r, color):
        r2 = r * r
        for yy in range(int(cy - r), int(cy + r) + 1):
            for xx in range(int(cx - r), int(cx + r) + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r2:
                    self.px(xx, yy, color)

    def line(self, x0, y0, x1, y1, color, w=1):
        x0 = int(round(x0)); y0 = int(round(y0)); x1 = int(round(x1)); y1 = int(round(y1))
        dx = abs(x1 - x0); dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        rad = max(0, (w - 1) / 2.0)
        while True:
            if rad <= 0:
                self.px(x0, y0, color)
            else:
                self.disk(x0, y0, rad, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def rect(self, x0, y0, x1, y1, color, w=1, fill=None):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
        if fill is not None:
            for yy in range(int(y0), int(y1) + 1):
                for xx in range(int(x0), int(x1) + 1):
                    self.px(xx, yy, fill)
        self.line(x0, y0, x1, y0, color, w)
        self.line(x0, y1, x1, y1, color, w)
        self.line(x0, y0, x0, y1, color, w)
        self.line(x1, y0, x1, y1, color, w)

    def round_rect(self, x0, y0, x1, y1, color, w=1, fill=None, r=10):
        # relleno simple sin esquinas perfectas (suficiente para cajas)
        if fill is not None:
            for yy in range(int(y0), int(y1) + 1):
                for xx in range(int(x0), int(x1) + 1):
                    self.px(xx, yy, fill)
        self.line(x0 + r, y0, x1 - r, y0, color, w)
        self.line(x0 + r, y1, x1 - r, y1, color, w)
        self.line(x0, y0 + r, x0, y1 - r, color, w)
        self.line(x1, y0 + r, x1, y1 - r, color, w)
        self._arc(x0 + r, y0 + r, r, 180, 270, color, w)
        self._arc(x1 - r, y0 + r, r, 270, 360, color, w)
        self._arc(x0 + r, y1 - r, r, 90, 180, color, w)
        self._arc(x1 - r, y1 - r, r, 0, 90, color, w)

    def _arc(self, cx, cy, r, a0, a1, color, w=1):
        steps = max(8, int(r))
        prev = None
        for i in range(steps + 1):
            ang = math.radians(a0 + (a1 - a0) * i / steps)
            x = cx + r * math.cos(ang); y = cy + r * math.sin(ang)
            if prev:
                self.line(prev[0], prev[1], x, y, color, w)
            prev = (x, y)

    def circle(self, cx, cy, r, color, w=1, fill=None):
        if fill is not None:
            self.disk(cx, cy, r, fill)
        self._arc(cx, cy, r, 0, 360, color, w)

    def ellipse(self, cx, cy, rx, ry, color, w=1, fill=None):
        steps = max(16, int((rx + ry)))
        pts = []
        for i in range(steps + 1):
            ang = math.radians(360 * i / steps)
            pts.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))
        if fill is not None:
            ys = [p[1] for p in pts]
            for yy in range(int(min(ys)), int(max(ys)) + 1):
                xs = []
                for j in range(len(pts) - 1):
                    (xa, ya), (xb, yb) = pts[j], pts[j + 1]
                    if (ya <= yy < yb) or (yb <= yy < ya):
                        t = (yy - ya) / (yb - ya)
                        xs.append(xa + t * (xb - xa))
                xs.sort()
                for k in range(0, len(xs) - 1, 2):
                    for xx in range(int(xs[k]), int(xs[k + 1]) + 1):
                        self.px(xx, yy, fill)
        prev = None
        for p in pts:
            if prev:
                self.line(prev[0], prev[1], p[0], p[1], color, w)
            prev = p

    def arrow(self, x0, y0, x1, y1, color, w=2, head=9):
        self.line(x0, y0, x1, y1, color, w)
        ang = math.atan2(y1 - y0, x1 - x0)
        for da in (math.radians(150), math.radians(-150)):
            hx = x1 + head * math.cos(ang + da)
            hy = y1 + head * math.sin(ang + da)
            self.line(x1, y1, hx, hy, color, w)

    def filled_poly(self, pts, fill):
        ys = [p[1] for p in pts]
        for yy in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            n = len(pts)
            for j in range(n):
                (xa, ya) = pts[j]; (xb, yb) = pts[(j + 1) % n]
                if (ya <= yy < yb) or (yb <= yy < ya):
                    t = (yy - ya) / (yb - ya)
                    xs.append(xa + t * (xb - xa))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for xx in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.px(xx, yy, fill)

    # -------------------- texto --------------------
    def text(self, x, y, s, color=(20, 20, 20), scale=2, spacing=1):
        """Dibuja texto. (x,y) esquina superior izquierda."""
        cx = x
        for ch in s:
            glyph = _FONT[_approx(ch)]
            for ry, row in enumerate(glyph):
                for rxc, bit in enumerate(row):
                    if bit == '1':
                        for sy in range(scale):
                            for sx in range(scale):
                                self.px(cx + rxc * scale + sx, y + ry * scale + sy, color)
            cx += (5 + spacing) * scale
        return cx  # x final

    def text_w(self, s, scale=2, spacing=1):
        return len(s) * (5 + spacing) * scale

    def text_center(self, cx, y, s, color=(20, 20, 20), scale=2, spacing=1):
        w = self.text_w(s, scale, spacing)
        self.text(int(cx - w / 2), y, s, color, scale, spacing)

    # -------------------- export PNG --------------------
    def save(self, path):
        def chunk(typ, data):
            return (struct.pack(">I", len(data)) + typ + data +
                    struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff))
        sig = b'\x89PNG\r\n\x1a\n'
        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        raw = bytearray()
        stride = self.w * 3
        for yrow in range(self.h):
            raw.append(0)
            raw.extend(self.buf[yrow * stride:(yrow + 1) * stride])
        idat = zlib.compress(bytes(raw), 9)
        with open(path, 'wb') as f:
            f.write(sig)
            f.write(chunk(b'IHDR', ihdr))
            f.write(chunk(b'IDAT', idat))
            f.write(chunk(b'IEND', b''))


if __name__ == "__main__":
    c = Canvas(300, 120)
    c.rect(2, 2, 297, 117, (0, 0, 0), 1)
    c.text(20, 20, "PRUEBA 123", (30, 80, 160), scale=3)
    c.arrow(20, 70, 250, 70, (200, 40, 40), 3)
    c.circle(270, 80, 18, (40, 120, 60), 2, fill=(200, 240, 210))
    c.save("_test.png")
    print("PNG de prueba generado")
