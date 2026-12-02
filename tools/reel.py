"""Reel 9:16 de citação com efeito névoa.
Linha do tempo (15 s): 0–0,3 s só fundo · 0,3 s a frase surge da névoa · 1,3 s o autor surge · @ surge com o autor.
Uso: python3 tools/reel.py "frase" "Autor" saida.mp4 [--destaque "palavras"] [--seed N]
"""
import argparse, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import render as R

W, H, FPS, DUR = 1080, 1920, 30, 15.0
T_FRASE, T_AUTOR, REVEAL = 0.3, 1.3, 1.4


def smooth_noise(rng, w, h, cells):
    small = rng.random((cells[1], cells[0])).astype(np.float32)
    return np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255


def fog_field(rng, w, h):
    f = 0.55 * smooth_noise(rng, w, h, (6, 10)) + 0.3 * smooth_noise(rng, w, h, (12, 20)) + 0.15 * smooth_noise(rng, w, h, (24, 40))
    return (f - f.min()) / (f.max() - f.min())


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def text_layers(frase, autor, destaque):
    # camada da frase
    lf = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lf)
    maxw = W - 200
    bh, size = R.block_height(d, frase, W, maxw, 84, 7)
    top = (H - bh) / 2 - 140
    d.line([(W / 2 - 40, top - 75), (W / 2 + 40, top - 75)], fill=R.GOLD, width=3)
    y, _ = R.draw_phrase(d, frase, destaque, W, top, maxw, size, 7)
    # camada do autor + marca d'água
    la = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(la)
    R.spaced(d2, f"— {autor.upper()} —", R.IN_6(30), y + 34, W, R.GOLD, 5)
    f = R.SANS(30)
    tw = d2.textlength(R.HANDLE, font=f)
    d2.text(((W - tw) / 2, y + 120), R.HANDLE, font=f, fill=(*R.WHITE, 165))
    return lf, la


def reveal(layer, fog, p):
    """Faz a camada surgir da névoa: desfoque diminuindo + alfa irregular guiado pela névoa."""
    if p <= 0:
        return None
    if p >= 1:
        return layer
    p = float(p); blur = (1 - p) * 22
    im = layer.filter(ImageFilter.GaussianBlur(blur)) if blur > 0.5 else layer
    a = np.asarray(im, np.float32)
    m = np.clip((p * 2.3 - 0.75 * fog) * 1.4, 0, 1)
    a[..., 3] *= m
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def music(path, seed):
    sr = 44100; n = int(sr * DUR); t = np.arange(n) / sr
    rng = np.random.default_rng(seed)
    tr = [0, -2, 3, -3, 2, -5, 5][seed % 7]
    hz = lambda m: 440 * 2 ** ((m + tr - 69) / 12)
    out = np.zeros(n)
    # pad grave em lá menor: Am – F – C – G (3,75 s cada)
    chords = [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]
    seg = DUR / 4
    for i, ch in enumerate(chords):
        s, e = i * seg - 0.6, (i + 1) * seg + 0.6
        idx = (t >= max(s, 0)) & (t < min(e, DUR))
        tt = t[idx] - max(s, 0)
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (min(e, DUR) - max(s, 0) - tt) / 1.2)
        for m in ch:
            f = hz(m)
            out[idx] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt) + 0.15 * np.sin(2 * np.pi * f * 0.5 * tt))
    # notas de piano esparsas
    mel = [(0.35, 69), (1.35, 72), (3.2, 76), (4.9, 74), (6.6, 72), (8.4, 69), (10.2, 71), (12.0, 72), (13.4, 69)]
    for st, m in mel:
        f = hz(m); i0 = int(st * sr); L = min(n - i0, int(4 * sr)); tt = np.arange(L) / sr
        env = np.exp(-tt * 1.6) * np.minimum(1, tt / 0.005)
        out[i0:i0 + L] += 0.09 * env * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.15 * np.sin(6 * np.pi * f * tt))
    # grave de impacto quando a frase surge
    i0 = int(0.3 * sr); L = int(3 * sr); tt = np.arange(L) / sr
    out[i0:i0 + L] += 0.22 * np.exp(-tt * 1.3) * np.sin(2 * np.pi * hz(33) * tt) * np.minimum(1, tt / 0.02)
    # reverb simples
    ir_len = int(2.2 * sr)
    ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / sr * 2.6)
    from scipy.signal import fftconvolve
    wet = fftconvolve(out, ir)[:n]; wet /= np.max(np.abs(wet)) + 1e-9
    mix = 0.75 * out / (np.max(np.abs(out)) + 1e-9) + 0.35 * wet
    fade = np.minimum(1, t / 0.4) * np.minimum(1, (DUR - t) / 1.5)
    mix = mix * fade
    mix = mix / np.max(np.abs(mix)) * 0.6
    st = np.stack([mix, np.roll(mix, int(0.012 * sr))], axis=1)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frase"); ap.add_argument("autor"); ap.add_argument("saida")
    ap.add_argument("--destaque", default=""); ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    bg = np.asarray(R.background(W, H, a.seed), np.float32)
    lf, la = text_layers(a.frase, a.autor, a.destaque)
    fog_rev = fog_field(rng, W, H)
    # névoa ambiente: textura maior que a tela, desliza devagar
    big = fog_field(rng, W + 400, H + 200)
    big2 = fog_field(rng, W + 400, H + 200)
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, "a.wav"); music(wav, a.seed)
    n = int(DUR * FPS)
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                             "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", a.saida], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        ox = int(200 + 160 * np.sin(t / DUR * np.pi * 2 * 0.5)); oy = int(100 * t / DUR)
        f1 = big[oy:oy + H, ox:ox + W]
        f2 = big2[200 - oy:200 - oy + H, 400 - ox:400 - ox + W]
        fog = (0.6 * f1 + 0.4 * f2)
        # névoa mais densa no começo, assenta depois
        dens = 0.10 + 0.10 * (1 - ease((t - 0.3) / 3.0))
        frame = bg + (fog[..., None] ** 2) * 255 * dens * np.array([0.95, 0.93, 0.88])
        img = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        for layer, t0 in ((lf, T_FRASE), (la, T_AUTOR)):
            r = reveal(layer, fog_rev, ease((t - t0) / REVEAL))
            if r is not None:
                img = Image.alpha_composite(img, r)
        proc.stdin.write(np.asarray(img.convert("RGB")).tobytes())
    proc.stdin.close(); proc.wait()
    print("ok", a.saida)


if __name__ == "__main__":
    main()
