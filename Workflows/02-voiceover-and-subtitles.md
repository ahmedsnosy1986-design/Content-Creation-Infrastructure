# قالب 2: من سكريبت لصوت + ترجمة

**المدخل:** `script.txt`.
**المخرج:** `voice.mp3` (التعليق الصوتي) و `voice.srt` (الترجمة بتوقيتاتها).

## الخطوات

1. ثبّت الأدوات (مرة واحدة):
   ```bash
   pip install edge-tts faster-whisper
   ```

2. ولّد التعليق الصوتي:
   ```bash
   python Audio/voiceover.py --text-file script.txt --engine edge --out voice.mp3
   ```

3. نظّف الصوت وقص السكتات الطويلة:
   ```bash
   python Video_Automation/auto_edit.py trim-silence --in voice.mp3 --out voice_short.m4a
   ```

4. طلّع الترجمة من الصوت:
   ```bash
   python Audio/transcribe.py voice_short.m4a --language ar --srt voice.srt
   ```

## نصائح

- لو عندك تسجيل بصوتك، اتخطى الخطوة 2 وابدأ من 3 على ملف التسجيل.
- لو الترجمة فيها أخطاء، عدّل `voice.srt` بأي محرر نصوص. الملف بسيط: رقم، توقيت، نص.
- عايز صوت أوفلاين بالكامل؟ استخدم `--engine piper` بدل `edge`.
