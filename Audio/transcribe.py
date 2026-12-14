#!/usr/bin/env python3
"""
تفريغ صوت/فيديو لنص، مع توقيت كل مقطع، وإخراج ملف ترجمة SRT جاهز.

بيعتمد على faster-whisper (MIT): نفس دقة Whisper بس أسرع، وشغال على المعالج.

التجهيز:
    pip install faster-whisper

الاستخدام:
    python transcribe.py voice.mp3 --language ar
    python transcribe.py video.mp4 --language ar --model small --srt subs.srt --txt text.txt
"""

import argparse
import sys


def format_time(seconds):
    """بيحوّل الثواني لصيغة SRT: 00:00:01,250"""
    hours, rest = divmod(float(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    whole = int(secs)
    millis = int(round((secs - whole) * 1000))
    return f"{int(hours):02d}:{int(minutes):02d}:{whole:02d},{millis:03d}"


def main():
    parser = argparse.ArgumentParser(description="تفريغ صوت لنص + ملف SRT")
    parser.add_argument("media", help="ملف الصوت أو الفيديو")
    parser.add_argument("--language", default="ar", help="لغة الكلام (افتراضي ar)")
    parser.add_argument("--model", default="small", help="حجم الموديل: tiny/base/small/medium/large-v3")
    parser.add_argument("--srt", default="subs.srt", help="ملف الترجمة الناتج")
    parser.add_argument("--txt", default="transcript.txt", help="ملف النص الناتج")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("مكتبة faster-whisper مش متثبتة. ثبّتها كده: pip install faster-whisper")

    # int8 على المعالج أسرع وأخف، ومن غير كارت شاشة
    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(args.media, language=args.language, vad_filter=True)

    lines = []
    text_parts = []
    for index, segment in enumerate(segments, start=1):
        lines.append(
            f"{index}\n{format_time(segment.start)} --> {format_time(segment.end)}\n{segment.text.strip()}\n"
        )
        text_parts.append(segment.text.strip())

    with open(args.srt, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    with open(args.txt, "w", encoding="utf-8") as handle:
        handle.write("\n".join(text_parts) + "\n")

    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")
    print(f"عدد المقاطع: {len(lines)}")
    print(f"الترجمة: {args.srt}")
    print(f"النص: {args.txt}")


if __name__ == "__main__":
    main()
