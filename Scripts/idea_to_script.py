#!/usr/bin/env python3
"""
توليد سكريبت فيديو من موضوع، بموديل محلي شغال على جهازك عن طريق Ollama.
مجاني بالكامل، من غير إنترنت ومن غير أي مفتاح.

التجهيز (مرة واحدة):
    # نزّل Ollama من https://ollama.com/download وبعدها نزّل موديل:
    ollama pull qwen2.5:7b

الاستخدام:
    python idea_to_script.py "أخطاء شائعة في تركيب ألواح الطاقة الشمسية"
    python idea_to_script.py "قصة من الأساطير المصرية" --seconds 60 --model qwen2.5:7b --out script.txt
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

PROMPT = """انت كاتب سكريبتات محترف لمحتوى السوشيال ميديا بالعربي المصري.
اكتب سكريبت فيديو مدته {seconds} ثانية عن الموضوع ده: {topic}

قواعد الشكل:
- أول 3 ثواني: جملة قوية توقف السكرول.
- من 3 لـ 5 مشاهد، كل مشهد سطرين قصيرين.
- آخر 5 ثواني: دعوة واضحة للمتابعة أو التعليق.
- لغة بسيطة، جمل قصيرة، من غير كلام فلسفي ومن غير مقدمات.
- اكتب كل مشهد في سطر لوحده، وقدّامه رقم المشهد.
"""


def ask_ollama(host, model, prompt, timeout):
    """بيبعت الطلب لموديل Ollama المحلي ويرجّع النص."""
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    request = urllib.request.Request(
        host.rstrip("/") + "/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))["response"].strip()


def main():
    parser = argparse.ArgumentParser(description="توليد سكريبت فيديو بموديل محلي عبر Ollama")
    parser.add_argument("topic", help="موضوع الفيديو")
    parser.add_argument("--seconds", type=int, default=45, help="مدة الفيديو بالثواني (افتراضي 45)")
    parser.add_argument("--model", default="qwen2.5:7b", help="اسم الموديل في Ollama")
    parser.add_argument("--host", default="http://localhost:11434", help="عنوان Ollama المحلي")
    parser.add_argument("--timeout", type=int, default=600, help="أقصى وقت انتظار بالثواني")
    parser.add_argument("--out", default="script.txt", help="اسم ملف الناتج")
    args = parser.parse_args()

    prompt = PROMPT.format(seconds=args.seconds, topic=args.topic)
    try:
        script = ask_ollama(args.host, args.model, prompt, args.timeout)
    except urllib.error.URLError:
        sys.exit(
            "مش قادر أوصل لـ Ollama على " + args.host + "\n"
            "تأكد إن Ollama شغال (ollama list)، وإن الموديل موجود (ollama pull " + args.model + ")"
        )

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(script + "\n")

    print(script)
    print("\nاتحفظ في: " + args.out)


if __name__ == "__main__":
    main()
