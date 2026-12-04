#!/usr/bin/env python3
"""The Day in World News: Thursday 3 December 2026 -- one front page.

Draws a 1024x1024 newspaper front page summing up 3 December 2026 in
46 verified stories, using only the Python standard library. No network,
no external files, deterministic: two runs write byte-identical PNGs.
"""
import os
import struct
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- font 5x7
# Each glyph is 7 rows of 5 pixels, '#' = ink. Written by hand for this
# entry; lowercase letters sit on rows 2..6 with descenders where needed.
FONT = {}
def _g(ch, rows):
    FONT[ch] = rows

_g('A', ("###..", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"))
_g('B', ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."))
_g('C', (".####", "#....", "#....", "#....", "#....", "#....", ".####"))
_g('D', ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."))
_g('E', ("#####", "#....", "#....", "####.", "#....", "#....", "#####"))
_g('F', ("#####", "#....", "#....", "####.", "#....", "#....", "#...."))
_g('G', (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."))
_g('H', ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"))
_g('I', ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"))
_g('J', ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."))
_g('K', ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"))
_g('L', ("#....", "#....", "#....", "#....", "#....", "#....", "#####"))
_g('M', ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"))
_g('N', ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"))
_g('O', (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."))
_g('P', ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."))
_g('Q', (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"))
_g('R', ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"))
_g('S', (".####", "#....", "#....", ".###.", "....#", "....#", "####."))
_g('T', ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."))
_g('U', ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."))
_g('V', ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."))
_g('W', ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"))
_g('X', ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"))
_g('Y', ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."))
_g('Z', ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"))
_g('a', (".....", ".....", ".###.", "....#", ".####", "#...#", ".###."))
_g('b', ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."))
_g('c', (".....", ".....", ".###.", "#....", "#....", "#....", ".###."))
_g('d', ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".###."))
_g('e', (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."))
_g('f', ("..##.", ".#...", ".#...", "####.", ".#...", ".#...", ".#..."))
_g('g', (".....", ".....", ".####", "#...#", "#...#", ".####", "....#",))
_g('h', ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"))
_g('i', (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."))
_g('j', (".....", "...#.", ".....", "..##.", "...#.", "...#.", "...#.",))
_g('k', ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."))
_g('l', (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."))
_g('m', (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"))
_g('n', (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"))
_g('o', (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."))
_g('p', (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."))
_g('q', (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"))
_g('r', (".....", ".....", "#.#..", "##.#.", "#....", "#....", "#...."))
_g('s', (".....", ".....", ".####", "#....", ".###.", "....#", "####."))
_g('t', (".....", ".#...", "####.", ".#...", ".#...", ".#...", "..##."))
_g('u', (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"))
_g('v', (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."))
_g('w', (".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."))
_g('x', (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"))
_g('y', (".....", ".....", "#...#", "#...#", ".####", "....#", ".###."))
_g('z', (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"))
_g('0', (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."))
_g('1', ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."))
_g('2', (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"))
_g('3', ("####.", "....#", "....#", ".###.", "....#", "....#", "####."))
_g('4', ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."))
_g('5', ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."))
_g('6', (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."))
_g('7', ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."))
_g('8', (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."))
_g('9', (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."))
_g(' ', (".....", ".....", ".....", ".....", ".....", ".....", "....."))
_g('.', (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."))
_g(',', (".....", ".....", ".....", ".....", ".....", ".##..", ".#..."))
_g(';', (".....", ".##..", ".....", ".....", ".##..", ".##..", ".#..."))
_g(':', (".....", ".##..", ".....", ".....", ".##..", ".##..", "....."))
_g('!', ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."))
_g('?', (".###.", "#...#", "#...#", "....#", "..#..", ".....", "..#.."))
_g("'", ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."))
_g('"', (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."))
_g('-', (".....", ".....", ".....", ".###.", ".....", ".....", "....."))
_g('(', ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."))
_g(')', (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."))
_g('/', ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."))
_g('%', ("#...#", "#..#.", "..#..", ".#...", "#..#.", "#..#.", "#...#"))
_g('&', (".##..", "#..#.", "#..#.", ".#.#.", "#..#.", "#..#.", ".##.#"))
_g('$', ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."))
_g('+', (".....", "..#..", "..#..", ".###.", "..#..", ".....", "....."))
_g('=', (".....", ".....", ".###.", ".....", ".###.", ".....", "....."))
_g('*', (".....", ".#.#.", ".###.", "#####", ".###.", ".#.#.", "....."))
_g('#', (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."))
_g('@', (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."))
_g('_', (".....", ".....", ".....", ".....", ".....", ".....", "#####"))
_g('°', (".##..", "#..#.", ".##..", ".....", ".....", ".....", "....."))
_g('·', (".....", ".....", ".....", ".##..", ".##..", ".....", "....."))
_g('~', (".....", ".....", ".##.#", "#.##.", ".....", ".....", "....."))
_g('<', ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."))
_g('>', (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."))
_g('[', (".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."))
_g(']', (".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."))
_g('{', ("...##", "..#..", "..#..", ".##..", "..#..", "..#..", "...##"))
_g('}', ("##...", "..#..", "..#..", ".##..", "..#..", "..#..", "##..."))
_g('\\', ("#....", ".#...", "..#..", "...#.", "....#", ".....", "....."))
_g('|', ("..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."))
_g('¡', ("..#..", ".....", "..#..", "..#..", "..#..", "..#..", ".###."))
_g('¿', ("..#..", ".....", "..#..", "...#.", "#...#", "#...#", ".##.."))
# Normalise curly punctuation to the ASCII glyphs we have.
NORMALISE = {
    '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
    '\u2013': '-', '\u2014': '-', '\u2026': '...', '\u00a0': ' ',
    '\u00e9': 'e', '\u00e8': 'e', '\u00ed': 'i', '\u00e1': 'a',
    '\u00f3': 'o', '\u00fa': 'u', '\u00f1': 'n', '\u00fc': 'u',
    '\u00e5': 'a', '\u00f8': 'o', '\u00e4': 'a', '\u00f6': 'o',
    '\u00fc': 'u', '\u20ac': 'E',
}

# ---------------------------------------------------------------- canvas
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
RED = (179, 38, 30)
TEAL = (14, 107, 107)
GOLD = (176, 124, 0)
GREY = (107, 107, 107)
RULE = (201, 194, 178)
LIGHT = (232, 227, 214)
SKY = (176, 208, 224)
SEA = (32, 96, 120)
SAND = (224, 200, 150)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def rect(self, x, y, w, h, col):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        r, g, b = col
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i] = r
                self.px[i + 1] = g
                self.px[i + 2] = b

    def hline(self, x, y, w, col, thick=1):
        self.rect(x, y, w, thick, col)

    def vline(self, x, y, h, col, thick=1):
        self.rect(x, y, thick, h, col)

    def circle(self, cx, cy, r, col):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    if 0 <= xx < self.w and 0 <= yy < self.h:
                        i = (yy * self.w + xx) * 3
                        self.px[i:i + 3] = bytes(col)

    def line(self, x0, y0, x1, y1, col, thick=1):
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        for s in range(steps + 1):
            x = x0 + dx * s // steps
            y = y0 + dy * s // steps
            self.rect(x, y, thick, thick, col)


def _char_w(scale):
    return 5 * scale + (1 if scale <= 3 else 2)


def text_w(s, scale):
    s = ''.join(NORMALISE.get(c, c) for c in s)
    return len(s) * _char_w(scale) - (1 if scale <= 3 else 2)


def draw_text(cv, x, y, s, scale, col, bold=False):
    """Draw text at top-left (x, y). Returns width drawn."""
    s = ''.join(NORMALISE.get(c, c) for c in s)
    cx = x
    for ch in s:
        glyph = FONT.get(ch)
        if glyph is None:
            glyph = FONT[' ']
        for row in range(7):
            bits = glyph[row]
            for cidx in range(5):
                if bits[cidx] == '#':
                    px = cx + cidx * scale
                    py = y + row * scale
                    cv.rect(px, py, scale, scale, col)
                    if bold:
                        cv.rect(px + 1, py, scale, scale, col)
        cx += _char_w(scale)
    return cx - x - (1 if scale <= 3 else 2)


def draw_centred(cv, cx, y, s, scale, col, bold=False):
    w = text_w(s, scale)
    draw_text(cv, cx - w // 2, y, s, scale, col, bold)
    return w


def wrap_text(s, max_w, scale):
    """Greedy word wrap; returns list of lines that fit max_w pixels."""
    words = s.split(' ')
    lines = []
    cur = ''
    for word in words:
        trial = word if not cur else cur + ' ' + word
        if text_w(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_para(cv, x, y, s, max_w, scale, col, bold=False, max_lines=None,
              line_gap=2):
    lines = wrap_text(s, max_w, scale)
    if max_lines is not None:
        lines = lines[:max_lines]
    yy = y
    for ln in lines:
        draw_text(cv, x, yy, ln, scale, col, bold)
        yy += 7 * scale + line_gap
    return yy  # y just below last line


# ---------------------------------------------------------------- PNG writer
def write_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.px[yy * stride:(yy + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(kind, data):
        c = struct.pack('>I', len(data)) + kind + data
        c += struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)
        return c

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)

# ---------------------------------------------------------------- illustrations
def ill_hormuz(cv, x, y, w, h):
    """Flat vector scene: tanker, sea mine, strait, smoke."""
    cv.rect(x, y, w, h, SKY)
    cv.rect(x, y + 58, w, h - 58, SEA)
    # sun
    cv.circle(x + w - 34, y + 22, 14, (240, 196, 90))
    # distant shore
    cv.rect(x, y + 54, w, 6, (150, 158, 140))
    cv.rect(x + 18, y + 44, 26, 10, (150, 158, 140))
    # smoke plume from the bow
    cv.circle(x + 44, y + 18, 8, (90, 90, 90))
    cv.circle(x + 56, y + 11, 9, (120, 120, 120))
    cv.circle(x + 70, y + 7, 7, (150, 150, 150))
    # tanker hull
    cv.rect(x + 22, y + 44, w - 90, 26, (44, 44, 52))
    cv.rect(x + 22, y + 44, w - 90, 5, (179, 38, 30))
    # containers
    cv.rect(x + 34, y + 26, 34, 18, (206, 84, 44))
    cv.rect(x + 72, y + 26, 34, 18, (46, 110, 96))
    cv.rect(x + 110, y + 26, 34, 18, (206, 84, 44))
    # bridge tower
    cv.rect(x + w - 78, y + 22, 22, 22, (240, 240, 235))
    cv.rect(x + w - 78, y + 22, 22, 5, NAVY)
    # sea mine: spiked black circle in the water
    mx, my = x + w - 52, y + 72
    cv.circle(mx, my, 10, (20, 20, 20))
    for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12),
                   (-8, -8), (8, -8), (-8, 8), (8, 8)):
        cv.line(mx, my, mx + dx, my + dy, (20, 20, 20), 2)
    # wave lines
    cv.hline(x + 8, y + 78, 60, (120, 170, 190), 2)
    cv.hline(x + w - 120, y + 64, 50, (120, 170, 190), 2)


def ill_kyiv(cv, x, y, w, h):
    """Flat vector scene: Kyiv skyline, mall, fire and smoke."""
    cv.rect(x, y, w, h, (216, 196, 168))
    cv.circle(x + w - 36, y + 20, 12, (240, 210, 120))
    # skyline blocks, ground at y+80
    cv.rect(x + 8, y + 18, 40, 62, (90, 96, 110))
    cv.rect(x + 52, y + 8, 34, 72, (70, 76, 92))
    cv.rect(x + 90, y + 28, 44, 52, (110, 116, 128))
    cv.rect(x + 138, y + 14, 30, 66, (70, 76, 92))
    cv.rect(x + 172, y + 24, 42, 56, (90, 96, 110))
    cv.rect(x + 218, y + 6, 30, 74, (70, 76, 92))
    cv.rect(x + 252, y + 20, 40, 60, (110, 116, 128))
    # lit windows
    for wx in (18, 30, 62, 72, 100, 112, 148, 158, 182, 196, 228, 238, 262, 274):
        for wy in (y + 32, y + 48, y + 64):
            cv.rect(x + wx, wy, 5, 6, (240, 210, 120))
    # flames above the mall roof
    cv.rect(x + 150, y + 42, 9, 14, (240, 140, 30))
    cv.rect(x + 164, y + 46, 10, 10, (240, 196, 60))
    cv.rect(x + 182, y + 40, 8, 16, (240, 140, 30))
    # smoke
    cv.circle(x + 168, y + 30, 10, (80, 80, 80))
    cv.circle(x + 186, y + 18, 12, (105, 105, 105))
    cv.circle(x + 206, y + 10, 8, (130, 130, 130))
    # shopping mall block in front
    cv.rect(x + 96, y + 56, 150, 24, (196, 60, 44))
    cv.rect(x + 96, y + 56, 150, 6, (240, 240, 235))
    cv.rect(x + 116, y + 64, 26, 12, (240, 240, 235))
    cv.rect(x + 156, y + 64, 26, 12, (240, 240, 235))
    cv.rect(x + 196, y + 64, 26, 12, (240, 240, 235))
    # ground
    cv.rect(x, y + 80, w, 8, (60, 60, 60))


def ill_bitcoin(cv, x, y, w, h):
    """Flat vector scene: big coin and a crashing red chart."""
    cv.rect(x, y, w, h, (24, 28, 44))
    # faint grid
    for gx in range(x + 16, x + w, 28):
        cv.vline(gx, y + 8, h - 16, (44, 50, 70), 1)
    for gy in range(y + 16, y + h, 28):
        cv.hline(x + 8, gy, w - 16, (44, 50, 70), 1)
    # coin
    cx, cy, r = x + 60, y + 44, 36
    cv.circle(cx, cy, r, (240, 176, 40))
    cv.circle(cx, cy, r - 6, (214, 148, 20))
    draw_text(cv, cx - 12, cy - 18, "B", 3, (24, 28, 44), bold=True)
    # crashing chart line
    pts = [(x + 112, y + 16), (x + 144, y + 26), (x + 176, y + 22),
           (x + 208, y + 40), (x + 240, y + 36), (x + 272, y + 58),
           (x + 296, y + 72)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        cv.line(ax, ay, bx, by, (232, 64, 48), 3)
    # arrow head at the end
    ex, ey = pts[-1]
    cv.line(ex, ey, ex - 12, ey - 2, (232, 64, 48), 3)
    cv.line(ex, ey, ex - 2, ey - 12, (232, 64, 48), 3)
    # "-11%" label
    draw_text(cv, x + 112, y + 66, "-11%", 3, (232, 64, 48), bold=True)


# ---------------------------------------------------------------- stories
# Every story below happened, or was first reported, on Thursday 3 December
# 2026, verified against that day's reporting (Reuters, AP, Al Jazeera,
# BBC, CNBC, WSJ, AFP, UN, CoinDesk, Straits Times, Korea Herald).
HEADLINES = [
    ("MIDDLE EAST · CONFLICT", "Tanker hit by sea mine in Strait of Hormuz",
     "Iran's Guard says a tanker exploded after hitting a mine while leaving "
     "the strait.", ill_hormuz),
    ("EUROPE · WAR", "Russian strikes kill five; Kyiv mall hit",
     "A missile hit a mall roof in Obolon on the third day of daytime "
     "strikes.", ill_kyiv),
    ("MARKETS · CRYPTO", "Bitcoin crashes 11% to a two-year low",
     "Bitcoin fell below $51,000 after the NSA urged a post-quantum shift.",
     ill_bitcoin),
]

SECONDARY = [
    ("Nvidia chief grilled in Senate",
     "Huang believes Nvidia chips are smuggled to China."),
    ("Nobel Peace Prize chair ousted",
     "Frydnes is the first chair in 125 years not to be renewed."),
    ("Eisenkot bid to oust Netanyahu revives",
     "Allies split over a coalition relying on Arab factions."),
    ("Houthi missile debris hits Riyadh tower",
     "Falling debris injures four at an office tower in Riyadh."),
    ("Canada drops its 2030 climate target",
     "Carney concedes the miss; Bill C-39 clears the Commons."),
    ("Drone hits UN guesthouse in Darfur",
     "The UN chief is 'appalled'; staff inside escape unharmed."),
    ("Papua riots kill at least 10",
     "Rights body fears around 40 dead in six regions."),
    ("Denmark, France sign nuclear pact",
     "Frederiksen meets Macron; nuclear pact signed."),
    ("Gaza force ready for 500 troops",
     "Force can take 500 troops in 60 days."),
]

NUMBERS = [
    ("-11%", "Bitcoin's fall on Thursday"),
    ("918", "Drones Russia says it downed"),
    ("$2.6bn", "Crypto liquidations in a day"),
    ("2.0°", "Celsius warming in November — a first"),
]

TIMELINE = [
    ("00:00", "UN guesthouse hit by drone in Nyala, Sudan"),
    ("02:44", "Spotify Wrapped names Bad Bunny top artist again"),
    ("07:00", "Missile hits Kyiv shopping centre in Obolon"),
    ("11:48", "Bitcoin sinks below $53,000, a two-year low"),
    ("19:01", "Bitcoin down 12% as NSA warns on encryption"),
    ("22:16", "Bitcoin ends the day down 11% at $52,263"),
]

BRIEFS = [
    "US cuts off Pakistani bank UBL in UAE",
    "Nvidia chips 'trained Iran satellite AI'",
    "Army review: radars missed Kuwait drone",
    "Russia says 918 drones downed overnight",
    "Ukraine hits Taneco refinery in Tatarstan",
    "Pistorius rebukes Putin — in Russian",
    "Russia summons envoys over 'fake' call",
    "Russia claims UK, France eye Kaliningrad",
    "Russia helps Iran build ICBM parts — WSJ",
    "World passes 2°C warming in November",
    "France poverty hits record 5.6 million",
    "Paraguay arrests ex-first lady Ocampos",
    "Bad Bunny tops Spotify Wrapped again",
    "Google launches Gemini 4 Live",
    "Salesforce AI outlook disappoints",
    "Trump sets school lunch, food rules",
    "Trump: 'very happy' with Hegseth",
    "Haiti reopens main hospital, gradually",
    "Forces retake sites in Carrefour, Haiti",
    "Gonzalez to return to Venezuela",
    "Ethiopia clears Abiy path to president",
    "Cyclone Xavier re-forms in Pacific",
    "Polar Star icebreaker sails for McMurdo",
    "Gaia maps Milky Way: 2.8bn objects",
    "Ford recalls 700,000 SUVs in CO scare",
    "US stocks mixed: Dow up, Nasdaq down",
    "China labs race to distill Gemini AI",
    "UK probes AI cyberattack on pensions",
    "CISA orders patch of file-server flaw",
    "Canada export permits offline after hack",
    "Kyiv opera halts shows after deadly hit",
    "Ukraine brings 12 children home",
    "EU gives 93m euros to Yemen relief",
    "Beirut protests enter third night",
]

N_STORIES = 3 + 9 + len(BRIEFS)  # 46
TITLE = ("The Day in World News: Thursday 3 December 2026 — %d stories, "
         "7 regions, one page" % N_STORIES)

SOURCES = ("Sources: Reuters, AP, Al Jazeera, BBC, CNN, FT, UN, CNBC, WSJ, "
           "AFP. All stories happened or were first reported on Thursday "
           "3 December 2026. Disputed claims are attributed.")


# ---------------------------------------------------------------- layout
def build():
    cv = Canvas(W, H, PAPER)
    # --- masthead
    cv.rect(0, 0, W, 4, NAVY)
    draw_centred(cv, W // 2, 12, "THE WORLD IN ONE PAGE", 2, NAVY, bold=True)
    draw_centred(cv, W // 2, 36, "Thursday 3 December 2026", 4, INK, bold=True)
    draw_centred(cv, W // 2, 70, "%d STORIES · 7 REGIONS · ONE PAGE" % N_STORIES,
                 2, RED, bold=True)
    draw_centred(cv, W // 2, 88,
                 "Every story on this page happened, or was first reported, "
                 "on this day.", 1, GREY)
    cv.hline(12, 102, W - 24, INK, 2)
    y = 110

    # --- 3 illustrated headlines
    col_w, gap = 320, 16
    xs = [12, 12 + col_w + gap, 12 + 2 * (col_w + gap)]
    bottom = y
    for (tag, title, body, ill), x in zip(HEADLINES, xs):
        ill(cv, x, y, col_w, 88)
        ty = y + 96
        draw_text(cv, x, ty, tag, 1, RED, bold=True)
        ty += 14
        ty = draw_para(cv, x, ty, title, col_w, 3, INK, bold=True,
                       max_lines=3, line_gap=1)
        ty = draw_para(cv, x, ty + 4, body, col_w, 2, INK, max_lines=3,
                       line_gap=2)
        bottom = max(bottom, ty)
    y = bottom + 8
    cv.hline(12, y, W - 24, RULE, 1)
    y += 8

    # --- 9 secondary stories: 3 columns x 3 rows
    row_h = 60
    for row in range(3):
        for col in range(3):
            idx = row * 3 + col
            title, body = SECONDARY[idx]
            x = xs[col]
            yy = y + row * row_h
            draw_para(cv, x, yy, title, col_w, 2, INK, bold=True,
                      max_lines=2, line_gap=0)
            draw_para(cv, x, yy + 30, body, col_w, 2, GREY, max_lines=2,
                      line_gap=0)
    y += 3 * row_h + 4
    cv.hline(12, y, W - 24, RULE, 1)
    y += 8

    # --- BY THE NUMBERS
    draw_text(cv, 12, y, "BY THE NUMBERS", 2, NAVY, bold=True)
    y += 18
    cell_w = (W - 24) // 4
    for i, (num, label) in enumerate(NUMBERS):
        x = 12 + i * cell_w
        draw_text(cv, x, y, num, 4, RED, bold=True)
        draw_para(cv, x, y + 30, label, cell_w - 12, 1, GREY, max_lines=1,
                  line_gap=1)
    y += 40
    cv.hline(12, y, W - 24, RULE, 1)
    y += 8

    # --- UTC timeline: 2 rows x 3 columns
    draw_text(cv, 12, y, "THE DAY IN UTC", 2, NAVY, bold=True)
    y += 16
    tl_w = (W - 24) // 3
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            tm, txt = TIMELINE[idx]
            x = 12 + col * tl_w
            yy = y + row * 32
            cv.circle(x + 5, yy + 6, 4, RED)
            draw_text(cv, x + 16, yy, tm, 2, RED, bold=True)
            draw_para(cv, x + 16, yy + 15, txt, tl_w - 20, 1, INK,
                      max_lines=2, line_gap=1)
    y += 2 * 32 + 2
    cv.hline(12, y, W - 24, RULE, 1)
    y += 8

    # --- briefs
    draw_text(cv, 12, y, "ALSO TODAY — %d MORE STORIES" % len(BRIEFS), 2,
              NAVY, bold=True)
    y += 16
    bw = (W - 24) // 2
    row_h = 15
    for i in range(0, len(BRIEFS), 2):
        yy = y + (i // 2) * row_h
        for col in (0, 1):
            if i + col >= len(BRIEFS):
                break
            x = 12 + col * bw
            num = "%d." % (i + col + 1)
            draw_text(cv, x, yy, num, 2, RED, bold=True)
            draw_text(cv, x + text_w(num + " ", 2), yy, BRIEFS[i + col], 2,
                      INK)
    y += (len(BRIEFS) // 2) * row_h + 6
    cv.hline(12, y, W - 24, INK, 2)
    y += 8

    # --- footer
    y = draw_para(cv, 12, y, SOURCES, W - 24, 1, GREY, max_lines=2,
                  line_gap=1)
    draw_centred(cv, W // 2, y + 2, "Date checked: Thursday 3 December 2026.",
                 1, GREY)
    y += 10
    return cv, y


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    cv, used = build()
    if used > H:
        raise SystemExit("layout overflow: used %d of %d px" % (used, H))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    n = write_png(cv, path)
    print("wrote %s (%d bytes), layout used %d/%d px, %d stories"
          % (path, n, used, H, N_STORIES))


if __name__ == "__main__":
    main()
