#!/usr/bin/env python3
"""
الترجمة على الفيديو: حرق ملف SRT جوه الصورة، أو توليد SRT من الصوت.

بيعتمد على FFmpeg (LGPL-2.1+) للحرق، وfaster-whisper (MIT) للتوليد.

الاستخدام:
    # حرق ترجمة موجودة
    python subtitles.py burn --video video.mp4 --srt voice.srt --out final.mp4

    # توليد ترجمة من الصوت الأول
    python subtitles.py generate --media voice.mp3 --language ar --srt voice.srt
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def burn(video, srt, out, font_size):
    if shutil.which("ffmpeg") is None:
        sys.exit("FFmpeg مش متثبت. نزّله من https://ffmpeg.org/download.html")

    # لازم نهرب المسار على شكل FFmpeg بيفهمه (خصوصًا على ويندوز)
    subtitle_path = str(Path(srt).resolve()).replace("\\", "/").replace(":", "\\:")
    style = f"FontSize={font_size},Outline=2,Shadow=1,MarginV=60,Alignment=2"

    command = [
        "ffmpeg", "-y", "-i", str(video),
        "-vf", f"subtitles='{subtitle_path}':force_style='{style}'",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
        "-c:a", "copy", str(out),
    ]
    print("بنشغّل: " + " ".join(command))
    subprocess.run(command, check=True)
    print("الفيديو النهائي: " + str(out))


def format_time(seconds):
    hours, rest = divmod(float(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    whole = int(secs)
    millis = int(round((secs - whole) * 1000))
    return f"{int(hours):02d}:{int(minutes):02d}:{whole:02d},{millis:03d}"


def generate(media, language, srt, model_size):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("مكتبة faster-whisper مش متثبتة. ثبّتها كده: pip install faster-whisper")

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(media), language=language, vad_filter=True)

    lines = []
    for index, segment in enumerate(segments, start=1):
        lines.append(
            f"{index}\n{format_time(segment.start)} --> {format_time(segment.end)}\n{segment.text.strip()}\n"
        )

    with open(srt, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print(f"الترجمة اتعملت: {srt} ({len(lines)} مقطع)")


def main():
    parser = argparse.ArgumentParser(description="حرق أو توليد ترجمة للفيديو")
    sub = parser.add_subparsers(dest="command", required=True)

    burn_parser = sub.add_parser("burn", help="حرق ملف SRT على الفيديو")
    burn_parser.add_argument("--video", required=True)
    burn_parser.add_argument("--srt", required=True)
    burn_parser.add_argument("--out", default="final.mp4")
    burn_parser.add_argument("--font-size", type=int, default=18)

    generate_parser = sub.add_parser("generate", help="توليد SRT من صوت")
    generate_parser.add_argument("--media", required=True)
    generate_parser.add_argument("--language", default="ar")
    generate_parser.add_argument("--srt", default="subs.srt")
    generate_parser.add_argument("--model", default="small")

    args = parser.parse_args()
    if args.command == "burn":
        burn(args.video, args.srt, args.out, args.font_size)
    else:
        generate(args.media, args.language, args.srt, args.model)


if __name__ == "__main__":
    main()
