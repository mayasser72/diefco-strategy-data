# مطابقة الأعمدة: شغلنا مقابل جداول client.swf

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `data/swf-tables-utf8/RedWar_<name>_zh_CN.tsv` (43 ملف · نفس المحتوى بترميز UTF-8) |
| داتا المقارنة (شغلنا) | وصلتني كمرفقات: `building_levels-9e84d4bb.csv` · `units-eee5124b.csv` · `units_levels-6995dd8b.csv` · `defenses-19242746.csv` — **مساراتها في الريبو مش موجودة/مش متأكدة** |
| المخرج | `docs/column-mapping.md` |
| الأمر/السكربت | `docs/analysis/scripts/compare_columns.py` + `docs/analysis/scripts/README.md` |
| ملفات اتولدت من التحليل ده | `docs/diff-vs-swf.md` (نِسَب التطابق وأرقام الفروق) |

المقارنة **قيمة بقيمة** على كل صف، مش بالاسم. نسبة التطابق = عدد الخلايا المتطابقة ÷ عدد الصفوف. الأعمدة اللي مالهاش مصدر مكتوب عليها «من عندنا».

## building_levels.csv ↔ RedWar_buildingData_zh_CN (0 صف)

| عمود عندنا | المصدر في SWF | نسبة التطابق |
|---|---|---|
| `name` | **من عندنا** (مفيش عمود مقابل) | 0% |
| `hp` | `hp[]` | 100.0% (575/575) |
| `metal` | `costs[].r1` | 100.0% (575/575) |
| `oil` | `costs[].r2` | 100.0% (575/575) |
| `other` | `costs[].r3` | 100.0% (575/575) |
| `build_time_sec` | `costs[].time` | 100.0% (575/575) |
| `requires` | `costs[].re` | 89.4% (514/575) |
| `capacity` | `capacity[]` | 100.0% (575/575) |
| `produce` | `produce[]` | 100.0% (575/575) |
| `repair_time` | `repairTime[]` | 100.0% (575/575) |

## defenses.csv ↔ RedWar_buildingData_zh_CN (0 صف)

| عمود عندنا | المصدر في SWF | نسبة التطابق |
|---|---|---|
| `name` | **من عندنا** (مفيش عمود مقابل) | 0% |
| `type` | `type` | 100.0% (115/115) |
| `hp` | `hp[]` | 100.0% (115/115) |
| `damage` | `stats[].damage` | 100.0% (115/115) |
| `range` | `stats[].range` | 100.0% (115/115) |
| `rate` | `stats[].rate` | 100.0% (115/115) |
| `splash` | `stats[].splash` | 100.0% (115/115) |
| `speed` | `stats[].speed` | 100.0% (115/115) |
| `cost_metal` | `costs[].r1` | 100.0% (115/115) |
| `cost_oil` | `costs[].r2` | 100.0% (115/115) |
| `cost_other` | `costs[].r3` | 100.0% (115/115) |
| `build_time` | `costs[].time` | 100.0% (115/115) |
| `requires` | `costs[].re` | 100.0% (115/115) |
| `repair_time` | `repairTime[]` | 100.0% (115/115) |
| `max_count_by_cc` | `quantity[]` | 100.0% (115/115) |

## units_levels.csv ↔ RedWar_armyData_zh_CN (0 صف)

| عمود عندنا | المصدر في SWF | نسبة التطابق |
|---|---|---|
| `name` | **من عندنا** (مفيش عمود مقابل) | 0% |
| `group` | `group` | 100.0% (1484/1484) |
| `hp` | `maxHealth[]` | 100.0% (1484/1484) |
| `damage` | `damage[]` | 100.0% (1484/1484) |
| `cost_metal` | `productionCostR1[]` | 100.0% (1484/1484) |
| `cost_oil` | `productionCostR2[]` | 100.0% (1484/1484) |
| `upg_metal` | `upgradeCostR1[]` | 100.0% (1484/1484) |
| `upg_oil` | `upgradeCostR2[]` | 100.0% (1484/1484) |
| `upg_time` | `upgradeTime[]` | 100.0% (1484/1484) |
| `upg_academy_lv` | `upgradeAcademyLevel[]` | 100.0% (1484/1484) |

## units.csv ↔ RedWar_armyData_zh_CN (0 صف)

| عمود عندنا | المصدر في SWF | نسبة التطابق |
|---|---|---|
| `name` | **من عندنا** (مفيش عمود مقابل) | 0% |
| `group` | `group` | 100.0% (188/188) |
| `useable` | `useable` | 100.0% (188/188) |
| `pop` | `storage` | 100.0% (188/188) |
| `hp` | `maxHealth[]` | 100.0% (188/188) |
| `speed` | `maxSpeed` | 100.0% (188/188) |
| `damage` | `damage[]` | 100.0% (188/188) |
| `range` | `attackRange[]` | 100.0% (188/188) |
| `fire_rate` | `fireRate` | 100.0% (188/188) |
| `reload` | `reloadTime` | 100.0% (188/188) |
| `cost_metal` | `productionCostR1[]` | 100.0% (188/188) |
| `cost_oil` | `productionCostR2[]` | 100.0% (188/188) |
| `build_time` | `productionTime` | 100.0% (188/188) |
| `upg_time` | `upgradeTime[]` | 100.0% (188/188) |
| `upg_metal` | `upgradeCostR1[]` | 100.0% (188/188) |
| `upg_oil` | `upgradeCostR2[]` | 100.0% (188/188) |
| `upg_academy_lv` | `upgradeAcademyLevel[]` | 100.0% (188/188) |
| `air_type` | `air` | 100.0% (188/188) |
| `can_hit_air` | `canTargetAir` | 100.0% (188/188) |
| `can_hit_land` | `canTargetLand` | 100.0% (188/188) |
| `armor` | `armorType` | 100.0% (188/188) |
| `requires` | `requires` | 100.0% (188/188) |

