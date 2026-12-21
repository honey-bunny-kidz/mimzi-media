"""Mimzi season 2 cards: maths (ten frames, adding, taking away, more/fewer, order, length), phonics (letter-sound
cards, letter tiles for blending) and logic (odd one out, patterns, shadows, positions, sorting, what's missing).
Pattern ids (handled by mzlib.Chars):
  ten:N            ten frame with N counters
  add:a:b:obj[:=]  a + b = ?  (":=" shows the answer)
  sub:a:b:obj[:=]  a things, b crossed out, a - b = ?
  cmp:a:b:obj      two groups to compare (more / fewer)
  grid:o1,o2,..[:k]  2-6 pictures (o = "_" for an empty slot); k = index to circle
  pat:i1,i2,..     a row pattern; items are colours (red, blue ...) or icon names; "_" = ?
  sh:obj           black shadow of a picture
  pos:word         ball in / on / under / next to (a box or table)
  ord:o1,o2,o3     1st 2nd 3rd podium
  len:kind         long-short pencils or tall-short trees
  ph:L:sound:w1,w2,w3  letter + its sound + three picture words
  cvc:c,a,t[:pic]  letter tiles for blending; pic = picture shown next to them
  sort:lab1:o,o,o|lab2:o,o,o  two sorting baskets
"""
import math
from PIL import Image, ImageDraw, ImageFont
import art, mzart, mzlib, tts
from art import E, OUT, finish, star_pts
from mzlib import icon, _canvas, _ctext, _bcol, BORDER, COLORS, NUMW, C, rr, poly, shape

FONT = mzart.FONT
WHITE = (255, 255, 255, 255)
DARK = (95, 62, 72, 255)

# ---------------------------------------------------------------- letter sounds for the voice (shown as written in captions)
SOUNDS = {"aa": "æ", "eh": "ɛ", "ih": "ɪ", "oh": "ɑ", "uh": "ʌ", "buh": "bə", "kuh": "kə", "duh": "də", "fff": "fff",
          "guh": "ɡə", "huh": "hə", "juh": "ʤə", "lll": "lll", "mmm": "mmm", "nnn": "nnn", "puh": "pə", "kwuh": "kwə",
          "rrr": "ɹɹɹ", "sss": "sss", "tuh": "tə", "vvv": "vvv", "wuh": "wə", "ks": "ks", "yuh": "jə", "zzz": "zzz"}
for k, v in SOUNDS.items():
    tts.D[k] = v
    tts.D[k.capitalize()] = v
tts.D.update({"igloo": "ˈɪɡlu", "Igloo": "ˈɪɡlu", "yoyo": "jˈOjˌO"})


# ---------------------------------------------------------------- extra icons
_prev_icon = mzlib.icon


def icon2(d, name, cx, cy, s):
    R = 130 * s
    w = max(4, int(8 * s))
    n = name
    if n == "sock":
        poly(d, [(cx - R * 0.3, cy - R * 0.9), (cx + R * 0.25, cy - R * 0.9), (cx + R * 0.25, cy + R * 0.25), (cx + R * 0.85, cy + R * 0.45),
                 (cx + R * 0.85, cy + R * 0.9), (cx - R * 0.2, cy + R * 0.9), (cx - R * 0.3, cy + R * 0.4)], C(255, 130, 170), w)
        for k in range(3):
            d.line([cx - R * 0.28, cy - R * (0.7 - k * 0.15), cx + R * 0.23, cy - R * (0.7 - k * 0.15)], fill=WHITE, width=w)
        E(d, cx + R * 0.55, cy + R * 0.68, R * 0.22, R * 0.18, C(255, 200, 220), w=0)
    elif n == "snake":
        G = C(110, 200, 100)
        pts = [(cx - R * 0.9 + t * R * 1.6, cy + R * 0.3 + math.sin(t * 2 * math.pi) * R * 0.3) for t in [i / 30 for i in range(31)]]
        d.line(pts, fill=OUT, width=int(R * 0.34), joint="curve")
        d.line(pts, fill=G, width=int(R * 0.22), joint="curve")
        E(d, cx + R * 0.72, cy + R * 0.3, R * 0.26, R * 0.2, G, w=w)
        eye(d, cx + R * 0.8, cy + R * 0.24, R * 0.06, "open")
        d.line([cx + R * 0.97, cy + R * 0.33, cx + R * 1.1, cy + R * 0.38], fill=(230, 60, 80, 255), width=max(3, w // 2))
        for t in (0.2, 0.45, 0.7):
            x, y = pts[int(t * 30)]
            E(d, x, y, R * 0.05, R * 0.05, C(255, 230, 120), w=0)
    elif n == "rocket":
        poly(d, [(cx - R * 0.3, cy + R * 0.35), (cx - R * 0.65, cy + R * 0.8), (cx - R * 0.3, cy + R * 0.65)], C(240, 80, 90), w)
        poly(d, [(cx + R * 0.3, cy + R * 0.35), (cx + R * 0.65, cy + R * 0.8), (cx + R * 0.3, cy + R * 0.65)], C(240, 80, 90), w)
        poly(d, [(cx - R * 0.15, cy + R * 0.7), (cx + R * 0.15, cy + R * 0.7), (cx, cy + R * 1.05)], C(255, 180, 50), max(3, w // 2))
        E(d, cx, cy, R * 0.32, R * 0.75, C(235, 240, 250), w=w)
        poly(d, [(cx - R * 0.27, cy - R * 0.45), (cx + R * 0.27, cy - R * 0.45), (cx, cy - R * 0.98)], C(240, 80, 90), w)
        E(d, cx, cy - R * 0.1, R * 0.15, R * 0.15, C(120, 190, 250), w=w)
    elif n == "igloo":
        d.chord([cx - R * 0.95, cy - R * 0.8, cx + R * 0.95, cy + R * 1.0], 180, 360, fill=C(230, 245, 255), outline=OUT, width=w)
        d.line([cx - R * 0.95, cy + R * 0.1, cx + R * 0.95, cy + R * 0.1], fill=OUT, width=w)
        for k in range(3):
            y = cy - R * 0.55 + k * R * 0.22
            d.line([cx - R * 0.8 + k * 0.05 * R, y + R * 0.1, cx + R * 0.8 - k * 0.05 * R, y + R * 0.1], fill=C(170, 200, 230), width=max(3, w // 2))
        d.chord([cx - R * 0.3, cy - R * 0.25, cx + R * 0.3, cy + R * 0.45], 180, 360, fill=C(80, 110, 160), outline=OUT, width=w)
    elif n == "key":
        E(d, cx - R * 0.5, cy, R * 0.38, R * 0.38, C(255, 205, 70), w=w)
        E(d, cx - R * 0.5, cy, R * 0.14, R * 0.14, WHITE, w=max(3, w // 2))
        rr(d, [cx - R * 0.15, cy - R * 0.1, cx + R * 0.9, cy + R * 0.1], 6, C(255, 205, 70), w)
        for x in (0.5, 0.75):
            d.rectangle([cx + R * x, cy + R * 0.1, cx + R * (x + 0.12), cy + R * 0.35], fill=C(255, 205, 70), outline=OUT, width=max(3, w // 2))
    elif n == "jam":
        rr(d, [cx - R * 0.55, cy - R * 0.4, cx + R * 0.55, cy + R * 0.85], 24, C(220, 50, 80), w)
        rr(d, [cx - R * 0.62, cy - R * 0.7, cx + R * 0.62, cy - R * 0.38], 10, C(255, 230, 200), w)
        rr(d, [cx - R * 0.35, cy + R * 0.05, cx + R * 0.35, cy + R * 0.45], 8, WHITE, max(3, w // 2))
        poly(d, star_pts(cx, cy + R * 0.25, R * 0.12), C(255, 120, 160), 0)
    elif n == "vase":
        poly(d, [(cx - R * 0.25, cy - R * 0.3), (cx + R * 0.25, cy - R * 0.3), (cx + R * 0.5, cy + R * 0.4), (cx + R * 0.3, cy + R * 0.9),
                 (cx - R * 0.3, cy + R * 0.9), (cx - R * 0.5, cy + R * 0.4)], C(110, 170, 240), w)
        for (dx, col) in ((-0.3, C(255, 120, 160)), (0, C(255, 210, 70)), (0.3, C(255, 150, 60))):
            d.line([cx + dx * R * 0.3, cy - R * 0.3, cx + dx * R, cy - R * 0.75], fill=C(90, 160, 80), width=max(3, w // 2))
            E(d, cx + dx * R, cy - R * 0.82, R * 0.16, R * 0.16, col, w=max(3, w // 2))
    elif n == "box":
        icon(d, "box_closed", cx, cy, s)
    elif n == "goat":
        icon(d, "sheep", cx, cy, s)
    elif n == "bun":
        E(d, cx, cy + R * 0.1, R * 0.85, R * 0.6, C(230, 170, 100), w=w)
        for k in range(5):
            E(d, cx - R * 0.45 + k * R * 0.22, cy - R * 0.1 + (k % 2) * R * 0.1, R * 0.04, R * 0.07, C(255, 245, 220), w=0)
    elif n == "cake":
        rr(d, [cx - R * 0.8, cy - R * 0.1, cx + R * 0.8, cy + R * 0.75], 14, C(255, 190, 210), w)
        d.rectangle([cx - R * 0.8, cy + R * 0.2, cx + R * 0.8, cy + R * 0.32], fill=WHITE)
        for k in range(3):
            x = cx - R * 0.4 + k * R * 0.4
            rr(d, [x - R * 0.05, cy - R * 0.45, x + R * 0.05, cy - R * 0.1], 4, C(120, 190, 250), max(3, w // 2))
            E(d, x, cy - R * 0.55, R * 0.06, R * 0.1, C(255, 200, 60), w=0)
    elif n == "house":
        rr(d, [cx - R * 0.7, cy - R * 0.15, cx + R * 0.7, cy + R * 0.9], 8, C(255, 220, 150), w)
        poly(d, [(cx - R * 0.9, cy - R * 0.1), (cx, cy - R * 0.9), (cx + R * 0.9, cy - R * 0.1)], C(230, 90, 90), w)
        rr(d, [cx - R * 0.18, cy + R * 0.35, cx + R * 0.18, cy + R * 0.9], 6, C(150, 100, 70), max(3, w // 2))
        rr(d, [cx + R * 0.3, cy + R * 0.1, cx + R * 0.6, cy + R * 0.4], 4, C(170, 220, 255), max(3, w // 2))
    elif n == "mouse":
        Gy = C(190, 190, 205)
        for side in (-1, 1):
            E(d, cx + side * R * 0.45, cy - R * 0.45, R * 0.3, R * 0.3, Gy, w=w)
            E(d, cx + side * R * 0.45, cy - R * 0.45, R * 0.17, R * 0.17, C(255, 190, 210), w=0)
        E(d, cx, cy + R * 0.05, R * 0.55, R * 0.5, Gy, w=w)
        E(d, cx, cy + R * 0.2, R * 0.08, R * 0.06, C(240, 120, 150), w=0)
        for side in (-1, 1):
            eye(d, cx + side * R * 0.2, cy - R * 0.05, R * 0.08, "open")
    elif n == "boat":
        poly(d, [(cx - R * 0.95, cy + R * 0.3), (cx + R * 0.95, cy + R * 0.3), (cx + R * 0.6, cy + R * 0.75), (cx - R * 0.6, cy + R * 0.75)], C(240, 90, 90), w)
        d.line([cx, cy + R * 0.3, cx, cy - R * 0.9], fill=OUT, width=w)
        poly(d, [(cx + R * 0.05, cy - R * 0.85), (cx + R * 0.7, cy + R * 0.15), (cx + R * 0.05, cy + R * 0.15)], WHITE, w)
    elif n == "dish":
        E(d, cx, cy + R * 0.3, R * 0.95, R * 0.35, WHITE, w=w)
        E(d, cx, cy + R * 0.25, R * 0.6, R * 0.18, C(220, 235, 250), w=0)
    elif n == "red_ball":
        E(d, cx, cy, R * 0.75, R * 0.75, C(235, 60, 70), w=w)
        d.arc([cx - R * 0.5, cy - R * 0.5, cx + R * 0.2, cy + R * 0.2], 180, 270, fill=(255, 255, 255, 170), width=w)
    elif n.startswith("dot_"):  # coloured counter
        col = COLORS.get(n[4:], (150, 150, 150))
        E(d, cx, cy, R * 0.7, R * 0.7, tuple(col) + (255,), w=w)
    else:
        _prev_icon(d, n, cx, cy, s)


eye = art.eye
mzlib.icon = icon2
icon = icon2


# ---------------------------------------------------------------- helpers
def _font(sz):
    return ImageFont.truetype(FONT, int(sz))


def _row(d, items, cx, cy, cell, sc):
    n = len(items)
    for i, it in enumerate(items):
        x = cx + (i - (n - 1) / 2) * cell
        yield i, it, x


def _cell(n, box):
    cols = 1 if n == 1 else 2 if n <= 4 else 3 if n <= 9 else 4
    return min(box[0] / cols, box[1] / math.ceil(n / cols), 190)


def _group(d, obj, n, cx, cy, box, crossed=0, cell=None):
    """Draw n copies of obj inside a box (w,h) centred at cx,cy; the last `crossed` get a red X."""
    cols = 1 if n == 1 else 2 if n <= 4 else 3 if n <= 9 else 4
    rows = math.ceil(n / cols)
    cell = min(cell or 1e9, _cell(n, box))
    sc = cell / 300 * 1.05
    for i in range(n):
        r, c = divmod(i, cols)
        nin = cols if r < rows - 1 else n - cols * (rows - 1)
        x = cx + (c - (nin - 1) / 2) * cell
        y = cy + (r - (rows - 1) / 2) * cell
        icon(d, obj, x, y, sc)
        if i >= n - crossed:
            k = cell * 0.36
            d.line([x - k, y - k, x + k, y + k], fill=(235, 40, 50, 255), width=max(8, int(cell * 0.08)))
            d.line([x - k, y + k, x + k, y - k], fill=(235, 40, 50, 255), width=max(8, int(cell * 0.08)))


def _sym(d, x, y, t, sz, col=DARK):
    f = _font(sz)
    d.text((x - f.getlength(t) / 2, y - sz * 0.62), t, font=f, fill=col, stroke_width=4, stroke_fill=WHITE)


def make_card2(pid, h):
    p = pid.split(":")
    k = p[0]
    W, H = 720, 860
    if k == "ten":
        N = int(p[1])
        col = BORDER[N % 6] + (255,)
        im, d = _canvas(W, H, col)
        _ctext(d, W, 10, str(N), 200, col, 10)
        x0, y0, cs = 85, 330, 108
        for r in range(2):
            for c in range(5):
                bx, by = x0 + c * cs, y0 + r * cs
                d.rectangle([bx, by, bx + cs, by + cs], outline=DARK, width=7, fill=(255, 250, 240, 255))
                if r * 5 + c < N:
                    E(d, bx + cs / 2, by + cs / 2, cs * 0.36, cs * 0.36, (235, 70, 80, 255), w=5)
        _ctext(d, W, 600, NUMW[N] if N < len(NUMW) else str(N), 90, DARK, 0)
    elif k in ("add", "sub", "cmp"):
        a, b, obj = int(p[1]), int(p[2]), p[3]
        show = len(p) > 4 and p[4] == "="
        W = 1300
        im, d = _canvas(W, H, _bcol(k + obj))
        if k == "add":
            c0 = min(_cell(a, (380, 420)), _cell(b, (380, 420)))
            _group(d, obj, a, 290, 330, (380, 420), cell=c0)
            _sym(d, 560, 330, "+", 170)
            _group(d, obj, b, 830, 330, (380, 420), cell=c0)
            _sym(d, 1090, 330, "=", 170)
            if show:
                _sym(d, 1190, 330, str(a + b), 160, (235, 70, 80, 255))
            else:
                _sym(d, 1190, 330, "?", 160, (255, 160, 40, 255))
            eq = f"{a} + {b} = {a + b if show else '?'}"
        elif k == "sub":
            _group(d, obj, a, W / 2 - 5, 330, (900, 420), crossed=b)
            eq = f"{a} − {b} = {a - b if show else '?'}"
        else:
            c0 = min(_cell(a, (480, 480)), _cell(b, (480, 480)))
            _group(d, obj, a, 330, 360, (480, 480), cell=c0)
            _group(d, obj, b, 960, 360, (480, 480), cell=c0)
            d.line([W / 2 - 5, 100, W / 2 - 5, H - 130], fill=(230, 220, 235, 255), width=8)
            eq = None
        if eq:
            _ctext(d, W, 640, eq, 120, DARK, 6)
    elif k == "grid":
        items = p[1].split(",")
        hi = int(p[2]) if len(p) > 2 else -1
        n = len(items)
        W = 1300 if n > 4 else 720
        im, d = _canvas(W, H, _bcol(p[1]))
        cols = 2 if n <= 4 else 3
        rows = math.ceil(n / cols)
        cw, ch = (W - 120) / cols, (H - 150) / rows
        for i, it in enumerate(items):
            r, c = divmod(i, cols)
            x = 60 + cw * (c + 0.5) - 5
            y = 70 + ch * (r + 0.5)
            if it == "_":
                for t in range(0, 360, 20):
                    d.arc([x - ch * 0.38, y - ch * 0.38, x + ch * 0.38, y + ch * 0.38], t, t + 10, fill=(190, 170, 200, 255), width=8)
                _sym(d, x, y, "?", ch * 0.5, (255, 160, 40, 255))
            else:
                icon(d, it, x, y, min(cw, ch) / 300 * 0.95)
            if i == hi:
                d.ellipse([x - ch * 0.46, y - ch * 0.46, x + ch * 0.46, y + ch * 0.46], outline=(235, 40, 60, 255), width=14)
    elif k == "pat":
        items = p[1].split(",")
        W = 1300
        im, d = _canvas(W, H, (120, 170, 250, 255))
        n = len(items)
        cell = min(220, (W - 120) / n)
        for i, it in enumerate(items):
            x = W / 2 - 5 + (i - (n - 1) / 2) * cell
            y = 390
            if it == "_":
                d.rounded_rectangle([x - cell * 0.42, y - cell * 0.42, x + cell * 0.42, y + cell * 0.42], 24, fill=(255, 245, 200, 255), outline=DARK, width=8)
                _sym(d, x, y, "?", cell * 0.6, (255, 160, 40, 255))
            elif it in COLORS:
                E(d, x, y, cell * 0.36, cell * 0.36, tuple(COLORS[it]) + (255,), w=8)
            elif it.startswith("s-"):
                shape(d, it[2:], x, y, cell * 0.38, mzlib.SHAPE_COL.get(it[2:], (255, 150, 190)), 7)
            else:
                icon(d, it, x, y, cell / 300 * 0.95)
    elif k == "sh":
        obj = p[1]
        im, d = _canvas(W, H, (110, 90, 160, 255))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        icon(ImageDraw.Draw(lay), obj, W / 2 - 5, 400, 1.75)
        a = lay.split()[3]
        sil = Image.new("RGBA", (W, H), (55, 40, 80, 255))
        im.paste(sil, (0, 0), a)
        d = ImageDraw.Draw(im)
        _ctext(d, W, 690, "Whose shadow?", 72, DARK, 0)
    elif k == "pos":
        word = p[1]
        im, d = _canvas(W, H, _bcol(word))
        cx = W / 2 - 5
        if word == "in":
            icon(d, "box_open", cx, 460, 1.6)
            icon(d, "red_ball", cx, 330, 0.55)
            icon(d, "box_open", cx, 460, 1.6) if False else None
            d.rectangle([cx - 125, 425, cx + 125, 590], fill=C(230, 180, 120), outline=OUT, width=10)
        else:
            tx = cx if word != "next to" else cx - 80
            d.rounded_rectangle([tx - 190, 320, tx + 190, 360], 10, fill=C(190, 130, 80), outline=OUT, width=8)
            for lx in (tx - 160, tx + 135):
                d.rectangle([lx, 356, lx + 25, 590], fill=C(170, 110, 65), outline=OUT, width=7)
            bx, by = {"on": (cx, 275), "under": (cx, 545), "next to": (cx + 215, 545)}.get(word, (cx, 260))
            icon(d, "red_ball", bx, by, 0.55)
        _ctext(d, W, 680, word, 110, _bcol(word), 8)
    elif k == "ord":
        items = p[1].split(",")
        W = 1300
        im, d = _canvas(W, H, (255, 190, 60, 255))
        spots = [(W / 2 - 5, 470, "1st", (255, 200, 40)), (W / 2 - 360, 560, "2nd", (200, 205, 215)), (W / 2 + 350, 620, "3rd", (225, 150, 90))]
        for (x, top, lab, col), it in zip(spots, items):
            d.rounded_rectangle([x - 150, top, x + 150, 790], 16, fill=col + (255,), outline=DARK, width=8)
            f = _font(80)
            d.text((x - f.getlength(lab) / 2, top + 30), lab, font=f, fill=WHITE, stroke_width=6, stroke_fill=DARK)
            icon(d, it, x, top - 120, 0.85)
    elif k == "len":
        kind = p[1]
        W = 1300
        im, d = _canvas(W, H, (90, 190, 110, 255))
        if kind == "long":
            for (y, L, col, lab) in ((290, 780, (255, 200, 60), "long"), (560, 420, (120, 180, 250), "short")):
                x0 = 150
                d.rectangle([x0, y - 40, x0 + L, y + 40], fill=col + (255,), outline=OUT, width=8)
                d.polygon([(x0 + L, y - 40), (x0 + L + 90, y), (x0 + L, y + 40)], fill=(250, 220, 180, 255), outline=OUT, width=8)
                d.polygon([(x0 + L + 60, y - 13), (x0 + L + 90, y), (x0 + L + 60, y + 13)], fill=OUT)
                d.rectangle([x0 - 50, y - 40, x0, y + 40], fill=(255, 150, 180, 255), outline=OUT, width=8)
                f = _font(70)
                d.text((x0 + L + 120, y - 45), lab, font=f, fill=DARK)
        else:
            for (x, hh, lab) in ((420, 560, "tall"), (880, 250, "short")):
                base = 720
                d.rectangle([x - 22, base - hh * 0.45, x + 22, base], fill=(150, 100, 65, 255), outline=OUT, width=7)
                E(d, x, base - hh * 0.65, 110, hh * 0.38, (110, 195, 100, 255), w=8)
                f = _font(70)
                d.text((x - f.getlength(lab) / 2, base + 5), lab, font=f, fill=DARK)
    elif k == "ph":
        L, snd, words = p[1], p[2], p[3].split(",")
        col = BORDER[ord(L) % 6] + (255,)
        W = 1300
        im, d = _canvas(W, H, col)
        f = _font(260)
        t = L + L.lower()
        d.text((90, 10), t, font=f, fill=col, stroke_width=10, stroke_fill=DARK)
        f2 = _font(130)
        d.text((620, 90), snd, font=f2, fill=DARK)
        n = len(words)
        for i, wd in enumerate(words):
            x = W / 2 - 5 + (i - (n - 1) / 2) * 380
            ic, _, lab0 = wd.partition("=")
            icon(d, ic, x, 500, 0.95)
            f3 = _font(60)
            lab = (lab0 or ic).replace("_", " ").replace("teddy i", "teddy").replace("yoyo", "yo-yo").replace("red ball", "ball")
            d.text((x - f3.getlength(lab) / 2, 680), lab, font=f3, fill=DARK)
    elif k == "cvc":
        letters = p[1].split(",")
        pic = p[2] if len(p) > 2 else None
        W = 1300
        im, d = _canvas(W, H, (255, 150, 60, 255))
        n = len(letters)
        cx0 = 420 if pic else W / 2 - 5
        if n == 1 and not pic:
            l = letters[0]
            col = BORDER[ord(l[0]) % 6] + (255,)
            d.rounded_rectangle([W / 2 - 340, 150, W / 2 + 330, 620], 50, fill=col, outline=DARK, width=12)
            f = _font(420)
            d.text((W / 2 - 5 - f.getlength(l.upper() + l) / 2, 150), l.upper() + l, font=f, fill=WHITE, stroke_width=10, stroke_fill=DARK)
            letters = []
        for i, l in enumerate(letters):
            x = cx0 + (i - (n - 1) / 2) * 230
            col = BORDER[(ord(l[0]) + i) % 6] + (255,)
            d.rounded_rectangle([x - 100, 260, x + 100, 460], 28, fill=col, outline=DARK, width=8)
            f = _font(170)
            d.text((x - f.getlength(l) / 2, 248), l, font=f, fill=WHITE, stroke_width=6, stroke_fill=DARK)
        if pic:
            icon(d, pic, 1050, 360, 1.05)
            _ctext(d, W, 620, "".join(letters), 130, DARK, 6)
    elif k == "sort":
        groups = [g.split(":") for g in pid[5:].split("|")]
        W = 1300
        im, d = _canvas(W, H, (170, 110, 230, 255))
        for gi, (lab, objs) in enumerate(groups):
            cx = 330 + gi * 640
            objs = objs.split(",")
            col = tuple(COLORS.get(lab, (255, 200, 120))) + (255,)
            d.rounded_rectangle([cx - 280, 560, cx + 280, 780], 40, fill=col, outline=DARK, width=8)
            f = _font(80)
            d.text((cx - f.getlength(lab) / 2, 615), lab, font=f, fill=WHITE, stroke_width=6, stroke_fill=DARK)
            for i, o in enumerate(objs):
                x = cx + (i - (len(objs) - 1) / 2) * 180
                icon(d, o, x, 420, 0.55)
    else:
        raise KeyError(pid)
    return finish(im, (int(h * W / H), h))


_prev_missing = mzlib.Chars.__missing__
NEW = ("ten", "add", "sub", "cmp", "grid", "pat", "sh", "pos", "ord", "len", "ph", "cvc", "sort")


def _missing(self, cid):
    k = cid.split(":")[0]
    if k in NEW:
        wide = k not in ("ten", "sh", "pos") and not (k == "grid" and len(cid.split(":")[1].split(",")) <= 4)
        v = dict(fn=lambda eyes="open", m=0, h=600, _p=cid: make_card2(_p, h), kw={}, h=0.62 if wide else 0.66, static=True)
        self[cid] = v
        return v
    return _prev_missing(self, cid)


mzlib.Chars.__missing__ = _missing
