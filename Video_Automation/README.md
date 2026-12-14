# Video_Automation: المونتاج والترجمة والإنتاج

المرحلة الأخيرة: تجميع الصور والصوت في فيديو، وحرق الترجمة، وتنقية الصوت.

## الأدوات

- **FFmpeg** (LGPL-2.1+): المحرك الأساسي لكل حاجة، قص ودمج وضغط وحرق ترجمة.
- **MoviePy** (MIT): مونتاج بالكود لو عايز تحكم أكتر من أوامر FFmpeg.
- **ffmpeg-python** (Apache-2.0): غلاف بايثون للفلاتر المعقدة.
- **pyVideoTrans** (GPL-3.0): ترجمة الفيديو ودبلجته بواجهة جاهزة.
- **OBS Studio** (GPL-2.0): تسجيل الشاشة والكاميرا.

## التشغيل

```bash
# صور + تعليق صوتي -> فيديو
python Video_Automation/auto_edit.py assemble --images images/ --audio voice.mp3 --out video.mp4

# تنقية الصوت
python Video_Automation/auto_edit.py normalize --in voice.mp3 --out voice_clean.m4a

# قص السكتات الطويلة
python Video_Automation/auto_edit.py trim-silence --in voice_clean.m4a --out voice_short.m4a

# ترجمة: توليد ثم حرق
python Video_Automation/subtitles.py generate --media voice_short.m4a --language ar --srt subs.srt
python Video_Automation/subtitles.py burn --video video.mp4 --srt subs.srt --out final.mp4
```

## ملاحظات

- الفيديو الافتراضي 1080x1920 (ريلز/شورتس). لتغيير المقاس عدّل أمر `-vf` في `auto_edit.py`.
- لو الخط مش واضح في الترجمة، زوّد `--font-size` أو غيّر الخط في ملف الستايل.
- كل الأوامر دي بتشتغل محليًا، من غير أي خدمة مدفوعة.
