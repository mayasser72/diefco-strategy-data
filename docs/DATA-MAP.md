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

> **تكرار لازم يتقرر:** عندنا نفس الـ43 جدول في مكانين (`data/swf-tables/` و`data/`). التوصية: `data/swf-tables/` هو المرجع (بايتات أصلية)، و`data/*.tsv` تتحول لنسخة مشتقة أو تتشال. **محتاج قرار من محمد.**

> ✅ **قرار (2026-12-17 · عبر Main) — بيقفل السؤال اللي فوق: التلات نسخ بتفضل، وكل واحدة ليها دور مكتوب.**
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
| 6 | **فروق صيغة في شغلنا** | 8 أعمدة | الفواصل اتحولت لـ`\|` في `units.csv` و`defenses.csv` — بتكسر أي قراءة آلية | `docs/diff-vs-swf.md` §2 |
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

### 8.5) الاقتصاد وبدء الهجوم (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| تكاليف ترقية المبانى | `data/building-costs.csv` (**569** صف · **51** مبنى · حتى 27 مستوى) | من عمود `costs` (عمود **14**): `metal_r1` · `oil_r2` · `items_r3` · `time_sec` · `req_re` = `[مبنى، عدد، مستوى]` | **مربوط** |
| إنتاج الموارد | `data/building-production.csv` (**24** صف · **مبنيين** بس) | `produce` ÷ `cycle_sec` × 3600 = `per_hour` · + `capacity`. Metal Factory L1 = **2,160/س** · L12 = **40,080/س** | **مربوط** |
| بدء الهجوم | `?_-4FE?/?_-35J?.pcode:1785` | `startAttack(param1:NPCActivityData)` — حارس `_-6jq` → `_-40M=param1` → `_-531(param1)`. المُنادي `?_-4xm?:2397` | **CODE** |
| «العدو يبني ولا يهجم» | — | **مفيش AI اقتصادي للعدو**: صفر كود بناء عند NPC · الموجات بفواصل ثابتة (`npcDefArmy.time`) · الـAI الوحيد = اختيار هدف الوحدة | **مقفول** |
| العدّادات | `game-states.md` §4 + `?_-3qS?:8974–9044` | `_-3WG` = `SecNum` بعدّاد `Get()`/`Add(-1)` وحدث عند الصفر · `_-27g` عدّاد (−1 و−4) · `_-55I` علم Boolean | **CODE (المعنى الدقيق مفتوح)** |

### 8.6) ثوابت الأنواع والفئات (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| أسماء أنواع الوحدات | `data/unit-type-ids-named.csv` (**60** صف) | من `?_-2ID?/?_-3Oi?.pcode:123–387`: `UNIT_VEHICLE_TANK1..3` = **14/15/16** · `UNIT_AIR_CHOPPER1..2` = **24/25** · `UNIT_AIR_PLANE1..3` = **26/27/29** · `UNIT_HERO1` = **28** · `T90TANK`=79 · `T99TANK`=90/91/92 · `LEVIATHAN_H1N1`=111/138/139 · `HORSE_H1N1`=140/141 · `UNIT_HERO100..141` = **1100..1141** | **CODE** |
| فئات الوحدات (٥) | `?_-3Oi?.pcode:391–399` | `_-7I9`=**1** · `_-4qh`=**2** · `_-2X2`=**3** · `_-1JX`=**4** · `_-2jm`=**5** — تطابق عمود `group` في `armyData` (1 مشاة · 2 مدرعات · 3 جو · 4 بطل أرضي · 5 بطل جوي) | **CODE** |
| نوع الحركة (٣) | `?_-3Oi?.pcode:401–405` | `_-4w9`=0 · `_-4FW`=1 · `_-72-`=2 — تطابق عمود `air` (0 أرضي · 1 جوي متحرك · 2 جوي غير متحرك) | **CODE** |
| ثوابت 61–64 | `?_-3Oi?.pcode:407–413` | `_-2fj`=61 · `_-4ZX`=**62** · `_-35l`=**63** · `_-2nA`=64 — أرقام تطابق معرّفات مبانى؛ **الاستخدام مش مقروء** (مش مثبت إنها الفخاخ) | **مفتوح** |

### 8.7) المبانى اللي بتضرب (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| المبانى اللي بتضرب | `data/building-fire-buildings.csv` (**11** صف) | `id · name · L1_damage/rate/range/splash/speed · levels · class_file · fire_line` — 20 Mortar · 21 Gun Turret · 22 Bunker (بلا ضرر) · 23 Laser · 25 Tesla · 41 Yellow_Gnu · 43 Mortar · 44 Gun Turret · 53 LaserTower · 54 Mortar · 60 French Cannon | **مربوط** |
| `Fire` الأساسية | `?_-6fk?/?_-1il?.pcode:5071` | **فاضية** — `returnvoid` بس (سطور 5087–5089). **مفيش هجوم مبنى عام**: كل مبنى بيعمل override لوحده | **CODE** |
| مثال override | `?_-6fk?/Building25.pcode:602` | `callsupervoid Fire` (652) → `setproperty _target = param1` (665) → `if(_-7J2==0){ _-7J2=1; SOUNDS.Play("lightningstart") }` (675–689) | **CODE** |
| وراثة المبانى | `?_-6fk?/Building23.pcode:14` | `public class Building23 extends _-1il` — يعني `_-1il` هو **كلاس قاعدة المبنى** (فيه كل التلميحات والترقية)، مش كلاس واجهة | **مصحَّح** |
| مؤشر المدى | `?_-1il?.pcode:5154–5200` | `width = _range × 2` · `height = _range ÷ 0.707` — **بيضاوي أيزومتريك** (0.707 = cos 45°) | **CODE** |

### 8.8) تسلسل طلق المبانى (بلوك ٨)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| قتال المبانى | `docs/analysis/building-combat.md` | `Fire` الأب فاضية (`?_-1il?:5071` · 5087–5089) · كل مبنى override لوحده · تسلسل `Building21.fire2` (`:394`): موضع الهدف `_y − _height` (443–455) · **فوهة +35,+35** (456–473) · `atan2` زاوية (474–487) · `setlocal6 = 32` | **CODE** |
| تحويل الإحداثيات | `?_-3pZ?/?_-5fI?:1859` → `?_-51Z?/?_-73m?:3293` | `_-3i7(x,y):Point` = `_-73m._-00r(x,y)` — بيبدأ بـ **× 0.5** (إسقاط أيزومتريك) · **المصفوفة الكاملة مفتوحة** | **جزئى** |
| مؤشر المدى | `?_-1il?:5154–5200` | `width = range × 2` · `height = range ÷ 0.707` — **بيضاوي أيزومتريك** | **CODE** |
| Tesla Coil | `Building25.pcode:675–689` | `SOUNDS.Play("lightningstart")` + `_target = param1` | **CODE** |

### 8.9) القاعدة الابتدائية والتعليم (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| مخطط القاعدة الابتدائية | `data/tutorial-base-layout.csv` (**26** صف) + `docs/analysis/tutorial-and-starting-base.md` | من نص JSON في `TUTORIAL.pcode:665` (١٬٣٥٣ حرف): **20** جدار (`t=17`) · Command Center (`t=14`) · Metal Factory (`t=1`) · Oil Pump (`t=2`) · Power Plant (`t=6`) · Barracks (`t=29`, `rally=[187,193]`) · War Room (`t=11`) — بإحداثيات `X/Y` | **CODE** |
| تسلسل التعليم | `TUTORIAL.pcode:249–258` | `_-0V2` = `["Q1".."Q8","Q12"]` — **٩** خطوات (مفيش Q9/Q10/Q11) | **CODE** |
| أعلام التعليم في القتال | `?_-2ID?/?_-3Oi?.pcode:1723,1743,7441,7476` + `TUTORIAL:3252,3441` | `blockattackingbuildings` · `nurfenemy` · `blockselect` · `blockorders` · `readyToBuildJiQiangTa` · `hintClickJiQiangTa` | **CODE** |
| سقف الموجات | `?_-md?/?_-4xm?.pcode:404` | `_-1rw(int = -1) : int` بيرجّع **60** (498) أو **70** (510) أو **80** (515) — و`maxWave = Math.min(ده, maxWave السيرفر)` | **CODE** |

### 8.10) واجهة محرك المعركة (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| واجهة المحرك | `data/battle-engine-api.csv` (**60** دالة) | من `?_-2ID?/?_-3Oi?.pcode` (33,326 سطر): `Setup()` **8125** · `Tick(Event)` **21552** · `_-3mR(x,y,type,team,…)` **16492** (توليد وحدة) · `_-GV(...) : _-4Th` **17176** · `FindTargets(int,Bool,Bool,int,int,int,Bool,int=0,unit=null)` **18288** · `Order(building,unit,Point,Function) : Boolean` **25209** · `Select` **24011** / `Deselect` **25057** · `Export(Bool,Bool) : Array` **27070** · `GetProperty(id,name,level,…)` **2367** · `Clear` **29209** / `Check() : String` **29446** | **CODE** |
| السجل المركزي | `?_-3Oi?.pcode:455` | `public static var _units:Vector.<§_-6XM§>` — كل وحدات المعركة، الطرفين؛ عليها بيلف `FindUintTargets` | **CODE** |
| صورة المحرك | — | `Setup → _-3mR (توليد) → Tick (كل فريم) → FindUintTargets/FindTargets (هدف) → Order (أمر) → Fire (مقذوف) → max(1,ceil(dmg×armorN))` | **مقفول** |

### 8.11) الليستة اللي بيختار منها الهدف + شيتات الوحدات (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| ليستة الهدف | `?_-3Oi?.pcode:455` | `public static var _units:Vector.<§_-6XM§>` — اللف عليها مباشرة في `?_-17q?:1650–1660` · **مفيش sort** · مفيش نسخة | **CODE** |
| مين بيملاها | `?_-3Oi?.pcode:16645–16647` | `_units.push(unit)` جوه `_-3mR(x,y,type,team,…)` (تعريفها `:16492`). وفيها ٣ مصفوفات: `_-5Pc` (16627) · `_-7V7` (16633) · `_units` (16645) | **CODE** |
| مين بيشيل | `?_-3Oi?.pcode:22015–22018` | `_units.splice(index, 1)` عند الموت | **CODE** |
| فهرس إطار الشيت | `docs/analysis/sprite-sheets.md` | **من اسم الإطار** مش من الصف: `?_-7WD?:1426–1433` → `int(name.split(".")[0])` · `:1447–1450` → `_-1oU[الفهرس]` · `:2488–2502` → `_-4tM[anim][dir−1][frame−1]` · `rows` (`_-6da`) مستخدم في **مكان واحد** `:974` كحدّ حلقة | **CODE** |
| مانيفست ناقص | `art/units/manifest.json` | الكود بيقرأ **10** مفاتيح والمانيفست فيه **6**: الناقص `sets · firerows · centerX · centerY · trans · trans1 · fireAnimSkip` (`?_-7WD?:365–461`) | **ثغرة** |
| أدلة للرفع | `evidence/` | `target-selection-FindUintTargets.txt` · `units-list-fill-and-remove.txt` · `sprite-frame-index-from-names.txt` | **جاهزة** |

### 8.12) تصحيح جذري: `cols` = اتجاهات · `rows` = فريمات · **مفيش قلب** (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| معادلة الاتجاه | `?_-7WD?.pcode:2404–2447` | `direction = int( _-05h(angle − 45) × loopLength ÷ 360 )` — `pushbyte 45` في **2414** · `pushshort 360` في **2440** | **CODE** |
| عدد الاتجاهات | `?_-7WD?:322–325` + `?_-4cq?/?_-00C?:636–646` | `loopLength = manifest.loopLength`، **ولو صفر → `cols`** (`_-1EN`) | **CODE** |
| البحث | `?_-7WD?:2488–2496` | `_-4tM[0][animation−1][direction−1]` | **CODE** |
| **مفيش قلب أفقي** | — | **110** موضع كتابة `scaleX` في 3,122 ملف · **صفر بقيمة سالبة** · في `?_-6XM?`: **2296**=0.92 · **2315**=0.75 · 36453=0.8 — كلها مساوية لـ`scaleY` (تكبير متساوي) | **CODE** |
| مفيش تايم‑لاين | `?_-2ID?` | **صفر** `gotoAndStop` — الشيت `BitmapData` بمستطيلات | **CODE** |
| Hercules | `sheet_Hercules.png` 2624×910 | `cols=32` اتجاه × `rows=14` فريم = 448 · **14 صف = 14 فريم مش 14 حالة** | **CODE** |
| دليل | `evidence/sprite-direction-and-flip.txt` | سطور 2400–2450 · 2486–2500 · 315–335 · 636–646 · 2285–2320 خام | **جاهز** |

### 8.13) 🔴 تصحيح النموذج: «اهجم على قاعدة» مش «دافع عن موجات» (بلوك ٩)

**المصدر:** كلام محمد + الكود. الكود بيدعم النموذج الجديد.

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| حالة المعركة | `?_-0Ua?/FightingData.pcode:18–58` | **`_teamSelf` (30) ضد `_teamEnemy` (28)** · `_admiralSelf/_admiralEmeny` (32/34) · `_countryBuffSelf/_countryBuffEnemy` (36/38) · `_resBuffSelf/_resBuffEnemy` (40/42) · `_skillSelf/_skillEnenmy` (44/46) · `_selfArtillery/_enemyArtillery` (56/58) · `FightRecFrom:int` (18) · `FightEnd:*` (22) | **CODE** |
| نوع المعركة | `FightingData:24,26` | **`PROVINGGROUND = 13`** · **`MATERIALPLUNDERING = 16`** — قيمتان مسّميتان بس | **CODE** |
| بيانات الفريق | `?_-0Ua?/TeamFightData.pcode` | `uid · uIndex · name · lv · headUrl` · **`isNPC:Boolean`** · `hp · initHPPercent · generalsHp` · `leftMorale · costMorale` · `num · capacity` — **نسخة، مش القاعدة** | **CODE** |
| **وضع التدريب** | `?_-4uB?/?_-41g?.pcode` | كلاس ساحة الإثبات: `_teamEmeny` (232) · `_teamSelf` (247) · `_teamEnemy=_teamEmeny` (355–356) · `_teamSelf=_teamSelf` (359–360) · **`FightRecFrom = PROVINGGROUND` (371–372)** · `endFight()` (384) = بوب-أب بس (`WCPGTip_44/45`) | **CODE** |
| **مفيش snapshot/restore** | — | بحث `snapshot\|restore\|revert\|backup\|rollback\|recover` في 3,122 ملف → مفيش غير `bWCRecover` (متغيّر، مش له علاقة). **السبب: مفيش حاجة بتتغيّر — المحرك بيشتغل على `TeamFightData` (نسخة)** | **CODE** |
| توزيع نهاية المعركة | `?_-3db?/?_-54b?.pcode:1004–1055` | `FightRecFrom == 11` → `_-5X7.endFight()` · `== 13` → `_-41g.endFight()` · `== 14` → `_-6tB._-5o8()` · `== 16` → `?_-35d?/?_-4LS?:375` | **CODE** |
| `_-1rw()` = سقف عدد مش مدة | `?_-3BT?/NPCDefActivePanel:1449–1489` | حقلان منفصلان: `leftTime_tf` ← الوقت · `count_tf` ← العدد. و`min(_-1rw(), maxWave)` في فرع **العدد** (1482–1489). و`?_-4xm?:1356–1397` كلّمب على عدّاد. **٣ مواضع استخدام بس في اللعبة كلها — ولا واحد كمؤقّت** | **CODE** |
| مخطط قاعدة العدو | — | **مش في العميل.** 43 جدول، مفيش `buildingId` + `x/y` لقاعدة NPC. `npcGroupCustom` (32 صف) فيه `customOrder (关卡顺序)` = ترتيب المراحل بس | **ثغرة** |
| تنزيل الجنود | `?_-3Oi?:25831` · `BASE.pcode:32250` · `Building46:4108` | `deployCap` (عمود 26 في `buildingData`) مفروض في المحرك · واجهة `mc_selectReinforce` (37 مرجع) · `tipDeployed/tDeployed/tAirDeployed` · `reinforcements` (`UI.pcode:7936`) | **CODE** |
| مدة المعركة | `?_-n9?/?_-0av?:155,862,934` | مفتاح `timeLimit` في بانل JSON — **السطر اللي بيحدد المدة مش مقروء** | **السيرفر** |
| ↑ تصحيح 2026-12-17 13:2x | `NPCDefActivePanel` | **المدة بتيجي نص جاهز `param1:String` من `activityData` = رسالة بروتوكول `?_-0gI`** — مش محسوبة في العميل (بحث ٣٬١٢٢ كلاس · صفر نتيجة) | **السيرفر** |

> 🔴 **تصحيح 2026-12-17 13:2x — صف `_-1rw()` في الجدول فوق اتغيّر لـ«مش معروف»:** **`count_tf` بيتكتب من `local2` (`NPCDefActivePanel:1464`) والـ`Math.min(_-1rw(), maxWave)` بيتحسب بعدها بـ١٨ سطر (`1482`)، وناتجه بيروح `local6` (`1492`) — فمفيش ربط ظاهر بين `_-1rw()` والعدّاد المعروض.** **اللي اتبنى على «سقف عدد» موقوف.** **وبعدها بسطور اتقفلت: `count_tf` = `param2` من توقيع `_-4VJ` (سطر ١٤٠٦) — فـ`_-1rw()` مش اللي بتغذّي العدّاد، ومش مؤقّت، وبتدخل `Math.min` لناتج بيتعرض في «أفضل مهمة». الحالة النهائية: متحقق جزئيًا. التفاصيل: `docs/verification-log.md` §٣٩ و§٤١.**

> **تصحيح على §8.3:** `maxWave = npcList.length` لسه صح ككود، بس **`npcList` = مجموعات تعزيزات المدافع**، مش موجات هجوم عليك.
> **تصحيح على §8.9:** `_-1rw()` مش سقف موجات ولا مدة — ده **سقف عدد (محاولات/جولات)**، والوقت حقل `leftTime` منفصل.
