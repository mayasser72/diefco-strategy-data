# المهمات و`pveArmyPosition` — منين بييجوا

**آخر تحديث:** 2026-12-17 · **الحالة:** المهمات **محدَّدة المسار ومش متاحة** · `pveArmyPosition` **محسوم**

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| قارئ المهمات | `RedWar.pcode:5110–5114` (`TaskData.processData(config.taskData)`) |
| كلاس المهمات | `?-3eP?/TaskData.pcode` (٦٥٥ سطر) |
| إعلان الجداول الخارجية | `config.xml` — ١٣ جدول `Task`/`Quest`/`Mission` |
| `storageURL` | `http://100616028cdn-1251006671.file.myqcloud.com/100616028/res/20120522/` |
| قارئ الجيوش | `?-lF?/PVEArmyPositionReader.pcode:10 · 100 · 367` |
| المستهلك | `?-lF?/PVECustomSetReader.pcode:1128–1135 · :1497` |
| الجدول | `data/swf-tables-utf8/RedWar_pveArmyPosition_zh_CN.tsv` (2358 صف) |
| مخرج التحليل (هذا الملف) | `docs/analysis/missions-and-army-tables.md` |
| دليل خام | `evidence/missions-table-and-pvearmyposition.txt` (**113** سطر) |

---

## 1) المهمات: جدول حقيقي، خارجي، غير متاح

`RedWar.pcode:5110–5114` بينادي `TaskData.processData(config.taskData)`.
`config.xml` بيعلن `<asset name="taskData" value="${storageURL}config/Task_2019092901.dat"/>`.
الـ**٤٣** جدول المضمّنة في الـSWF (`RedWar_*_zh_CN`) **مفيهمش ولا جدول مهمات** — عدّ الأسماء بالكامل.

**١٣ جدول مهمات/كوست في `config.xml`:**

| الاسم | الملف |
|---|---|
| `taskData` | `config/Task_2019092901.dat` |
| `dailyTaskData` | `config/DailyTask_2020051801.dat` |
| `dailyTaskAddedData` | `config/DailyTaskAdded_2014032501.dat` |
| `GuildTaskBase` | `config/GuildTaskBase_2014121603.dat` |
| `GuidMission` | `config/GuildAtvQst_2017091401.dat` |
| `weekQuestData` | `config/WeekQuestData_2020112701.dat` |
| `battlePassTask` | `config/BattlePassTask_2020051101.dat` |
| `baseGuildTask` | `config/BaseGuildTask_2023071801.dat` |
| `christmasTask` | `config/ChristmasTask_2020081001.dat` |
| `fierceFightingTask` | `config/FierceFightingTask.dat` |
| `active_AutoTask` | `config/Active_AutoTask_2026063001.dat` |
| `activeSeaTreasureTask` | `config/ActiveSeaTreasureTask_2026072701.dat` |
| `activeQingTuanTask` | `config/ActiveQingTuanTask.dat` |

**صيغة المهمة:** `TaskData` بيقرا نفس صيغة `(...)` بتاعة الجداول المضمّنة (`?-3eP?/TaskData.pcode:172–227`)، ومعرّفات المهمات بتبدأ بـ`"Q"` (`:501`, `:512`) — زي خطوات التوتوريال `["Q1".."Q8","Q12"]`.

**المحاولة والنتيجة:** `curl` على `.../config/Task_2019092901.dat` → **http=403 size=0** · نفس الحاجة لـ`DailyTask_2020051801.dat` · Wayback CDX على `.../res/20120522/config*` → **٠ صفوف**.

**=> المهمات داتا مش محسوبة وقت التشغيل من `npcDefBase`. الجدول باسمه ومساره، والمحتوى مش متاح.**

## 2) `pveArmyPosition` = تشكيلة جيش العدو

**مفيش عمود إحداثيات في الـ٢٤ عمود** — الاسم مضلّل، ده **roster** مش تموضع.

| البند | القيمة |
|---|---|
| القارئ | `PVEArmyPositionReader.GetArmyListByArmyIdSet(armyId) : Array` (`?-lF?:367`) |
| المستهلك | `PVECustomSetReader` (`:1128–1135`، `:1497`) |
| الصفوف | **2358** |
| `id` (رقم الجيش) | **1081** قيمة مختلفة · المدى **1001 → 90031** |
| `type` (نوع الوحدة) | **72** قيمة مختلفة · المدى **2 → 142** |
| `num` | 0 → 20 |
| `level` | **1 → 10** (مستوى الوحدة) |
| `grade` | **فاضي في 2358/2358** |

**أعمدة التعزيز (`pec*`) — عدد الصفوف المليانة:**

| العمود | المعنى | مليان |
|---|---|---|
| `pecatk` | زيادة هجوم (مطلق) | 819 |
| `pecatkph` | زيادة هجوم % | 2330 |
| `pechp` | زيادة صحة (مطلق) | 819 |
| `pechpph` | زيادة صحة % | 2330 |
| `pecrange` | زيادة مدى | 589 |
| `pecrangeph` | زيادة مدى % | 2330 |
| `pecmvspeed` | زيادة سرعة حركة | 589 |
| `pecmvspeedph` | زيادة سرعة حركة % | 2330 |
| `pecturnspeed` | زيادة سرعة دوران | 589 |
| `pecturnspeedph` | زيادة سرعة دوران % | 2330 |
| `pecplanph` | زيادة ضرر ضد الطيران % | 940 |
| `pectankph` | زيادة ضرر ضد الدبابات % | 2330 |
| `pecarmyph` | زيادة ضرر ضد المشاة % | 2330 |
| `pecheroph` | زيادة ضرر ضد الأبطال % | 350 |
| `peccrt` | نسبة الكريتيكال | 1378 |
| `peccrtdmg` | ضرر الكريتيكال | 1378 |
| `peccrtdel` | تخفيف ضرر الكريتيكال | 1378 |
| `pecdmgdel` | تخفيف كل الضرر | 1378 |

**التقاطع مع الجداول التانية:** **٣٠٠** من الـ1081 في `pvpNpcArenaArmy` · **١٠** في `npcDefArmy` · **٠** في `npcGroupCustom`.
**=> الجدول مشترك بين PvE وساحة PvP، ومش تشكيلات `npcDefBase`.**
