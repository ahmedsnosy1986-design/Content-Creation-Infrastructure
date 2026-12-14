#!/usr/bin/env python3
"""
المونتاج بالأوامر: تجميع صور + صوت في فيديو، تنقية الصوت، وقص السكتات.

بيعتمد على FFmpeg (LGPL-2.1+) بس، فمفيش أي مكتبة بايثون مطلوبة.

الأوامر:
    # صور + تعليق صوتي -> فيديو
    python auto_edit.py assemble --images images/ --audio voice.mp3 --out video.mp4

    # تنقية الصوت وتوحيد مستوى الصوت
    python auto_edit.py normalize --in voice.mp3 --out voice_clean.mp3

    # قص السكتات الطويلة من الصوت
    python auto_edit.py trim-silence --in voice.mp3 --out voice_short.mp3
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def ffmpeg():
    if shutil.which("ffmpeg") is None:
        sys.exit("FFmpeg مش متثبت. نزّله من https://ffmpeg.org/download.html وتأكد إن الأمر شغال: ffmpeg -version")
    return "ffmpeg"


def run(command):
    print("بنشغّل: " + " ".join(str(part) for part in command))
    subprocess.run([str(part) for part in command], check=True)


def audio_duration(path):
    """بيرجّع مدة الصوت بالثواني عن طريق ffprobe."""
    if shutil.which("ffprobe") is None:
        sys.exit("ffprobe مش موجود، وهو بييجي مع FFmpeg. تأكد من التثبيت.")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def assemble(images_dir, audio, out, fps):
    ffmpeg()
    images = sorted(p for p in Path(images_dir).iterdir() if p.suffix.lower() in EXTENSIONS)
    if not images:
        sys.exit("مفيش صور في المجلد: " + images_dir)

    duration = audio_duration(audio)
    per_image = duration / len(images)

    # ملف قائمة بكل صورة ومدتها، وFFmpeg بيقراه بالترتيب
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as handle:
        for image in images:
            handle.write(f"file '{image.resolve()}'\n")
            handle.write(f"duration {per_image:.3f}\n")
        handle.write(f"file '{images[-1].resolve()}'\n")
        list_file = handle.name

    run([
        ffmpeg(), "-y",
        "-f", "concat", "-safe", "0", "-i", list_file,
        "-i", str(audio),
        "-vf", f"scale=1080:1920:force_original_aspect_ratio=decrease,"
               f"pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,fps={fps}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", str(out),
    ])
    print("الفيديو جاهز: " + str(out))


def normalize(source, out):
    ffmpeg()
    run([
        ffmpeg(), "-y", "-i", str(source),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", str(out),
    ])
    print("الصوت اتنقّى: " + str(out))


def trim_silence(source, out):
    ffmpeg()
    run([
        ffmpeg(), "-y", "-i", str(source),
        "-af", "silenceremove=stop_periods=-1:stop_duration=0.6:stop_threshold=-40dB",
        "-c:a", "aac", "-b:a", "192k", str(out),
    ])
    print("السكتات اتقصّت: " + str(out))


def main():
    parser = argparse.ArgumentParser(description="مونتاج بالأوامر باستخدام FFmpeg")
    sub = parser.add_subparsers(dest="command", required=True)

    assemble_parser = sub.add_parser("assemble", help="تجميع صور + صوت في فيديو")
    assemble_parser.add_argument("--images", required=True, help="مجلد الصور")
    assemble_parser.add_argument("--audio", required=True, help="ملف الصوت")
    assemble_parser.add_argument("--out", default="video.mp4")
    assemble_parser.add_argument("--fps", type=int, default=30)

    normalize_parser = sub.add_parser("normalize", help="توحيد مستوى الصوت")
    normalize_parser.add_argument("--in", dest="source", required=True)
    normalize_parser.add_argument("--out", default="voice_clean.m4a")

    trim_parser = sub.add_parser("trim-silence", help="قص السكتات الطويلة")
    trim_parser.add_argument("--in", dest="source", required=True)
    trim_parser.add_argument("--out", default="voice_short.m4a")

    args = parser.parse_args()
    if args.command == "assemble":
        assemble(args.images, args.audio, args.out, args.fps)
    elif args.command == "normalize":
        normalize(args.source, args.out)
    else:
        trim_silence(args.source, args.out)


if __name__ == "__main__":
    main()
