# جدول الفروق: شغلنا الحالي مقابل جداول client.swf

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `data/swf-tables-utf8/RedWar_<name>_zh_CN.tsv` (43 ملف · نفس المحتوى بترميز UTF-8) |
| داتا المقارنة (شغلنا) | وصلتني كمرفقات: `building_levels-9e84d4bb.csv` · `units-eee5124b.csv` · `units_levels-6995dd8b.csv` · `defenses-19242746.csv` — **مساراتها في الريبو مش موجودة/مش متأكدة** |
| المخرج | `docs/diff-vs-swf.md` |
| الأمر/السكربت | `docs/analysis/scripts/compare_columns.py` + `docs/analysis/scripts/README.md` |
| ملفات اتولدت من التحليل ده | مفيش — التفاصيل الكاملة لكل خلية في نفس الملف |

**النتيجة الإجمالية:** بعد توحيد صيغة المقارنة (تحويل `|` لـ`,` في ملفاتنا، وتجاهل الفواصل البادئة)، عدد الخلايا اللي قيمتها مختلفة عن الـSWF = **61** من أصل 3,362 خلية مفحوصة.

## 1) فروق قيم حقيقية

| الملف | الصف | الليفل | العمود | القيمة عندنا | القيمة في SWF | مصدر SWF |
|---|---|---|---|---|---|---|
| building_levels.csv | MINE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | SPARE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | SPARE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Command Center | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | SPARE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | SPARE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | SPARE | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Scrap Metal | 1 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 8 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 9 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 10 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 11 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Tower of Pisa | 12 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Eiffel | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | BigBen | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | Liberty | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | RedSquare | 7 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 2 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 3 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 4 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 5 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 6 | `requires` | `` | `[]` | `requires` |
| building_levels.csv | StateBuilding | 7 | `requires` | `` | `[]` | `requires` |

**نوع الفرق الوحيد:** كل الـ61 خلية دي هي عمود `requires` في `building_levels.csv` مكتوب **فاضي** بدل `[]` (المباني اللي مش بتتطلب حاجة: Command Center، MINE، Scrap Metal، والـSPARE). مفيش أي رقم غلط في hp/تكاليف/وقت/سعة/إنتاج/إصلاح.

## 2) مشاكل صيغة (مش فروق قيم) لازم تتصلح في الـpipeline

| الملف | العمود | عدد الصفوف المتأثرة | المشكلة |
|---|---|---|---|
| `units.csv` | `hp` | 144/188 | الفواصل داخل القوائم اتحولت لـ`\|` |
| `units.csv` | `damage` | 142/188 | نفس الحكاية |
| `units.csv` | `range` | 182/188 | نفس الحكاية + فاصل بادئ (`\|330`) |
| `units.csv` | `cost_metal`/`cost_oil` | 143/188 | نفس الحكاية |
| `units.csv` | `upg_metal`/`upg_oil`/`upg_time`/`upg_academy_lv` | 139–143/188 | نفس الحكاية |
| `units.csv` | `speed`/`build_time` | 1/188 | فاصل بادئ |
| `defenses.csv` | `requires` | 115/115 | كل الصفوف `[[14\| 1\| 1]]` بدل `[[14,1,1]]` |
| `defenses.csv` | `cost_other` | 50/115 | `[10429\| 10]` بدل `[10429,10]` |
| `building_levels.csv` | `requires` | 61/575 | فاضي بدل `[]` |

## 3) صفوف ناقصة عن الـSWF (مقصودة أو لأ — لازم قرار)

الـSWF فيه **66** مبنى و**584** ليفل. شغلنا فيه **57** مبنى و**575** ليفل.

| id | الاسم في SWF | ليفلات | ليه مش عندنا |
|---|---|---|---|
| 27 | Outpost Command Center | 0 (مفيش costs) | مش واضح — بيتحط في القاعدة؟ |
| 8 | SPARE | 0 | خانة محجوزة (اسمها SPARE) |
| 12 | SPARE | 0 | خانة محجوزة (اسمها SPARE) |
| 15 | SPARE | 0 | خانة محجوزة (اسمها SPARE) |
| 16 | SPARE | 0 | خانة محجوزة (اسمها SPARE) |
| 18 | SPARE | 0 | خانة محجوزة (اسمها SPARE) |
| 32 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 33 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 34 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 35 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 36 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 37 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 38 | (اسم فاضي) | 0 | صف فاضي تمامًا |
| 39 | (اسم فاضي) | 0 | صف فاضي تمامًا |
