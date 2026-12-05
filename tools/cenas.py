"""Série "Cenas de Honra" (Reels com cenas de filmes) do @1homemdeverdade_.

Capa:  python3 tools/cenas.py capa  "TROIA" "2004" saida.jpg
Reel:  python3 tools/cenas.py reel  entrada.mp4 "TROIA" "2004" saida.mp4
"""
import os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import render as R

W, H = 1080, 1920


def spaced_text(d, text, f, y, fill, track):
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x = (W - total) / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + track


def film_strip(d, x0, y0, x1, y1, color):
    """Moldura de película: faixas com furos em cima e embaixo."""
    d.rectangle([x0, y0, x1, y1], outline=color, width=4)
    band = 46
    d.line([(x0, y0 + band), (x1, y0 + band)], fill=color, width=3)
    d.line([(x0, y1 - band), (x1, y1 - band)], fill=color, width=3)
    hw, hh, gap = 26, 18, 22
    n = int((x1 - x0 - gap) // (hw + gap))
    off = (x1 - x0 - (n * hw + (n - 1) * gap)) / 2
    for i in range(n):
        hx = x0 + off + i * (hw + gap)
        for by in (y0 + (band - hh) / 2, y1 - band + (band - hh) / 2):
            d.rounded_rectangle([hx, by, hx + hw, by + hh], radius=4, outline=color, width=3)


def capa(filme, ano, out, seed=7):
    img = R.background(W, H, seed, cy=0.5)
    d = ImageDraw.Draw(img)
    cx, cy = W / 2, H / 2 - 120
    # película em volta do monograma
    film_strip(d, 150, cy - 250, W - 150, cy + 250, R.GOLD)
    f = R.MONO(190)
    t1 = d.textlength("1", font=f); tw = d.textlength("1H", font=f)
    bb = d.textbbox((0, 0), "1H", font=f)
    yy = cy - (bb[1] + bb[3]) / 2
    d.text((cx - tw / 2, yy), "1", font=f, fill=R.GOLD)
    d.text((cx - tw / 2 + t1, yy), "H", font=f, fill=R.WHITE)
    # título: "Cenas de" branco + "Honra" dourado (inverso do "Um homem citou")
    ft = R.PF_B(104)
    a, b = "Cenas de ", "Honra"
    wa = d.textlength(a, font=ft, features=R.FEAT); wb = d.textlength(b, font=ft, features=R.FEAT)
    ty = cy + 250 + 70
    d.text((cx - (wa + wb) / 2, ty), a, font=ft, fill=R.WHITE, features=R.FEAT)
    d.text((cx - (wa + wb) / 2 + wa, ty), b, font=ft, fill=R.GOLD, features=R.FEAT)
    d.line([(cx - 45, ty + 165), (cx + 45, ty + 165)], fill=R.GOLD, width=4)
    spaced_text(d, f"{filme.upper()}  ·  {ano}", R.IN_6(34), ty + 205, R.MUTED, 7)
    img.save(out, "JPEG", quality=92)


MAX_VH = 1400  # altura máxima da cena, para sobrar espaço ao cabeçalho e ao @


def moldura(filme, ano, vw, vh, out_png):
    """Camada 1080x1920 com fundo, título no topo e @ embaixo; janela do vídeo transparente."""
    img = R.background(W, H, 7, cy=0.5).convert("RGBA")
    d = ImageDraw.Draw(img)
    top = (H - vh) // 2
    left = (W - vw) // 2
    # cabeçalho
    spaced_text(d, "CENAS DE HONRA", R.IN_6(30), top - 150, R.GOLD, 8)
    spaced_text(d, f"{filme.upper()}  ·  {ano}", R.IN_6(26), top - 98, R.MUTED, 6)
    d.line([(W / 2 - 40, top - 40), (W / 2 + 40, top - 40)], fill=R.GOLD, width=3)
    # @ logo abaixo do vídeo (Liberation Sans, branco semitransparente)
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(over)
    fh = R.SANS(40)
    tw = d2.textlength(R.HANDLE, font=fh)
    d2.text(((W - tw) / 2, top + vh + 50), R.HANDLE, font=fh, fill=(*R.WHITE, 175))
    img = Image.alpha_composite(img, over)
    # janela transparente
    hole = Image.new("RGBA", (vw, vh), (0, 0, 0, 0))
    img.paste(hole, (left, top))
    img.save(out_png)
    return left, top


def reel(src, filme, ano, out):
    probe = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                     "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip()
    sw, sh = map(int, probe.split(",")[:2])
    vw, vh = W, int(round(W * sh / sw / 2) * 2)
    if vh > MAX_VH:  # vídeo vertical: reduz para caber cabeçalho e @
        vh = MAX_VH
        vw = int(round(MAX_VH * sw / sh / 2) * 2)
    tmp = tempfile.mkdtemp()
    png = os.path.join(tmp, "moldura.png")
    left, top = moldura(filme, ano, vw, vh, png)
    fc = (f"color=black:s={W}x{H}:r=30[bg];[0:v]scale={vw}:{vh}:flags=lanczos,setsar=1[v];"
          f"[bg][v]overlay={left}:{top}:shortest=1[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-loop", "1", "-i", png,
                    "-filter_complex", fc, "-map", "[o]", "-map", "0:a?",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "capa":
        capa(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        reel(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
