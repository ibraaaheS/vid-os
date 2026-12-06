import json
import os
import re
import subprocess
import sys

import imageio_ffmpeg

BASE = "/workspace/faceless_video"
VOICE = "fr-FR-HenriNeural"
FPS = 30
PAD = 0.9
CTA_PAD = 1.6


def synth_all(jobs):
    import asyncio
    from tts_async import synth_many
    ok = asyncio.run(synth_many(jobs))
    if not ok:
        raise RuntimeError("TTS failed for some files")


def probe_dur(path):
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-i", path],
                       capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    h, mn, s = int(m.group(1)), int(m.group(2)), float(m.group(3))
    return h * 3600 + mn * 60 + s


def build(fact_slug, scenes, narrations):
    vdir = os.path.join(BASE, "voice", fact_slug)
    os.makedirs(vdir, exist_ok=True)
    jobs = []
    for i, text in enumerate(narrations, 1):
        out = os.path.join(vdir, f"{i}.mp3")
        if not (os.path.exists(out) and os.path.getsize(out) > 1000):
            jobs.append((text, out))
    if jobs:
        synth_all(jobs)
    durs = []
    for i in range(1, len(narrations) + 1):
        out = os.path.join(vdir, f"{i}.mp3")
        durs.append(probe_dur(out))

    frames = [max(int((d + PAD) * FPS), 75) for d in durs]
    frames[-1] = int((durs[-1] + CTA_PAD) * FPS)
    total = sum(frames)
    total_dur = total / FPS

    starts_ms = []
    acc = 0
    for f in frames:
        starts_ms.append(int(acc / FPS * 1000))
        acc += f

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    inputs = []
    for i in range(1, len(durs) + 1):
        inputs += ["-i", os.path.join(vdir, f"{i}.mp3")]
    fc = ""
    for i, ms in enumerate(starts_ms):
        fc += f"[{i}:a]adelay={ms}:all=1,apad[a{i}];"
    fc += "".join(f"[a{i}]" for i in range(len(durs)))
    fc += f"amix=inputs={len(durs)}:normalize=0[v];"
    fc += f"aevalsrc=0.09*sin(2*PI*110*t)+0.06*sin(2*PI*165*t)+0.045*sin(2*PI*220*t)+0.035*sin(2*PI*330*t):s=44100:d={total_dur},"
    fc += "lowpass=f=900,tremolo=f=0.15:d=0.4,volume=0.30,afade=t=in:d=2,afade=t=out:st=%.2f:d=3[amb];[v][amb]amix=inputs=2:normalize=0,alimiter=limit=0.9[out]" % (total_dur - 3)
    out_audio = os.path.join(BASE, "audio", f"{fact_slug}.m4a")
    os.makedirs(os.path.dirname(out_audio), exist_ok=True)
    subprocess.run([ffmpeg, "-y", *inputs,
                    "-filter_complex", fc, "-map", "[out]", "-t", str(total_dur),
                    "-c:a", "aac", "-b:a", "160k", out_audio],
                   check=True, capture_output=True, timeout=120)

    with open(os.path.join(BASE, "timeline", f"{fact_slug}.json"), "w") as f:
        json.dump({"frames": frames, "total": total,
                   "durs": durs, "starts": starts_ms}, f)
    print(f"{fact_slug}: {len(frames)} scenes, {total_dur:.1f}s", flush=True)


if __name__ == "__main__":
    from facts import FACTS
    from narrations import NARRATIONS
    os.makedirs(os.path.join(BASE, "timeline"), exist_ok=True)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for fact in FACTS:
        if only and fact["slug"] != only:
            continue
        build(fact["slug"], fact["scenes"], NARRATIONS[fact["slug"]])
