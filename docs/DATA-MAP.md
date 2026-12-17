# DATA-MAP — خريطة الداتا الكاملة

**آخر تحديث:** 2026-12-17 · **المصدر الأم:** `source/client.swf`
ده المرجع الواحد: أي قطعة داتا في المشروع، مسارها الخام، مسار تحليلها، وحالتها. قبل أي تنفيذ، ابدأ من هنا.

**مفتاح الحالة:** `خام` = الملف الأصلي زي ما هو · `مستخرج` = اتفك وتطلّع في ملف · `متحلل` = فيه تحليل مكتوب · `مربوط` = اتوصل بغيره (اعتماد/مصدر) · `لسه` = ناقص.

---

## 1) الملفات الخام

| القطعة | المسار | الحجم/المحتوى | الحالة | ملاحظة |
|---|---|---|---|---|
| عميل اللعبة | `source/client.swf` | 12,120,873 بايت · CWS/zlib · SWF v11 · 5,659 tag · إطار واحد | **خام** | فك الضغط 21,120,610 بايت · `DoABC` واحد (13,158,056 بايت) |
| إعدادات التطبيق + سجل الموارد | `source/config.xml` | 38,938 بايت · 9 `<param>` · 11 `<url>` · 165 مدخل `resource` | **مستخرج** | الهوية: `Thor` 2.1.8 · `[qzoneuu]` · `zh_CN` |
| تعريف لوحات الواجهة | `source/dll.xml` | 398,598 بايت · **385 `<panel>`** كل واحد بـ`view src` + `<data>` | **خام** | فيه `&#x000A;` بيكسر XML الصارم — بيتقري بـregex |
| مجلد إعدادات إضافي | `source/config/` (مجلد) | **مش متأكد من محتواه** | **لسه** | لازم يتفتح ويتوثق |

## 2) جداول البيانات المضمّنة في العميل (43)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| الجداول كما هي في الـSWF (بايت مطابق: هيدر 4 بايت + GBK + tabs) | `data/swf-tables/RedWar_<name>_zh_CN.tsv` | **43 ملف** · `DefineBinaryData` ids 5168–5212 (5208 و5210 كود AS2 مش جداول) | **مستخرج** |
| نفس الجداول بترميز UTF-8 للقراءة | `data/swf-tables-utf8/RedWar_<name>_zh_CN.tsv` | 43 ملف | **مستخرج** |
| نسخة أقدم بنفس المحتوى بأسماء بدون بادئة | `data/<name>_zh_CN.tsv` | 43 ملف (شغل سابق) | **مستخرج · تكرار** |

> ✅ **قرار (2026-12-17 · عبر Main): التلات نسخ بتفضل، وكل واحدة ليها دور مكتوب.**
>
> | النسخة | الدور |
> |---|---|
> | `data/swf-tables-utf8/` | **المرجع الوحيد للقراءة** — كل التحليل بيقرا من هنا |
> | `data/swf-tables/` | **أرشيف البايتات الأصلية (GBK) — ميتقراش منه، وميتشالش** |
> | `research/origin/data/` | **أرشيف نسخة أقدم — متتقراش منه** |
>
> **السبب:** البايتات الأصلية مش بتتعوّض، والتكرار الموثّق أرخص من فقدان مصدر. **الدور مسجّل في `data/data-index.csv` عمود `role`.**

**فهرس الأعمدة والصفوف لكل جدول:** `docs/analysis/tables-schema.md` (43 جدول × الأعمدة كاملة).
**أهم 5 جداول:** `buildingData` (66×46) · `armyData` (188×59) · `techData` (941×17) · `npcDefBase` (835×88) · `npcDefArmy` (291×7).

> ⚠️ **قاعدة إلزامية: أي عمود في `armyData` بيتسقط وقت بناء أي CSV مشتق = أرقام غلط بعدها.**
> `armyData` **٥٩ عمود**؛ `data/units-full.csv` لازم يحمل **٣٢ عمود** منها. **`clipSize` = عمود ١٦** (`填装投射物数量(clipSize)【每次可发射子弹数量】`) · `fireRate` = ١٧ · `reloadTime` = ١٨ · `damage` = ١٩.
> العمود ده **سقط فعلًا مرة** من `units-full.csv` واتبنى عليه رقمان اتنشروا، واللي مسكه **وكيل تحقق مستقل**. **قبل ما ترفع أي جدول مشتق: عدّ الأعمدة وقارنها بالجدول الخام سطر بسطر.**

## 3) داتا شغلنا الحالية (المقارنة)

| القطعة | المسار | المحتوى | الحالة | ملاحظة |
|---|---|---|---|---|
| مستويات المباني | `building_levels.csv` — **مش في الريبو** (وصل كـ`building_levels-9e84d4bb.csv`) | 575 صف × 12 عمود · 57 مبنى | **مربوط** (مطابقة 100% مع `buildingData`) | ⚠️ مش مؤرشف في الريبو |
| الوحدات | `units.csv` — **مش في الريبو** (وصل كـ`units-eee5124b.csv`) | 188 صف × 23 عمود | **مربوط** (188/188) | ⚠️ مش مؤرشف |
| مستويات الوحدات | `units_levels.csv` — **مش في الريبو** (وصل كـ`units_levels-6995dd8b.csv`) | 1,484 صف × 12 عمود | **مربوط** (1484/1484) | ⚠️ مش مؤرشف |
| الدفاعات | `defenses.csv` — **مش في الريبو** (وصل كـ`defenses-19242746.csv`) | 115 صف × 17 عمود | **مربوط** (115/115) | ⚠️ مش مؤرشف |

**مطابقة الأعمدة عمود بعمود:** `docs/column-mapping.md` · **الفروق:** `docs/diff-vs-swf.md` (61 خلية، كلها `requires` فاضي بدل `[]`).

## 4) التحليل

| القطعة | المسار | إيه فيه | الحالة |
|---|---|---|---|
| التقرير الكامل | `docs/analysis/game-tree.md` | هوية اللعبة · الشجرة · الجداول · الاعتماد · تسلسل اللعب · المخالفات · حدود التحليل | **متحلل** |
| شجرة الـclasses | `docs/analysis/classes-tree.txt` | 5,043 سطر · 4,436 class · 583 package · بترتيب التعريف في الـABC | **متحلل** |
| مخطط الجداول | `docs/analysis/tables-schema.md` | 43 جدول · أعمدة كاملة + عدد الصفوف | **متحلل** |
| اعتماد المباني | `docs/analysis/building-deps.txt` | 66 سطر · `re` لكل مبنى + تكلفة الليفل الأول + عدد الليفلات | **مربوط** |
| موارد السيرفر | `docs/analysis/resource-list.txt` · `docs/server-tables.md` | 165 مدخل `name:version` | **مستخرج** (الملفات نفسها **لسه**) |
| مطابقة الأعمدة | `docs/column-mapping.md` | 4 ملفات × كل عمود: مصدره في الـSWF ونسبة التطابق | **مربوط** |
| الفروق | `docs/diff-vs-swf.md` | 61 خلية + 8 مشاكل صيغة + 9 صفوف ناقصة | **متحلل** |
| صفوف SPARE | `docs/spare-rows.md` | 13 صف مش مباني (5 SPARE + 8 فاضية) | **متحلل** |
| مصادر أعمدة الدفاعات | `docs/defenses-sources.md` | كل عمود ← عمود الـSWF | **مربوط** |
| لوحات الواجهة | — | 385 `<panel>` في `source/dll.xml` | **لسه** (مفيش تحليل لسه) |
| شاشات/رموز العميل | — | 700 رمز في `SymbolClass` | **لسه** |

## 5) الثغرات (اللي لسه مش عندنا)

| # | الناقص | الحجم | ليه مهم | البداية |
|---|---|---|---|---|
| 1 | **جداول السيرفر** | **165 مدخل** (`name:version`) | دي اللي فيها الموديولات/الجداول اللي مش في العميل | `docs/server-tables.md` — القايمة كاملة بالأسماء والنسخ |
| 2 | **ربط class ← جدول** | 4,436 class | «مين بيقرأ إيه» — محتاج تفكيك bodies الـAS3 | `docs/analysis/game-tree.md` §6 |
| 3 | **منطق التوتوريال/تسلسل البناء البرمجي** | — | التسلسل الحالي مستنتج من الجداول (`re`, `tutstage`) مش من الكود | نفس المرجع |
| 4 | **385 لوحة UI** | 385 panel | شجرة الشاشات الحقيقية + شروط ظهورها | `source/dll.xml` |
| 5 | **أرشفة الأربع CSVs** | 4 ملفات | قاعدة «كل رقم له مصدر» بتتكسر لو مش مؤرشفة | ترفع في `data/` أو `buildings/`/`units/`/`defenses/` |
| 6 | **فروق صيغة في شغلنا** | 8 أعمدة | الفواصل اتحولت لـ`|` في `units.csv` و`defenses.csv` — بتكسر أي قراءة آلية | `docs/diff-vs-swf.md` §2 |
| 7 | **محتويات `source/config/`** | مجلد | مش متوثقة | فتحه وتوثيقه |
| 8 | **جداول الفخاخ الثلاثة كنصوص** | 3 جداول × 6 ليفلات | أسماء/وصف/تكاليف ترقية وتصنيع الفخاخ — مش في `defenses.csv` | `docs/defenses-sources.md` |

## 6) إزاي تضيف قطعة جديدة (نفس القاعدة)

1. حِط الخام في مكانه: `source/` للأصول، `data/` للجداول المستخرجة.
2. أي ملف تحليل بتنشئه **يفتح بجدول «مسارات المصدر والمخرج»**: الخام · المخرج · السكربت/الأمر · الملفات اللي اتولدت منه.
3. سجّل القطعة هنا في القسم المناسب (ومسارها في العمودين).
4. الحالة لازم تكون واحدة من الخمسة، ومفيش «خلص» من غير مسار خام يثبت الرقم.

---

## 7) إضافة 2026-12-17 (بلوكات ١–٤)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| ربط المعرّفات | `docs/analysis/id-links.md` + `data/unit-sounds.csv` · `data/unit-portraits.csv` · `data/projectile-art.csv` | 233 صوت `units_<type_id>_<n>.wav` (26 type_id) · 27 بورتريه · 34 فن طلق · 4 قوالب تسمية | **مربوط** |
| جدول الوحدات الكامل | `data/units-full.csv` (188 × 32) · `data/unit-type-ids.csv` (188 × 16) | `type_id` · اسم · مجموعة · سعر · وقت · مبنى التدريب (مستنتج) · متطلبات · تغطية صوت/صورة | **مربوط** |
| تبعيات بناء→بناء | `data/deps-building-to-building.csv` | 548 حافة على 569 ليفل · 13 نوع هدف · Command Center هدف 462 حافة | **مربوط** |
| تبعيات بحث→بناء | `data/deps-research-to-building.csv` | 12 تقنية · 940 صف · `techCenterLevel` ∈ {1,2,4,6,8,10} | **مربوط** |
| خريطة الأصول | `docs/analysis/asset-map.md` + `data/asset-symbols.csv` · `data/building-hit-clips.csv` | 700 رمز · 48 كلاش `building<id>hit` (صفر يتيم) · 12 بصمة مساحة · 241 wav | **مربوط** |
| شجرة الشاشات | `docs/analysis/ui-panels.md` + `data/ui-panels.csv` | 385 لوحة · 347 رقم فريد · 26 مكرر · 95 بـ`view src` · 367 بنافذة وقت | **متحلل** |
| بنية PvE | `docs/analysis/pve-structure.md` + `data/pve-missions.csv` · `data/pve-placements.csv` · `data/pve-army-position.csv` | 835 مهمة × 80 درجة · 63,420 خانة · 80 قاعدة NPC · 291 توزيع · 2,358 تعديل | **مربوط** |
| حاجز تفكيك AS3 | `docs/analysis/as3-blocker.md` | 7 محاولات موثقة + السبب الجذري (1 vCPU · 1 GB RAM · ABC 13.2 ميجا) | **حاجز مسجّل** |
| بلوبات مشفّرة | — | **مفيش**: إنتروبيا 2.82–6.15 · 43/43 GBK OK · `encrypt=false` | **خلص** |

---

## 8) إضافة 2026-12-17 (بلوك ٥ — فك الـAS3 وتصحيح القتال)

**الحاجز اتكسر:** FFDec قدر يفك الـpcode على بيئة 1.9 جيجا:
`java -Xmx1500m -jar ffdec.jar -format script:pcode -export script /tmp/pcode source/client.swf`
→ **3,122 كلاس من 4,436** اتفكّوا (70%)، والـpcode فيه أسماء الخصائص والدوال كاملة.

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| معادلة الضرر | `docs/analysis/combat-formula.md` | `max(1, ceil(damage × projectile.armorTypeN))` · `N` من `target.armorType` (1/2/3/غير كده) · `damage` = 10 مستويات | **مربوط** |
| جدول مضاعفات المقذوفات | `data/projectile-data-code.csv` (53 × 12) | `armorType1..4` · `splashRadius` · `maxHealth` · `damageType` · `speed` | **مربوط** |
| مقاس الأرض | `docs/analysis/building-footprint.md` | 12 بصمة · الربط بـ`_footprint.width` مش بعمود `size` · 13/58 مبنى ليهم بصمة | **مربوط** |
| مصدر الخريطة | `docs/analysis/pve-map-source.md` | `PVEBattleMap.swf` خارجي على `_storageURL` · صفر إحداثيات في الجداول | **حاجز مسجّل** |
| **تصحيح** | `docs/analysis/combat-model.md` §التصحيح | `armyData.strengths` **مش** جدول الضرر — مدخل مهارات الأبطال فقط | **مصحَّح** |
| **رفض** | — | بناء الموبايل/AIR مرفوض نهائيًا بقرار محمد — **مفيش أي استنتاج منه في المشروع** | **مرفوض** |

**ثغرة معروفة:** 1,314 كلاس لسه مش مفكوك (30%) — فيهم غالبًا تطبيق بافات `pec*` و`damagefix` وعمود `-dps` المحسوب.

### 8.1) تصحيح مقاس الأرض (2026-12-17 — بلوك ٦)

`_footprint` **مش** من الداتا ومش من السبرايت: كل كلاس `Building<N>` في `?_-6fk?` بيعيّن
`new flash.geom.Rectangle(0, 0, W, H)` **ثابت في الكود** (مثال `Building4.pcode:96` = 100×100).
سلسلة الـ12 بصمة في `_-6Bp()` (`?_-6fk?/?_-3qS?.pcode:25665`) بتختار **الماركر المرئي** من عرض الـRectangle، مش المقاس المنطقي.

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| جدول الأرض من الكود | `data/building-footprint-code.csv` (58 كلاس) | `class · type · super · rect · own/inherited` | **مربوط** |
| تصحيح `size` | `docs/analysis/building-footprint.md` §4 | `size` ≠ الأرض: Wall 50→20×20 · Mortar 64→70×70 · Bunker 120→100×100 · War Room 120→130×130 | **مصحَّح** |
| الأربعة المطلوبين | نفس الملف §4 | Heroes Center 130×130 · War College 130×130 · Trap 70×70 · **SlaveRoom مفيش** | **مربوط / ثغرة** |
| وراثة `§_-1IR§` | `?_-1IR?.pcode:191,238` | 280×160 أو 160×160 **شرطي** — Airfield (13) وBarracks (29) بيورثوها | **مفتوح** |

### 8.2) معدل الإطارات · إحصائيات المبانى · DPS (بلوك ٧)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| معدل الإطارات | `docs/analysis/combat-formula.md` §8.1 | `frame_rate = 40.0` من أوفست **9..10** (`00 28`) بعد فك `CWS` | **مربوط** |
| إحصائيات قتال المبانى | `data/building-stats.csv` (**181** صف) | `buildingData` عمود 28 `战斗相关(stats)_二期` = JSON لكل مستوى: `damage · rate · range · splash · speed` · **11 مبنى** (10 بيضربوا + Bunker) | **مربوط** |
| صيغة عرض DPS للمبانى | `combat-formula.md` §8.2 | `int(damage × 40 ÷ rate)` — `?_-1Oc?:5785–5797` · `rate` **مش بيتحوّل** | **مربوط** |
| حلقة طلق الوحدات | `combat-formula.md` §8.3 | `int(_frame % int(fireRate/(7/10)))==0 && _fired<clipSize` · `reload = int(reloadTime×10/7)` · `?_-6XM?:21358–21526` | **مربوط** |
| تحويل المقياس | نفس الملف | `frames = int(value × 10/7)` — `_-75a = SecNum(7)` (`?_-3Oi?:1861`) | **مربوط** |
| DPS الوحدات | `data/unit-dps-inferred.csv` (**142** وحدة) | `damage × clipSize × 40 ÷ (clipSize×interval + reload)` | **CODE** (قفل §9: `_-5id` ∈ {1,2} · الدورة = burst + reload) |

### 8.3) تغطية الكلاسات · الذكاء الاصطناعي · الموجات (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| قائمة الكلاسات الكاملة | `/tmp/as3list.txt` (**4,436** سطر) | `java -Xmx1500m -jar /tmp/ffdec/ffdec.jar -dumpAS3 /downloads/client-42f5b7f9.swf` | **مربوط** |
| خريطة التغطية | `data/class-coverage.csv` (**583** باقة) | `package · classes · decompiled · missing · pct` — 3,183/4,436 = **71.8%** · **1,253** ناقص | **مربوط** |
| تغطية باقات اللعب | `docs/analysis/ai-and-waves.md` §1 | صفر ناقص في `_-2ID` · `_-7Hg` · `_-6fk` · `_-md` · `_-5bq` · `GLOBAL` · `BASE` · `TimerManager` · `ConfigDecoder` | **مقفول** |
| اختيار هدف الوحدة | `ai-and-waves.md` §2 | `FindUintTargets(unit, int)` — `?_-17q?.pcode:1521` · المُنادي `?_-6XM?:29741` · **مدى البحث = `_-2Q8 × 1.2`** (`29717–29730`) | **CODE** |
| مرشّحات الهدف | نفس الملف | حيّ · مش نفسه · الطرف المقابل · `canTargetAir`/`canTargetLand` مقابل `unitData.air` · الفئة `_-7I9`/`_-4qh`/`_-pN`/`_-3sq`/`_-5iU` · `GLOBAL._mode` = `build`/`pveFight` | **CODE** |
| **مفيش مسافة** | نفس الملف | صفر مقارنة مسافة في الدالة → الهدف **أول مطابق بالترتيب، مش الأقرب** | **CODE** |
| بنية الموجة | `?_-0yv?/NPCDefBaseData.pcode:75,410–414` | **`maxWave = npcList.length`** — عدد الموجات = طول مصفوفة السيرفر | **CODE** |
| عنصر الموجة | `?_-0yv?/NPCDefNPCData.pcode:24–30` | `id · index · reward:NPCDefGiftData · amryList:Vector.<NPCDefArmyData>` | **CODE** |
| مكافأة الموجة | `?_-0yv?/NPCDefGiftData.pcode:49–79` | `metal · oil · credit · honor · feats · armyId1/count1 · armyId2/count2 · itemId1..3` | **CODE** |
| جيش الموجة | `?_-0yv?/NPCDefArmyData.pcode:57–71` | `id · armyType · npc · enemyId · count · x · y · time` (**8** حقول — الـTSV فيه 7، ناقص `armyType`) | **CODE** |

### 8.4) حالات اللعبة وعدّادات الوحدة (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| `GLOBAL._mode` | `docs/analysis/game-states.md` | **٩ قيم**: `build` · `attack` · `pveFight` · `PVEBattleView` · `GVGBattleView` · `guildBattleView` · `countryView` · `RegionCountryView` (+`defaults`) — getter `GLOBAL.pcode:2785` · setter `:2810` · الحقل الخلفي `_-69a` | **مربوط** |
| سير الحالات | `game-states.md` §3 | `countryView → build → attack → pveFight/PVEBattleView → guildBattleView/GVGBattleView` — الـsetter بيخزّن نص بس، مفيش آلة حالات | **مقفول** |
| عدّادات الوحدة | `game-states.md` §4 | `_-55I:Boolean` (`_-6XM?:261`) · `_-27g:int` (`:353`, عدّاد `−1` و`−4`) · `_-3WG:int` (`:337`, عدّاد `−1`) — فلتر الهدف بيطلب `_-3WG == 0` (`?_-17q?:2056`) | **CODE** |
