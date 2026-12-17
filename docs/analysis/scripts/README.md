# إعادة التشغيل — أوامر توليد كل ملف من `source/client.swf`

كل ملف في `docs/` و`data/` بيطلع من الملفات الخام بأوامر مكتوبة هنا. مفيش رقم في المشروع من غير مسار.

## 1) استخراج الجداول الـ43 (بايت مطابق)

```bash
java -jar ffdec.jar -export binaryData /tmp/out_bin source/client.swf
# الناتج: 5168_com.sincetimes.redwar.game.RedWar_buildingData_zh_CN.bin … 5212_…
# الاسم = <DefineBinaryData id>_<SymbolClass name>.<ext>
```

- الملف الناتج **نفس بايتات الـSWF**: أول 4 بايت `00 00 00 00` + سطر أنواع + سطر أسماء الأعمدة + البيانات، بترميز **GBK** وفواصل **tabs**.
- للتوزيع في `data/swf-tables/` (خام) و`data/swf-tables-utf8/` (UTF-8): انسخ الـpayload زي ما هو، وشيل بادئة `RedWar_` مش مطلوبة (الاسم في `data/swf-tables/` بيبدأ بـ`RedWar_` زي الـSymbolClass بالظبط).

## 2) قايمة الـclasses بترتيب التعريف

```bash
java -jar ffdec.jar -dumpAS3 source/client.swf > /tmp/as3list.txt
# كل سطر: <class name> <index>   (index = ترتيب الـscript في الـABC)
```

الناتج هو `docs/analysis/classes-tree.txt` بعد التجميع بالـpackage (5,043 سطر · 4,436 class · 583 package).

## 3) سجل الموارد الـ165 من `config.xml`

```python
import xml.etree.ElementTree as ET
r = ET.parse('source/config.xml').getroot()
items = [x for x in r.find('.//url[@name="resource"]').get('value').split(',') if x.strip()]
# items = ['activeList:2026080401', 'ad:2015051801', …]  → 165 مدخل
```

الناتج: `docs/analysis/resource-list.txt` و`docs/server-tables.md`.

## 4) لوحات الواجهة من `dll.xml` (385)

الملف فيه `&#x000A;` جوه الـattributes وبيكسر XML الصارم، فبيتقري بـregex:

```python
import re
s = open('source/dll.xml', 'rb').read().decode('utf-8', 'replace')
panels = re.findall(r'<panel\b([^>]*)>', s)          # 385
views  = re.findall(r'<view\b([^>]*)>', s)           # 385
```

## 5) مطابقة الأعمدة والفروق

```bash
python3 docs/analysis/scripts/compare_columns.py
# يقرا جداول *_zh_CN.bin + الأربع CSVs
# ويكتب column_mapping.md و final_cmp.json (كل خلية مختلفة)
```

## 6) تفكيك الـABC (لو حبيت تعيده بنفسك)

الـABC اللي في `DoABC` (13,158,056 بايت) اتفك بالمخطط القياسي:
`int/uint/double` pools → `string` pool (**75,765** نص) → `namespace` (14,936) → `ns_set` (3,956) → `multiname` (98,959) → `method` (64,094) → `metadata` (0) → `class` (4,546 تعريف) → `script` → `method_body`.

**ملاحظة مهمة:** التفكيك الكامل للـclass definitions مش مستقر على الـABC ده (الشجرة طلعت من `-dumpAS3` بتاع FFDec، وهو اللي بيعتمد عليه كل الملفات). تفكيك bodies الـAS3 نفسه فشل بـ`OutOfMemoryError` على بيئة 1GB — التفاصيل في `game-tree.md` §6.
