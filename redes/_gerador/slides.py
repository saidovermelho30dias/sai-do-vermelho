"""Gera carrosséis 1080x1350 no estilo do perfil.
Uso: python3 slides.py <spec.json> <pasta_saida>
spec: {"posts": {"post7": [ {kicker, title, accent, body, big?}, ... ]}}
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG = (15, 46, 31)
WHITE = (245, 244, 240)
MINT = (125, 222, 168)
SOFT = (214, 232, 221)
F = "/usr/share/fonts/opentype/inter/"
f_kick = ImageFont.truetype(F + "Inter-Bold.otf", 34)
f_title = ImageFont.truetype(F + "InterDisplay-Black.otf", 86)
f_title_s = ImageFont.truetype(F + "InterDisplay-Black.otf", 72)
f_big = ImageFont.truetype(F + "InterDisplay-Black.otf", 260)
f_body = ImageFont.truetype(F + "Inter-Regular.otf", 40)
f_foot = ImageFont.truetype(F + "Inter-Medium.otf", 32)
X = 80
MAXW = W - 2 * X


def wrap_words(draw, words, font, maxw):
    """words: list of (word, color). Returns lines of lists of (word,color)."""
    lines, cur = [], []
    for w in words:
        test = " ".join(x for x, _ in cur + [w])
        if cur and draw.textlength(test, font=font) > maxw:
            lines.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def colored_words(text, accent):
    acc = set(w.strip(".,!?:;\"'") for w in (accent or "").lower().split())
    out = []
    for w in text.split():
        core = w.strip(".,!?:;\"'").lower()
        out.append((w, MINT if core in acc and core else WHITE))
    return out


def render(slide, idx, total, path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    title_font = f_title if len(slide["title"]) <= 60 else f_title_s
    lh_title = int(title_font.size * 1.12)
    tlines = wrap_words(d, colored_words(slide["title"], slide.get("accent")), title_font, MAXW)
    blines = []
    if slide.get("body"):
        blines = wrap_words(d, [(w, SOFT) for w in slide["body"].split()], f_body, MAXW)
    lh_body = 58
    big_h = 230 if slide.get("big") else 0
    block = 34 + 40 + big_h + (30 if big_h else 0) + len(tlines) * lh_title + (30 + len(blines) * lh_body if blines else 0)
    y = max(200, (H - block) // 2 - 40)
    d.text((X, y), slide["kicker"].upper(), font=f_kick, fill=MINT)
    y += 34 + 50
    if big_h:
        d.text((X - 6, y - 40), slide["big"], font=f_big, fill=MINT)
        y += big_h + 30
    for line in tlines:
        x = X
        for w, c in line:
            d.text((x, y), w, font=title_font, fill=c)
            x += d.textlength(w + " ", font=title_font)
        y += lh_title
    if blines:
        y += 40
        for line in blines:
            d.text((X, y), " ".join(w for w, _ in line), font=f_body, fill=SOFT)
            y += lh_body
    d.text((X, 1240), "@saidovermelho30dias", font=f_foot, fill=SOFT)
    label = f"{idx}/{total}"
    d.text((W - X - d.textlength(label, font=f_foot), 1240), label, font=f_foot, fill=SOFT)
    if idx == 1:
        # seta de "arraste"
        ax, ay = 890, 1208
        d.line([(ax, ay), (ax + 60, ay)], fill=MINT, width=12)
        d.line([(ax + 30, ay - 30), (ax + 62, ay)], fill=MINT, width=12)
        d.line([(ax + 30, ay + 30), (ax + 62, ay)], fill=MINT, width=12)
    im.save(path, "JPEG", quality=92)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for name, slides in spec["posts"].items():
        for i, s in enumerate(slides, 1):
            render(s, i, len(slides), os.path.join(out, f"{name}_slide{i}.jpg"))
    print("ok")
