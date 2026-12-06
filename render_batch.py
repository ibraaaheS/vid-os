import json
import os
import subprocess
import sys

from render_video import render_frame, W, H, FPS, BASE
import imageio_ffmpeg


def render_with_timeline(fact, timeline, out_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    frames_per_scene = timeline["frames"]
    audio = os.path.join(BASE, "audio", f"{fact['slug']}.m4a")
    cmd = [ffmpeg, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if os.path.exists(audio):
        cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "copy"]
    cmd += ["-c:v", "libx264", "-preset", "faster", "-crf", "21", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", "-shortest", out_path]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for si, scene in enumerate(fact["scenes"]):
        nframes = frames_per_scene[si]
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
        with open(os.path.join(BASE, "timeline", f"{fact['slug']}.json")) as f:
            tl = json.load(f)
        render_with_timeline(fact, tl, os.path.join(BASE, f"{fact['slug']}.mp4"))
