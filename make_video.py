import math
import os
import subprocess
import sys

import numpy as np
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30
OUT = "/workspace/faceless_video/lac_natron_fait_insolite.mp4"

FONT_BOLD = "/home/appuser/.local/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
FONT_REG = "/home/appuser/.local/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"

IMG = "/workspace/faceless_video/img/bg%d.jpg"

SCENES = [
    {
        "img": 1, "dur": 4.0,
        "badge": "LE SAVAIS-TU ?",
        "lines": [("CE LAC", "#FFFFFF"), ("TRANSFORME", "#FFFFFF"), ("LES ANIMAUX", "#FFFFFF"), ("EN PIERRE", "#FFD84D")],
        "text_y": 0.62, "zoom": (1.0, 1.10),
    },
    {
        "img": 2, "dur": 6.0,
        "badge": "LE SAVAIS-TU ?",
        "lines": [("Le lac Natron, en Tanzie,", "#FFFFFF"), ("a une eau si alcaline", "#FFFFFF"), ("que son pH atteint 10,5.", "#FFFFFF")],
        "text_y": 0.68, "zoom": (1.10, 1.0),
    },
    {
        "img": 3, "dur": 6.0,
        "badge": "LE SAVAIS-TU ?",
        "lines": [("Les animaux qui y meurent", "#FFFFFF"), ("se recouvrent de sodium", "#FFFFFF"), ("et se minéralisent.", "#FFD84D")],
        "text_y": 0.72, "zoom": (1.0, 1.10),
    },
    {
        "img": 4, "dur": 6.0,
        "badge": "LE SAVAIS-TU ?",
        "lines": [("Pourtant, 2 millions", "#FFFFFF"), ("de flamants roses y nichent :", "#FFFFFF"), ("leur dernier refuge au monde.", "#7CE7FF")],
        "text_y": 0.70, "zoom": (1.10, 1.0),
    },
    {
        "img": 1, "dur": 4.0,
        "badge": "LE SAVAIS-TU ?",
        "lines": [("SUIS-MOI POUR", "#FFFFFF"), ("UN FAIT INSOLITE", "#FFD84D"), ("CHAQUE JOUR", "#FFFFFF")],
        "text_y": 0.62, "zoom": (1.0, 1.08),
    },
]


def fit_cover(im, w, h, zoom=1.0):
    """Scale and center-crop image to (w,h) with an extra zoom factor."""
    scale = max(w / im.width, h / im.height) * zoom
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    return im.crop((left, top, left + w, top + h))


def wrap_text(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_with_shadow(draw, xy, text, font, fill, anchor="mm", shadow_offset=4):
    x, y = xy
    draw.text((x + shadow_offset, y + shadow_offset), text, font=font, fill=(0, 0, 0, 200), anchor=anchor)
    draw.text((x, y), text, font=font, fill=fill, anchor=anchor)


def render_frame(scene_idx, t_scene, scene):
    """Render one 1080x1920 RGB numpy frame."""
    n = scene["dur"]
    p = t_scene / n
    zin, zout = scene["zoom"]
    zoom = zin + (zout - zin) * p

    img = Image.open(IMG % scene["img"]).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.06)
    img = ImageEnhance.Color(img).enhance(1.08)

    frame = fit_cover(img, W, H, zoom).convert("RGBA")

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    top_a = int(190 * min(1.0, p * 6 + 0.15))
    bot_a = int(235 * min(1.0, p * 6 + 0.15))
    for y in range(H):
        if y < 420:
            a = int(top_a * (1 - y / 420) * 0.85)
            od.line([(0, y), (W, y)], fill=(0, 0, 0, a))
        elif y > 700:
            b = (y - 700) / (H - 700)
            a = int(bot_a * (b ** 1.35))
            od.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    frame = Image.alpha_composite(frame, overlay)

    d = ImageDraw.Draw(frame)

    # Top badge, fading in during first 0.5s
    badge_a = min(1.0, p * n / 0.5)
    bf = ImageFont.truetype(FONT_BOLD, 40)
    badge = scene["badge"]
    bw = d.textlength(badge, font=bf)
    bx, by = W / 2, 240
    pad_x, pad_y = 34, 20
    rect = [bx - bw / 2 - pad_x, by - 26 - pad_y, bx + bw / 2 + pad_x, by + 26 + pad_y]
    d.rounded_rectangle(rect, radius=30, fill=(0, 0, 0, int(150 * badge_a)), outline=(255, 255, 255, int(220 * badge_a)), width=3)
    d.text((bx, by), badge, font=bf, fill=(255, 255, 255, int(255 * badge_a)), anchor="mm")

    # Caption block
    max_w = int(W * 0.86)
    size = 72
    f = ImageFont.truetype(FONT_BOLD, size)
    wrapped = []
    for txt, color in scene["lines"]:
        for j, ln in enumerate(wrap_text(d, txt, f, max_w)):
            wrapped.append((ln, color if j == 0 or txt == ln else "#FFFFFF"))
    line_h = int(size * 1.34)
    block_h = line_h * len(wrapped)
    y0 = scene["text_y"] * H - block_h / 2 + line_h / 2

    # Slide-up entrance over 0.55s, fade out over last 0.45s
    prog = min(1.0, p * n / 0.55)
    ease = 1 - (1 - prog) ** 3
    out_a = 1.0
    if p * n > n - 0.45:
        out_a = max(0.0, (n - p * n) / 0.45)
    slide = int((1 - ease) * 60)
    alpha = ease * out_a

    for i, (ln, color) in enumerate(wrapped):
        yy = y0 + i * line_h + slide
        hl = color != "#FFFFFF"
        if hl:
            d.text((W / 2 + 4, yy + 4), ln, font=f, fill=(0, 0, 0, 220), anchor="mm")
        else:
            d.text((W / 2 + 3, yy + 3), ln, font=f, fill=(0, 0, 0, 200), anchor="mm")
        rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
        d.text((W / 2, yy), ln, font=f, fill=rgb + (int(255 * alpha),), anchor="mm")

    # Bottom handle/CTA
    hf = ImageFont.truetype(FONT_REG, 40)
    handle = "@fait_insolite"
    ha = min(1.0, max(0.0, (p * n - 0.8) / 0.6))
    d.text((W / 2, H - 160), handle, font=hf, fill=(255, 255, 255, int(230 * ha)), anchor="mm")

    # Scene transition flash at the very start of each scene (except first)
    if scene_idx > 0 and p * n < 0.28:
        k = 1 - (p * n / 0.28)
        flash = Image.new("RGBA", (W, H), (255, 255, 255, int(120 * k)))
        frame = Image.alpha_composite(frame, flash)

    return np.asarray(frame.convert("RGB"))


def main():
    frames = []
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    audio = "/workspace/faceless_video/audio.m4a"
    cmd = [ffmpeg, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if os.path.exists(audio):
        cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "128k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", OUT]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    total = sum(int(s["dur"] * FPS) for s in SCENES)
    written = 0
    for si, scene in enumerate(SCENES):
        nframes = int(scene["dur"] * FPS)
        for fi in range(nframes):
            t = fi / FPS
            frame = render_frame(si, t, scene)
            proc.stdin.write(frame.tobytes())
            written += 1
            if written % 120 == 0:
                print(f"frame {written}/{total}", flush=True)
    proc.stdin.close()
    err = proc.stderr.read().decode(errors="ignore")
    proc.wait()
    if proc.returncode != 0:
        print(err[-3000:])
        sys.exit(1)
    print("done:", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
