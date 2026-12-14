#!/usr/bin/env bash
# قالب تشغيل كامل: موضوع -> سكريبت -> صوت -> ترجمة -> فيديو نهائي
#
# الاستخدام:
#   bash Workflows/run_pipeline.sh "موضوع الفيديو" my-project
#
# ملحوظة: لازم يكون فيه صور في my-project/images/ قبل مرحلة تجميع الفيديو.

set -euo pipefail

TOPIC="${1:-}"
PROJECT="${2:-}"

if [ -z "$TOPIC" ]; then
  echo "اكتب الموضوع: bash Workflows/run_pipeline.sh \"موضوع الفيديو\" my-project"
  exit 1
fi

if [ -z "$PROJECT" ]; then
  PROJECT="project-$(date +%Y%m%d-%H%M)"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
cd "$ROOT"

for tool in python3 ffmpeg; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "الأمر مش موجود: $tool"
    echo "ثبته الأول، وبعدها شغل القالب تاني."
    exit 1
  fi
done

mkdir -p "$PROJECT/images"
echo "== المشروع: $PROJECT"

echo "== 1/5 بنكتب السكريبت"
python3 Scripts/idea_to_script.py "$TOPIC" --out "$PROJECT/script.txt"

echo "== 2/5 بنولّد التعليق الصوتي"
python3 Audio/voiceover.py --text-file "$PROJECT/script.txt" --engine edge --out "$PROJECT/voice.mp3"

echo "== 3/5 بنقص السكتات الطويلة"
python3 Video_Automation/auto_edit.py trim-silence --in "$PROJECT/voice.mp3" --out "$PROJECT/voice_short.m4a"

echo "== 4/5 بنطلّع الترجمة"
python3 Audio/transcribe.py "$PROJECT/voice_short.m4a" --language ar --srt "$PROJECT/voice.srt" --txt "$PROJECT/transcript.txt"

if [ -z "$(find "$PROJECT/images" -maxdepth 1 -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' -o -name '*.webp' \) -print -quit)" ]; then
  echo "== 5/5 متوقفة: مفيش صور في $PROJECT/images/"
  echo "حط صورك هناك (1080x1920) وشغّل:"
  echo "  python Video_Automation/auto_edit.py assemble --images $PROJECT/images --audio $PROJECT/voice_short.m4a --out $PROJECT/video.mp4"
  echo "  python Video_Automation/subtitles.py burn --video $PROJECT/video.mp4 --srt $PROJECT/voice.srt --out $PROJECT/final.mp4"
  exit 0
fi

echo "== 5/5 بنجمّع الفيديو ونحرق الترجمة"
python3 Video_Automation/auto_edit.py assemble --images "$PROJECT/images" --audio "$PROJECT/voice_short.m4a" --out "$PROJECT/video.mp4"
python3 Video_Automation/subtitles.py burn --video "$PROJECT/video.mp4" --srt "$PROJECT/voice.srt" --out "$PROJECT/final.mp4"

echo "== خلصنا. الفيديو النهائي: $PROJECT/final.mp4"
