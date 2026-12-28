"""Pairs every spoken phrase with the frame shown while it is said.

    python meaning_sheet.py final.mp4 words.json
    python meaning_sheet.py final.mp4 captions.srt --hide 0.62-0.78

The transcript can be .srt, .vtt, or JSON with word times (a list of words, or
an object with "words" or "segments"). --hide blacks out a band of the picture,
given as fractions of the height, so burnt-in captions can't help you.

Needs Python 3.9+ and FFmpeg on PATH. Nothing else to install.
Writes meaning_sheet_1.png... and meaning_sheet.md next to the video. Fill in
the "Picture says" column from the image alone, then score each line 0 to 3.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

COLUMNS, ROWS = 6, 4
MAX_WORDS, MAX_SECONDS, PAUSE = 5, 1.8, 0.35


def seconds(stamp):
    total = 0.0
    for part in stamp.strip().replace(",", ".").split(":"):
        total = total * 60 + float(part)
    return total


def from_subtitles(text):
    time = r"((?:\d+:)?\d+:\d+[.,]\d+)"
    phrases = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n")):
        match = re.search(time + r"\s*-->\s*" + time + r"[^\n]*\n(.+)", block, re.S)
        if match:
            line = re.sub(r"<[^>]+>", "", " ".join(match[3].split()))
            phrases.append((seconds(match[1]), seconds(match[2]), line))
    return phrases


def from_words(data):
    if isinstance(data, dict):
        data = data.get("words") or [w for s in data.get("segments", []) for w in s.get("words") or [s]]
    phrases, group = [], []

    def close():
        if group:
            phrases.append((group[0][0], group[-1][1], " ".join(w for _, _, w in group)))
            group.clear()

    for item in data:
        word = str(item.get("word", item.get("text", ""))).strip()
        if not word:
            continue
        start, end = float(item["start"]), float(item["end"])
        if group and (start - group[-1][1] > PAUSE or end - group[0][0] > MAX_SECONDS or len(group) >= MAX_WORDS):
            close()
        group.append((start, end, word))
        if word[-1] in ".,?!;:":
            close()
    close()
    return phrases


def ffmpeg(*args):
    result = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        sys.exit("FFmpeg failed:\n" + result.stderr[-1500:])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("transcript", type=Path)
    parser.add_argument("--hide", metavar="TOP-BOTTOM", help="band to black out, for example 0.62-0.78")
    args = parser.parse_args()
    for path in (args.video, args.transcript):
        if not path.is_file():
            sys.exit(f"File not found: {path}")

    text = args.transcript.read_text(encoding="utf-8-sig")
    phrases = from_words(json.loads(text)) if args.transcript.suffix.lower() == ".json" else from_subtitles(text)
    if not phrases:
        sys.exit("No timed words found in the transcript.")

    look = "scale=270:-2"
    if args.hide:
        try:
            top, bottom = (float(v) for v in args.hide.split("-"))
        except ValueError:
            sys.exit("--hide needs two fractions, for example 0.62-0.78")
        look += f",drawbox=x=0:y=ih*{top}:w=iw:h=ih*{bottom - top}:color=black:t=fill"

    video = args.video.resolve()
    for old in video.parent.glob("meaning_sheet_*.png"):
        old.unlink()
    rows, per_sheet = [], COLUMNS * ROWS
    with tempfile.TemporaryDirectory() as folder:
        shown = 0
        for start, end, line in phrases:
            frame = Path(folder, f"{shown:04d}.png")
            ffmpeg("-ss", f"{(start + end) / 2:.3f}", "-i", str(video), "-frames:v", "1", "-vf", look, str(frame))
            if not frame.exists():
                print(f"No frame at {start:.1f} s, after the end of the video. Skipped: {line}")
                continue
            sheet, place = divmod(shown, per_sheet)
            row, column = divmod(place, COLUMNS)
            clean = line.replace("|", "/")
            rows.append(f"| {shown + 1} | {sheet + 1}, row {row + 1}, col {column + 1} "
                        f"| {start:.1f} to {end:.1f} | {clean} | | |")
            shown += 1
        if not shown:
            sys.exit("None of the phrases fall inside the video. Is this the right transcript?")
        ffmpeg("-framerate", "1", "-i", str(Path(folder, "%04d.png")), "-vf",
               f"tile={COLUMNS}x{ROWS}:padding=6:color=white", str(video.with_name("meaning_sheet_%d.png")))

    table = video.with_name("meaning_sheet.md")
    table.write_text("# Meaning sheet\n\nLook at the picture first. Write what it says without the words, then score it.\n"
                     "0 = something else, 1 = same world, 2 = shows the thing, 3 = shows it and you feel it.\n\n"
                     "| # | Sheet | Seconds | Line | Picture says | Score |\n|---|---|---|---|---|---|\n"
                     + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{shown} phrases on {-(-shown // per_sheet)} sheet(s), left to right, top to bottom.")
    print(f"Open {video.with_name('meaning_sheet_1.png')} and fill in {table}")


if __name__ == "__main__":
    main()
