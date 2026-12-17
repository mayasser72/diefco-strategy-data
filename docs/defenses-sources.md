# من فين بييجي كل عمود في defenses.csv

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `data/swf-tables/RedWar_buildingData_zh_CN.tsv` · `RedWar_mineData_zh_CN.tsv` · `RedWar_ConstTrapData_zh_CN.tsv` · `RedWar_ExplodeTrapData_zh_CN.tsv` |
| داتا المقارنة (شغلنا) | `defenses-19242746.csv` (115 صف) |
| المخرج | `docs/defenses-sources.md` |
| الأمر/السكربت | `docs/analysis/scripts/compare_columns.py` + `docs/analysis/scripts/README.md` |
| ملفات اتولدت من التحليل ده | `docs/diff-vs-swf.md` (عمود `requires`/`cost_other` بتاع defenses) |

| عمود defenses.csv | مصدره في SWF | الدليل |
|---|---|---|
| `id` | `buildingData.id` | مفتاح |
| `name` | `buildingData.name` | 100% مطابقة |
| `type` | `buildingData.type` (`tower`/`wall`/`trap`) | 115/115 |
| `level` | ترتيب العنصر في قوائم الليفل | مفتاح |
| `hp` | `buildingData.hp[]` (ليفل i) | 115/115 |
| `damage` | `buildingData.stats[].damage` | 115/115 |
| `range` | `buildingData.stats[].range` | 115/115 |
| `rate` | `buildingData.stats[].rate` | 115/115 |
| `splash` | `buildingData.stats[].splash` | 115/115 |
| `speed` | `buildingData.stats[].speed` | 115/115 |
| `cost_metal` | `buildingData.costs[].r1` | 115/115 |
| `cost_oil` | `buildingData.costs[].r2` | 115/115 |
| `cost_other` | `buildingData.costs[].r3` | 115/115 |
| `build_time` | `buildingData.costs[].time` | 115/115 |
| `requires` | `buildingData.costs[].re` | 115/115 |
| `repair_time` | `buildingData.repairTime[]` | 115/115 |
| `max_count_by_cc` | `buildingData.quantity[]` | 115/115 |

**تصحيح مهم:** الأعمدة القتالية للأبراج (`damage/range/rate/splash/speed`) **مش** في جدول منفصل — هي في عمود `stats` جوه `buildingData` نفسه (JSON لكل ليفل).

**فين بتدخل الجداول التلاتة التانية؟** `mineData` (id=5197) و`ConstTrapData` (id=5187) و`ExplodeTrapData` (id=5196) — كلها 6 ليفلات وبأعمدة `lv,name,description,upgrade,cost` بس، **من غير** أي hp/damage/range. يعني:
- `defenses.csv` الحالي **مش محتاجهم** لأي عمود من أعمدة القتال.
- اللي ناقص عندنا منهم: **أسماء وتكاليف ترقية/تصنيع الفخاخ الستة لكل نوع** (`upgrade` و`cost` = `{"r1":..,"r2":..,"time":..}`) + وصف كل ليفل. دي بيانات لسه مش عندنا في `defenses.csv`.
- المبنى اللي بيصنعهم: `id=61 Trap Factory` (special، 6 ليفلات) و`id=5 Mine Factory` (special، 6 ليفلات).
