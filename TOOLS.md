# كتالوج الأدوات

كل أداة هنا مجانية ومفتوحة المصدر، واتأكدنا من وجودها على GitHub ومن ترخيصها من صفحة المستودع نفسها يوم ١٤ ديسمبر ٢٠٢٦.

**التراخيص المسموح بيها في المستودع:** MIT، Apache-2.0، GPL (ومعاها LGPL، وهي من عائلة GPL).

## Scripts (الأفكار وكتابة السكريبت)

| الأداة | بتعمل إيه | الترخيص | اللينك |
| --- | --- | --- | --- |
| Ollama | بيشغّل موديلات ذكاء اصطناعي على جهازك بأمر واحد، وبيتعامل معاه بأمر `ollama run` أو عبر HTTP على `localhost:11434` | MIT | https://github.com/ollama/ollama |
| llama.cpp | محرك تشغيل الموديلات بكفاءة على المعالج، مفيد لو الجهاز من غير كارت شاشة قوي | MIT | https://github.com/ggml-org/llama.cpp |
| Argos Translate | ترجمة من وإلى العربي شغالة أوفلاين على جهازك، من غير إنترنت ومن غير مفتاح | MIT | https://github.com/argosopentech/argos-translate |

## Audio (الصوت والتعليق والتفريغ)

| الأداة | بتعمل إيه | الترخيص | اللينك |
| --- | --- | --- | --- |
| Whisper | موديل تفريغ الكلام لنص من OpenAI، أساس كل شغل التفريغ | MIT | https://github.com/openai/whisper |
| faster-whisper | نفس دقة Whisper بس أسرع وأخف على الجهاز، وبيطلع توقيت كل كلمة (مهم للترجمة) | MIT | https://github.com/SYSTRAN/faster-whisper |
| Piper | تعليق صوتي محلي بالكامل، فيه أصوات عربية، بيشتغل من غير إنترنت | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| edge-tts | تعليق صوتي بأصوات نيوترال طبيعية جدًا من غير مفتاح ولا اشتراك، محتاج إنترنت وقت التوليد | LGPL-3.0 | https://github.com/rany2/edge-tts |
| RVC WebUI | تدريب تحويل صوت على صوتك من دقايق تسجيل، لو عايز صوتك هو اللي يقرأ | MIT | https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI |

## Visuals (الصور والمرئيات)

| الأداة | بتعمل إيه | الترخيص | اللينك |
| --- | --- | --- | --- |
| ComfyUI | واجهة توليد صور بالفلو تشاين، بتشتغل على جهازك، أقوى وأسرع من واجهات الويب | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| diffusers | مكتبة بايثون لتوليد الصور والفيديو بالكود، مناسبة للتشغيل التلقائي | Apache-2.0 | https://github.com/huggingface/diffusers |
| rembg | إزالة خلفية الصور بأمر واحد أو بسطر بايثون | MIT | https://github.com/danielgatis/rembg |
| OpenCV | معالجة الصور والفيديو بالكود (قص، تحجيم، كتابة نص، تجميع) | Apache-2.0 | https://github.com/opencv/opencv |
| Blender | برنامج ٣D كامل، وممكن تشغل سكريبتات جواه لتوليد مشاهد أو لوجو متحرك | GPL | https://github.com/blender/blender |

## Video_Automation (المونتاج والترجمة والإنتاج)

| الأداة | بتعمل إيه | الترخيص | اللينك |
| --- | --- | --- | --- |
| FFmpeg | المحرك الأساسي: قص، دمج، ضغط، حرق ترجمة، تنقية صوت، كله بأمر واحد | LGPL-2.1+ | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مكتبة بايثون للمونتاج بالكود، بتبسط أوامر FFmpeg | MIT | https://github.com/Zulko/moviepy |
| ffmpeg-python | غلاف بايثون لأوامر FFmpeg المعقدة (فلاتر وتجميعات) | Apache-2.0 | https://github.com/kkroening/ffmpeg-python |
| pyVideoTrans | ترجمة الفيديو من لغة للغة ودبلجته وحرق الترجمة، بواجهة جاهزة | GPL-3.0 | https://github.com/jianchang512/pyvideotrans |
| OBS Studio | تسجيل الشاشة والكاميرا بجودة عالية، مفيد لتصوير الشروحات | GPL-2.0 | https://github.com/obsproject/obs-studio |

## أدوات اتشالت من القائمة وليه

الأدوات دي مفيدة بس ترخيصها مش من التلاتة المسموح بيهم، فمش موجودة في الكتالوج. لو حبيت نضيفها، قرارك:

| الأداة | الترخيص | السبب |
| --- | --- | --- |
| yt-dlp | Unlicense | ترخيص مختلف عن المسموح (مع إنه حر بالكامل) |
| auto-editor | Unlicense | نفس السبب |
| whisperX | BSD-2-Clause | ترخيص مختلف عن المسموح. البديل الموجود هنا: `faster-whisper` وبيعطي توقيت كل كلمة |
| rhasspy/piper | MIT | المستودع متوقف (Archived). البديل الشغال: `OHF-Voice/piper1-gpl` |
| facebookresearch/demucs | MIT | المستودع متوقف (Archived) من ٢٠٢٤ |
| Stable Diffusion WebUI (AUTOMATIC1111) | AGPL-3.0 | ترخيص مختلف عن المسموح. البديل: `ComfyUI` |
| n8n | Sustainable Use License | مش مفتوح المصدر بالتعريف المعتاد |
| Remotion | Remotion License | مش مجاني للاستخدام التجاري |
