# صفوف SPARE / الفاضية في RedWar_buildingData_zh_CN

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `data/swf-tables/RedWar_buildingData_zh_CN.tsv` |
| المخرج | `docs/spare-rows.md` |
| الأمر/السكربت | `docs/analysis/scripts/compare_columns.py` (نفس قارئ الجدول) · الخطوات في `docs/analysis/scripts/README.md` |
| ملفات اتولدت من التحليل ده | `docs/analysis/building-deps.txt` (66 سطر · كل المباني بليفلها الأول) |

المصدر: `buildingData` (DefineBinaryData id=5193). الأعمدة: id, name, type, size, tutstage, group, order, costs.

| id | name | type | size | tutstage | group | order | costs |
|---|---|---|---|---|---|---|---|
| 8 | SPARE | special | 120 | 200 | 0 | 0 | فاضي |
| 12 | SPARE | special | 80 | 0 | 0 | 0 | فاضي |
| 15 | SPARE | special | 200 | 50 | 2 | 6 | فاضي |
| 16 | SPARE | special | 80 | 0 | 2 | 2 | فاضي |
| 18 | SPARE | wall | 50 | 200 | 3 | 7 | فاضي |
| 32 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 33 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 34 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 35 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 36 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 37 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 38 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |
| 39 | (فاضي) | special | (فاضي) | 200 | 2 | 4 | فاضي |

**إجمالي 13 صف مش مباني:** 5 باسم SPARE + 8 بدون اسم. كلهم `costs` فاضي و`hp` فاضي.
عدد الـSPARE بالاسم = **5** (ids 8,12,15,16,18) — والباقي 8 صفوف (32–39) فاضية الاسم خالص.
