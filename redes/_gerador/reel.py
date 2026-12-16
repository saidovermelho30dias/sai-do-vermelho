"""Gera um Reel 1080x1920 (30 fps) com texto animado e trilha instrumental.
Uso: python3 reel.py <spec.json> <nome> <audio_fonte.mp4> <saida.mp4>
spec[nome] = {"scenes":[{"kicker","title","accent","body","dur","light"?}]}
A 1a cena aparece já no quadro 0 (gancho sem fade), com barra de progresso no topo.
"""
import json, sys, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (15, 46, 31)
LIGHT = (244, 243, 240)
DARK = (20, 30, 25)
WHITE = (245, 244, 240)
MINT = (125, 222, 168)
MINT_D = (22, 120, 72)
SOFT = (214, 232, 221)
F = "/usr/share/fonts/opentype/inter/"
f_kick = ImageFont.truetype(F + "Inter-Bold.otf", 44)
f_title = ImageFont.truetype(F + "InterDisplay-Black.otf", 104)
f_hook = ImageFont.truetype(F + "InterDisplay-Black.otf", 124)
f_body = ImageFont.truetype(F + "Inter-Medium.otf", 50)
f_foot = ImageFont.truetype(F + "Inter-Medium.otf", 36)
X = 80
MAXW = W - 2 * X


def wrap(d, words, font):
    lines, cur = [], []
    for w in words:
        t = " ".join(a for a, _ in cur + [w])
        if cur and d.textlength(t, font=font) > MAXW:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return lines


def strip(w):
    return w.strip(".,!?:;\"'").lower()


def scene_layers(sc, hook):
    light = sc.get("light")
    fg, acc, soft = (DARK, MINT_D, (60, 70, 65)) if light else (WHITE, MINT, SOFT)
    tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    tf = f_hook if hook else f_title
    accset = {strip(w) for w in sc.get("accent", "").split()}
    tl = wrap(tmp, [(w, acc if strip(w) in accset and strip(w) else fg) for w in sc["title"].split()], tf)
    bl = wrap(tmp, [(w, soft) for w in sc.get("body", "").split()], f_body) if sc.get("body") else []
    return light, tf, tl, bl, acc, soft


def draw_scene(sc, t, hook, total_t, gt):
    light, tf, tl, bl, acc, soft = scene_layers(sc, hook)
    im = Image.new("RGB", (W, H), LIGHT if light else BG)
    d = ImageDraw.Draw(im)
    lh = int(tf.size * 1.1)
    block = 60 + len(tl) * lh + (40 + len(bl) * 68 if bl else 0)
    y0 = (H - block) // 2 - 60
    def ease(a):
        a = max(0.0, min(1.0, a)); return 1 - (1 - a) ** 3
    # animação: kicker + título já visíveis no gancho; nas demais, sobem em 0,3 s
    a_t = 1.0 if hook else ease(t / 0.3)
    a_b = ease((t - (0.25 if hook else 0.35)) / 0.35)
    def put(y, text_runs, font, alpha, dy):
        yy = y + int((1 - alpha) * dy)
        x = X
        for w, c in text_runs:
            col = tuple(int(c[i] * alpha + (LIGHT if light else BG)[i] * (1 - alpha)) for i in range(3))
            d.text((x, yy), w, font=font, fill=col)
            x += d.textlength(w + " ", font=font)
    y = y0
    if sc.get("kicker"):
        put(y, [(sc["kicker"].upper(), acc)], f_kick, a_t, 40)
    y += 70
    for line in tl:
        put(y, line, tf, a_t, 60)
        y += lh
    if bl:
        y += 40
        for line in bl:
            put(y, [(" ".join(w for w, _ in line), soft)], f_body, a_b, 30)
            y += 68
    # barra de progresso
    d.rectangle([0, 0, W, 10], fill=(40, 80, 60) if not light else (215, 220, 215))
    d.rectangle([0, 0, int(W * gt / total_t), 10], fill=acc)
    d.text((X, 1720), "@saidovermelho30dias", font=f_foot, fill=soft)
    return im


def main():
    spec = json.load(open(sys.argv[1]))[sys.argv[2]]
    audio_src, out = sys.argv[3], sys.argv[4]
    scenes = spec["scenes"]
    total = sum(s["dur"] for s in scenes)
    p = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", audio_src, "-map", "0:v", "-map", "1:a", "-t", f"{total}",
        "-af", f"afade=t=in:d=0.3,afade=t=out:st={total-1.5}:d=1.5,volume=0.9",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    gt = 0.0
    for i, sc in enumerate(scenes):
        n = int(sc["dur"] * FPS)
        cache = None
        for f in range(n):
            t = f / FPS
            if t > 1.0 and cache is not None:
                im = cache.copy()
                # só a barra muda
                d = ImageDraw.Draw(im)
                acc = MINT_D if sc.get("light") else MINT
                d.rectangle([0, 0, int(W * (gt + t) / total), 10], fill=acc)
            else:
                im = draw_scene(sc, t, i == 0, total, gt + t)
                if t + 1 / FPS > 1.0:
                    cache = im
            p.stdin.write(im.tobytes())
        gt += sc["dur"]
    p.stdin.close(); p.wait()
    print("ok", out, total)


main()
