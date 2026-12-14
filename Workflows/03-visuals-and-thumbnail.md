# قالب 3: الصور والخلفيات وصورة الغلاف

**المدخل:** موضوع الفيديو + عدد الصور المطلوب.
**المخرج:** مجلد `images/` فيه صور بمقاس 1080x1920، وصورة غلاف.

## الخطوات

1. ولّد الصور من ComfyUI (واجهة) أو diffusers (كود). مثال بسيط بـ diffusers:
   ```python
   from diffusers import AutoPipelineForText2Image
   import torch

   pipe = AutoPipelineForText2Image.from_pretrained(
       "stabilityai/sdxl-turbo", torch_dtype=torch.float16, variant="fp16"
   ).to("cuda")

   image = pipe(prompt="خلفية ريلز عربية بسيطة، إضاءة دافئة، مساحة فاضية للنص").images[0]
   image.save("images/background-01.png")
   ```

2. شيل خلفية أي صورة جاهزة (زي منتج أو شخص):
   ```bash
   python Visuals/remove_bg.py images/product.jpg --out-dir images/cutouts
   ```

3. حط الصور في مجلد المشروع باسم مرتب: `images/01.png`, `images/02.png` وهكذا. الترتيب الأبجدي هو ترتيب ظهورها في الفيديو.

## نصائح

- خلي عدد الصور من 5 لـ 10 للفيديو القصير، وده بيتوزع على مدة الصوت بالتساوي.
- صورة الغلاف: صممها بمقاس 1080x1920، وحط النص في النص الأعلى عشان زراير التطبيق ما تغطيهوش.
- لو الموديل محتاج مساحة كبيرة، ابدأ بمقاس صغير وطلّع الصورة بدقة أعلى بعدين.
