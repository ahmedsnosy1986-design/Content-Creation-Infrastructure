#!/usr/bin/env python3
"""
إزالة خلفية الصور بأمر واحد (صورة واحدة أو مجلد كامل).

بيعتمد على rembg (MIT): شغال محليًا على جهازك، من غير إنترنت ومن غير مفتاح.

التجهيز:
    pip install rembg pillow

الاستخدام:
    python remove_bg.py image.jpg
    python remove_bg.py images/ --out-dir cutouts
"""

import argparse
import sys
from pathlib import Path

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main():
    parser = argparse.ArgumentParser(description="إزالة خلفية الصور")
    parser.add_argument("path", help="ملف صورة أو مجلد صور")
    parser.add_argument("--out-dir", default="cutouts", help="مجلد الناتج")
    parser.add_argument("--model", default="u2net", help="موديل rembg (u2net / isnet-general-use)")
    args = parser.parse_args()

    try:
        from rembg import remove
    except ImportError:
        sys.exit("مكتبة rembg مش متثبتة. ثبّتها كده: pip install rembg pillow")

    source = Path(args.path)
    output_dir = Path(args.out_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if source.is_file():
        files = [source]
    elif source.is_dir():
        files = sorted(f for f in source.iterdir() if f.suffix.lower() in EXTENSIONS)
    else:
        sys.exit("المسار مش موجود: " + args.path)

    if not files:
        sys.exit("مفيش صور في المسار ده: " + args.path)

    for image in files:
        target = output_dir / (image.stem + ".png")
        with open(image, "rb") as reader:
            result = remove(reader.read(), model_name=args.model)
        with open(target, "wb") as writer:
            writer.write(result)
        print(f"{image.name} -> {target}")

    print(f"خلصنا {len(files)} صورة في المجلد: {output_dir}")


if __name__ == "__main__":
    main()
