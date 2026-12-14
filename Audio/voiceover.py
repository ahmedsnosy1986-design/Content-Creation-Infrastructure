#!/usr/bin/env python3
"""
تعليق صوتي من ملف نصي، بمحركين مجانيين:

  edge  : أصوات نيوترال طبيعية (محتاج إنترنت وقت التوليد، من غير مفتاح)
  piper : محلي بالكامل، شغال أوفلاين (محتاج تنزيل ملف الصوت مرة واحدة)

الاستخدام:
    python voiceover.py --text-file script.txt --engine edge --out voice.mp3
    python voiceover.py --text-file script.txt --engine piper --model ar_JO-kareem-medium.onnx --out voice.wav

ملحوظة: مفيش أي مفتاح API هنا. لو الأمر مش متثبت، السكريبت بيقولك أمر التثبيت.
"""

import argparse
import shutil
import subprocess
import sys

# أصوات عربية مقترحة. لو صوت مش موجود، اعرض القائمة بأمر: edge-tts --list-voices
EDGE_VOICES = {
    "ar-EG": "ar-EG-ShakirNeural",
    "ar-SA": "ar-SA-HamedNeural",
}


def run(command):
    """بينفذ أمر وبيوقف بكلام واضح لو الأمر مش موجود."""
    if shutil.which(command[0]) is None:
        sys.exit(
            "الأمر مش متثبت: " + command[0] + "\n"
            "ثبته كده: pip install edge-tts  (أو)  pip install piper-tts"
        )
    print("بنشغّل: " + " ".join(command))
    subprocess.run(command, check=True)


def edge(text_file, voice, out, rate):
    run([
        "edge-tts",
        "--file", text_file,
        "--voice", voice,
        "--rate", rate,
        "--write-media", out,
    ])


def piper(text_file, model, out):
    # piper بيقرأ النص من الـ stdin وبيطلع ملف wav
    command = ["piper"] if shutil.which("piper") else [sys.executable, "-m", "piper_tts"]
    try:
        with open(text_file, "rb") as handle:
            subprocess.run(command + ["--model", model, "--output_file", out], stdin=handle, check=True)
    except FileNotFoundError:
        sys.exit(
            "piper مش متثبت.\n"
            "ثبته كده: pip install piper-tts\n"
            "ونزّل صوت عربي: python -m piper_tts.download_voices ar_JO-kareem-medium"
        )
    print("اتحفظ في: " + out)


def main():
    parser = argparse.ArgumentParser(description="تعليق صوتي مجاني من ملف نصي")
    parser.add_argument("--text-file", required=True, help="ملف النص (UTF-8)")
    parser.add_argument("--out", default="voice.mp3", help="ملف الصوت الناتج")
    parser.add_argument("--engine", choices=["edge", "piper"], default="edge")
    parser.add_argument("--voice", help="اسم الصوت في edge-tts (افتراضي حسب اللغة)")
    parser.add_argument("--lang", default="ar-EG", help="لغة الصوت في edge-tts")
    parser.add_argument("--rate", default="+0%", help="سرعة الكلام في edge-tts، مثال: -10%")
    parser.add_argument("--model", help="مسار ملف موديل piper، مثال: ar_JO-kareem-medium.onnx")
    args = parser.parse_args()

    if args.engine == "edge":
        voice = args.voice or EDGE_VOICES.get(args.lang, EDGE_VOICES["ar-EG"])
        edge(args.text_file, voice, args.out, args.rate)
        print("اتحفظ في: " + args.out)
    else:
        if not args.model:
            sys.exit("مع piper لازم تحدد --model، مثال: --model ar_JO-kareem-medium.onnx")
        piper(args.text_file, args.model, args.out)


if __name__ == "__main__":
    main()
