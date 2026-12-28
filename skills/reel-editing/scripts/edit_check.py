"""Measures the pace, freezes, pauses and loudness of a finished edit.

    python edit_check.py final.mp4

Needs Python 3.9+ and FFmpeg on PATH. Nothing else to install.
Writes edit_check_1.png, edit_check_2.png... next to the video: two frames per second.
Look at every sheet. The numbers catch a plain edit. They can't tell whether the
pictures mean anything, so run meaning_sheet.py as well.
"""
import re
import subprocess
import sys
from pathlib import Path

SAMPLE_FPS = 10
FROZEN_BELOW = 0.3   # average brightness change between samples, 0 to 255
CUT_ABOVE = 0.12     # FFmpeg scene score
END_CARD = 3.5       # seconds at the end that may hold still for reading


def ffmpeg(*args):
    result = subprocess.run(["ffmpeg", "-hide_banner", *args], capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        sys.exit("FFmpeg failed:\n" + result.stderr[-1500:])
    return result.stdout + result.stderr


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Usage: python edit_check.py final.mp4")
    video = Path(sys.argv[1]).resolve()

    log = ffmpeg("-i", str(video), "-an", "-vf",
                 f"scale=180:-2,fps={SAMPLE_FPS},tblend=all_mode=difference,signalstats,"
                 "metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-")
    change = [float(v) for v in re.findall(r"YAVG=([\d.]+)", log)]
    length = len(change) / SAMPLE_FPS

    log = ffmpeg("-i", str(video), "-an", "-vf", f"scale=360:-2,select='gt(scene,{CUT_ABOVE})',showinfo",
                 "-f", "null", "-")
    cuts = [float(v) for v in re.findall(r"pts_time:\s*([\d.]+)", log)]
    marks = [0.0, *cuts, length]
    longest_shot = max((b - a, a) for a, b in zip(marks, marks[1:]))

    frozen, start = [], None
    for i, value in enumerate([*change, 999]):
        if value < FROZEN_BELOW:
            start = i if start is None else start
        elif start is not None:
            frozen.append((start / SAMPLE_FPS, i / SAMPLE_FPS))
            start = None
    body = [(a, min(b, length - END_CARD)) for a, b in frozen if a < length - END_CARD]
    frozen_share = 100 * sum(b - a for a, b in body) / max(length - END_CARD, 0.1)

    has_audio = "Audio:" in subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video)], capture_output=True,
                                           text=True, encoding="utf-8", errors="replace").stderr
    gaps, loudness = [], None
    if has_audio:
        log = ffmpeg("-i", str(video), "-vn", "-af", "silencedetect=n=-35dB:d=0.4,ebur128", "-f", "null", "-")
        starts = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", log)]
        lengths = [float(v) for v in re.findall(r"silence_duration: ([\d.]+)", log)]
        gaps = [(s, d) for s, d in zip(starts, lengths) if s + d < length - 0.3]
        loudness = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])

    rate = 10 * len(cuts) / length
    rows = [
        ("Big picture changes per 10 s", f"{rate:.1f}", "6 or more, or 4 for a studio explainer",
         True if rate >= 6 else None if rate >= 4 else False),
        ("Longest stretch without one", f"{longest_shot[0]:.1f} s at {longest_shot[1]:.1f} s",
         "under 4 s, unless an app demo is moving the whole time", True if longest_shot[0] < 4 else None),
        ("Screen completely frozen", f"{frozen_share:.0f}% of the video", "under 20%", frozen_share < 20),
        ("Longest freeze", f"{max((b - a for a, b in body), default=0):.1f} s", "1 s or less",
         max((b - a for a, b in body), default=0) <= 1.05),
    ]
    if has_audio:
        rows += [("Dead air over 0.4 s", ", ".join(f"{d:.1f} s at {s:.1f} s" for s, d in gaps) or "none", "none",
                  not gaps),
                 ("Loudness", f"{loudness:.1f} LUFS", "-16.5 to -13", -16.5 <= loudness <= -13)]
    else:
        rows.append(("Sound", "no audio track", "voice, music and real effects", False))

    print(f"\n{video.name}, {length:.1f} s")
    for name, value, target, ok in rows:
        print(f"  {'PASS ' if ok else 'CHECK' if ok is None else 'FIX  '}  {name}: {value}   (target: {target})")
    if any(b - a > 1.05 for a, b in body):
        print("\n  Frozen at: " + ", ".join(f"{a:.1f} to {b:.1f} s" for a, b in body if b - a > 0.6))

    ffmpeg("-y", "-loglevel", "error", "-i", str(video), "-an", "-vf", "fps=2,scale=216:-2,tile=8x4",
           str(video.with_name("edit_check_%d.png")))
    print("\n  Now open the edit_check_*.png sheets next to the video and look at every frame.\n")


if __name__ == "__main__":
    main()
