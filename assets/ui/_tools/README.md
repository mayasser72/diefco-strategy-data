# سكربتات استخراج أصول الواجهة من ملفات اللعبة

الترتيب (من جذر الريبو، والمخرجات في /tmp/work):

```bash
python3 assets/ui/_tools/extract.py  source/client.swf /tmp/work/raw_ui /tmp/work/manifest.json
python3 assets/ui/_tools/spritemap.py    # شجرة السبريتات -> /tmp/work/tree.json
python3 assets/ui/_tools/shapes.py       # ربط الصور بأشكال التعبئة -> /tmp/work/shape_bitmaps.json
python3 assets/ui/_tools/paths2.py       # مسار كل صورة -> /tmp/work/rows.json
python3 assets/ui/_tools/classify.py     # التصنيف والأسماء
python3 assets/ui/_tools/build.py        # بناء assets/ui + manifest + layout من dll.xml
python3 assets/ui/_tools/gendoc.py       # توليد docs/ui-assets.md
```

`build.py` بيقرأ من `/tmp/gd` (نسخة الريبو) — عدّل المسار لو مختلف.
كل السكربتات بايثون 3 + Pillow فقط، بدون أي مكتبة SWF خارجية.
