# Audio: الصوت والتعليق والتفريغ

المرحلة التانية: تحويل السكريبت لصوت، أو تحويل تسجيلك لنص بتوقيتات.

## الأدوات

- **Piper** (GPL-3.0): تعليق صوتي محلي بالكامل، شغال أوفلاين، فيه أصوات عربية.
- **edge-tts** (LGPL-3.0): أصوات طبيعية جدًا من غير مفتاح، محتاج إنترنت وقت التوليد.
- **Whisper** (MIT) و **faster-whisper** (MIT): تحويل الكلام لنص. faster-whisper هو اللي بنستخدمه لأنه أسرع وبيطلع توقيت الكلمات.
- **RVC WebUI** (MIT): تحويل صوت على صوتك لو عايز صوتك هو اللي يقرأ.

## التجهيز

```bash
pip install faster-whisper edge-tts

# لو هتستخدم Piper محلي:
pip install piper-tts
python -m piper_tts.download_voices ar_JO-kareem-medium
```

## التشغيل

```bash
# تعليق صوتي بصوت طبيعي
python Audio/voiceover.py --text-file script.txt --engine edge --out voice.mp3

# تعليق صوتي محلي أوفلاين
python Audio/voiceover.py --text-file script.txt --engine piper --model ar_JO-kareem-medium.onnx --out voice.wav

# تفريغ تسجيل لنص + ترجمة
python Audio/transcribe.py voice.mp3 --language ar --srt voice.srt
```

## ملاحظات

- ملفات الصوت الناتجة بتستخدم في المرحلة الأخيرة (تجميع الفيديو).
- ملف `voice.srt` اللي بيطلع من التفريغ هو اللي بيتحرق على الفيديو كترجمة.
- مفيش مفاتيح ولا حسابات. لو محتاج أصوات إضافية في edge-tts: `edge-tts --list-voices`.
