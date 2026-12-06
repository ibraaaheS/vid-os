import os
import subprocess
import sys

import numpy as np
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

W, H = 1080, 1920
FPS = 30
BASE = "/workspace/faceless_video"
FONT_BOLD = "/home/appuser/.local/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf"
FONT_REG = "/home/appuser/.local/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"


def fit_cover(im, w, h, zoom=1.0):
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


def render_frame(scene, img_dir, scene_idx, t_scene):
    n = scene["dur"]
    p = t_scene / n
    zin, zout = scene["zoom"]
    zoom = zin + (zout - zin) * p

    img = Image.open(os.path.join(BASE, img_dir, scene["img"])).convert("RGB")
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

    badge_a = min(1.0, p * n / 0.5)
    bf = ImageFont.truetype(FONT_BOLD, 40)
    badge = scene["badge"]
    bw = d.textlength(badge, font=bf)
    bx, by = W / 2, 240
    pad_x, pad_y = 34, 20
    rect = [bx - bw / 2 - pad_x, by - 26 - pad_y, bx + bw / 2 + pad_x, by + 26 + pad_y]
    d.rounded_rectangle(rect, radius=30, fill=(0, 0, 0, int(150 * badge_a)),
                        outline=(255, 255, 255, int(220 * badge_a)), width=3)
    d.text((bx, by), badge, font=bf, fill=(255, 255, 255, int(255 * badge_a)), anchor="mm")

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

    prog = min(1.0, p * n / 0.55)
    ease = 1 - (1 - prog) ** 3
    out_a = 1.0
    if p * n > n - 0.45:
        out_a = max(0.0, (n - p * n) / 0.45)
    slide = int((1 - ease) * 60)
    alpha = ease * out_a

    for i, (ln, color) in enumerate(wrapped):
        yy = y0 + i * line_h + slide
        if color != "#FFFFFF":
            d.text((W / 2 + 4, yy + 4), ln, font=f, fill=(0, 0, 0, 220), anchor="mm")
        else:
            d.text((W / 2 + 3, yy + 3), ln, font=f, fill=(0, 0, 0, 200), anchor="mm")
        rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
        d.text((W / 2, yy), ln, font=f, fill=rgb + (int(255 * alpha),), anchor="mm")

    hf = ImageFont.truetype(FONT_REG, 40)
    handle = "@1faitparjour"
    ha = min(1.0, max(0.0, (p * n - 0.8) / 0.6))
    d.text((W / 2, H - 160), handle, font=hf, fill=(255, 255, 255, int(230 * ha)), anchor="mm")

    if scene_idx > 0 and p * n < 0.28:
        k = 1 - (p * n / 0.28)
        flash = Image.new("RGBA", (W, H), (255, 255, 255, int(120 * k)))
        frame = Image.alpha_composite(frame, flash)

    return np.asarray(frame.convert("RGB"))


def render_video(fact, out_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    audio = os.path.join(BASE, "audio.m4a")
    cmd = [ffmpeg, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if os.path.exists(audio):
        cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "128k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "faster", "-crf", "21", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", out_path]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for si, scene in enumerate(fact["scenes"]):
        nframes = int(scene["dur"] * FPS)
        for fi in range(nframes):
            frame = render_frame(scene, fact["img_dir"], si, fi / FPS)
            proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    err = proc.stderr.read().decode(errors="ignore")
    proc.wait()
    if proc.returncode != 0:
        print(f"FAIL {fact['slug']}", err[-1500:])
        return False
    print("ok:", out_path, os.path.getsize(out_path), "bytes", flush=True)
    return True


if __name__ == "__main__":
    from facts import FACTS
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for fact in FACTS:
        if only and fact["slug"] != only:
            continue
        render_video(fact, os.path.join(BASE, f"{fact['slug']}.mp4"))
