"""Renderizador de artes do @1homemdeverdade_ (feed 4:5, story 9:16, carrossel)."""
import os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FD = os.path.join(os.path.dirname(__file__), "fonts")
GOLD = (201, 162, 39)
WHITE = (240, 236, 228)
MUTED = (160, 152, 138)
HANDLE = "@1homemdeverdade_"
FEAT = ["lnum"]


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

PF_B = lambda s: font("playfair-display-latin-700-normal.woff", s)
PF_I = lambda s: font("playfair-display-latin-400-italic.woff", s)
IN_6 = lambda s: font("inter-latin-600-normal.woff", s)
IN_4 = lambda s: font("inter-latin-400-normal.woff", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
MONO = lambda s: font("DejaVuSerif-Bold.ttf", s)


def background(w, h, seed=1, cy=0.45):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w]
    cx, cyp = w / 2, h * cy
    d = np.sqrt((x - cx) ** 2 + (y - cyp) ** 2) / np.sqrt(cx ** 2 + cyp ** 2)
    v = 34 * np.clip(1 - d, 0, 1) ** 1.6 + 6
    n = rng.integers(-5, 6, size=(h, w))
    arr = np.stack([v + 2 + n, v + 1 + n, v + n], axis=-1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")


def norm(w):
    return re.sub(r"[^\wÀ-ú]", "", w).lower()


def wrap(d, words, f, maxw):
    lines, cur = [], []
    for w in words:
        if cur and d.textlength(" ".join(cur + [w]), font=f, features=FEAT) > maxw:
            lines.append(cur); cur = []
        cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def draw_phrase(d, text, highlight, W, top, maxw, size, max_lines, fontf=PF_B, center=True):
    """Desenha frase com destaque dourado; devolve y final. Reduz a fonte se precisar."""
    words = text.split()
    hw = [norm(h) for h in (highlight or "").split()]
    nw = [norm(w) for w in words]
    marked = set()
    if len(hw) > 1:  # expressão: destaca só a sequência exata (última ocorrência)
        for i in range(len(nw) - len(hw), -1, -1):
            if nw[i:i + len(hw)] == hw:
                marked = set(range(i, i + len(hw))); break
    if not marked and hw:
        marked = {i for i, w in enumerate(nw) if w in set(hw)}
    while True:
        f = fontf(size)
        lines = wrap(d, words, f, maxw)
        if len(lines) <= max_lines or size < 40:
            break
        size -= 4
    lh = int(size * 1.36)
    y = top
    k = 0
    for line in lines:
        lw = d.textlength(" ".join(line), font=f, features=FEAT)
        x = (W - lw) / 2 if center else (W - maxw) / 2
        for w in line:
            col = GOLD if k in marked else WHITE
            k += 1
            d.text((x, y), w, font=f, fill=col, features=FEAT)
            x += d.textlength(w + " ", font=f, features=FEAT)
        y += lh
    return y, len(lines) * lh


def block_height(d, text, W, maxw, size, max_lines, fontf=PF_B):
    words = text.split()
    while True:
        f = fontf(size)
        lines = wrap(d, words, f, maxw)
        if len(lines) <= max_lines or size < 40:
            break
        size -= 4
    return len(lines) * int(size * 1.36), size


def watermark(img, y, size=26, alpha=150):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    f = SANS(size)
    w = ld.textlength(HANDLE, font=f)
    ld.text(((img.width - w) / 2, y), HANDLE, font=f, fill=(*WHITE, alpha))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def spaced(d, text, f, y, W, fill, sp):
    widths = [d.textlength(c, font=f) for c in text]
    x = (W - (sum(widths) + sp * (len(text) - 1))) / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + sp


def size_for(fmt):
    return (1080, 1920) if fmt == "story" else (1080, 1350)


def phrase_card(text, highlight, out, fmt="feed", seed=1, author=None):
    W, H = size_for(fmt)
    img = background(W, H, seed)
    d = ImageDraw.Draw(img)
    maxw = W - 200
    base = 74 if fmt == "feed" else 78
    fontf = PF_B
    bh, used = block_height(d, text, W, maxw, base, 6, fontf)
    extra = 90 if author else 0
    total = bh + extra + 70
    top = (H - total) / 2 - 10
    d.line([(W / 2 - 40, top - 70), (W / 2 + 40, top - 70)], fill=GOLD, width=3)
    y, _ = draw_phrase(d, text, highlight, W, top, maxw, used, 6, fontf)
    if author:
        spaced(d, f"— {author.upper()} —", IN_6(26), y + 28, W, GOLD, 4)
        y += 90
    img = watermark(img, y + 36)
    img.save(out, "JPEG", quality=92)


def carousel_cover(title, subtitle, out, seed=1):
    W, H = 1080, 1350
    img = background(W, H, seed, cy=0.4)
    d = ImageDraw.Draw(img)
    spaced(d, "ARRASTE PARA O LADO", IN_6(22), 140, W, GOLD, 4)
    ay = 190
    d.line([(W / 2 - 30, ay), (W / 2 + 30, ay)], fill=GOLD, width=3)
    d.polygon([(W / 2 + 30, ay - 9), (W / 2 + 44, ay), (W / 2 + 30, ay + 9)], fill=GOLD)
    bh, used = block_height(d, title, W, W - 180, 92, 5)
    top = (H - bh) / 2 - 60
    y, _ = draw_phrase(d, title, "", W, top, W - 180, used, 5)
    d.line([(W / 2 - 40, y + 20), (W / 2 + 40, y + 20)], fill=GOLD, width=3)
    f = PF_I(40)
    sw = d.textlength(subtitle, font=f, features=FEAT)
    d.text(((W - sw) / 2, y + 50), subtitle, font=f, fill=GOLD, features=FEAT)
    img = watermark(img, y + 130)
    img.save(out, "JPEG", quality=92)


def carousel_item(n, total, text, out, seed=1):
    W, H = 1080, 1350
    img = background(W, H, seed)
    d = ImageDraw.Draw(img)
    num = f"{n:02d}"
    fnum = PF_B(150)
    nw = d.textlength(num, font=fnum, features=FEAT)
    maxw = W - 200
    bh, used = block_height(d, text, W, maxw, 62, 7)
    top = (H - (bh + 220)) / 2
    d.text(((W - nw) / 2, top - 20), num, font=fnum, fill=GOLD, features=FEAT)
    y, _ = draw_phrase(d, text, "", W, top + 210, maxw, used, 7)
    img = watermark(img, y + 36)
    d = ImageDraw.Draw(img)
    spaced(d, f"{n}/{total}", IN_6(20), H - 80, W, MUTED, 3)
    img.save(out, "JPEG", quality=92)


def cta_slide(out, seed=1):
    W, H = 1080, 1350
    img = background(W, H, seed, cy=0.35)
    d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, 330, 105
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=4)
    f = MONO(100)
    t1 = d.textlength("1", font=f); tw = d.textlength("1H", font=f)
    bb = d.textbbox((0, 0), "1H", font=f)
    yy = cy - (bb[1] + bb[3]) / 2
    d.text((cx - tw / 2, yy), "1", font=f, fill=GOLD)
    d.text((cx - tw / 2 + t1, yy), "H", font=f, fill=WHITE)
    y, _ = draw_phrase(d, "Isso é só o começo.", "começo", W, 520, W - 200, 76, 2)
    f2 = IN_4(36)
    lines = ["O Protocolo 1 Homem de Verdade tem", "30 dias de ações práticas como essas,", "um capítulo e uma ação por dia."]
    y += 30
    for ln in lines:
        lw = d.textlength(ln, font=f2, features=FEAT)
        d.text(((W - lw) / 2, y), ln, font=f2, fill=(215, 208, 195), features=FEAT)
        y += 54
    # botão
    bw, bhh = 620, 96
    bx, by = (W - bw) / 2, y + 50
    d.rounded_rectangle([bx, by, bx + bw, by + bhh], radius=14, fill=GOLD)
    fb = IN_6(34)
    txt = "LINK NA BIO"
    tw = d.textlength(txt, font=fb)
    d.text(((W - tw) / 2 - 1, by + 27), txt, font=fb, fill=(20, 18, 14))
    img = watermark(img, by + bhh + 50, size=30, alpha=190)
    img.save(out, "JPEG", quality=92)


def story_promo(text, highlight, out, seed=1):
    W, H = 1080, 1920
    img = background(W, H, seed, cy=0.42)
    d = ImageDraw.Draw(img)
    spaced(d, "PROTOCOLO 1 HOMEM DE VERDADE", IN_6(26), 300, W, GOLD, 5)
    bh, used = block_height(d, text, W, W - 200, 82, 6)
    top = (H - bh) / 2 - 120
    d.line([(W / 2 - 40, top - 70), (W / 2 + 40, top - 70)], fill=GOLD, width=3)
    y, _ = draw_phrase(d, text, highlight, W, top, W - 200, used, 6)
    bw, bhh = 640, 104
    bx, by = (W - bw) / 2, y + 90
    d.rounded_rectangle([bx, by, bx + bw, by + bhh], radius=16, fill=GOLD)
    fb = IN_6(34)
    t = "30 DIAS · LINK NA BIO"
    tw = d.textlength(t, font=fb)
    d.text(((W - tw) / 2, by + 32), t, font=fb, fill=(20, 18, 14))
    img = watermark(img, by + bhh + 50, size=30, alpha=180)
    img.save(out, "JPEG", quality=92)


def reel_cover(out, seed=3):
    """Capa dos Reels: só o logotipo 1H (sem prévia da frase). 1080x1920, conteúdo dentro da área 4:5 central."""
    W, H = 1080, 1920
    img = background(W, H, seed, cy=0.5)
    d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, H / 2 - 40, 210
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=7)
    f = MONO(210)
    t1 = d.textlength("1", font=f); tw = d.textlength("1H", font=f)
    bb = d.textbbox((0, 0), "1H", font=f)
    yy = cy - (bb[1] + bb[3]) / 2
    d.text((cx - tw / 2, yy), "1", font=f, fill=GOLD)
    d.text((cx - tw / 2 + t1, yy), "H", font=f, fill=WHITE)
    # título: "Um homem" em dourado + "citou" em branco
    ft = PF_B(96)
    a, b = "Um homem ", "citou"
    wa = d.textlength(a, font=ft, features=FEAT); wb = d.textlength(b, font=ft, features=FEAT)
    ty = cy + r + 60
    d.text((cx - (wa + wb) / 2, ty), a, font=ft, fill=GOLD, features=FEAT)
    d.text((cx - (wa + wb) / 2 + wa, ty), b, font=ft, fill=WHITE, features=FEAT)
    d.line([(cx - 45, ty + 150), (cx + 45, ty + 150)], fill=GOLD, width=4)
    img.save(out, "JPEG", quality=92)
