# DATA-MAP — خريطة الداتا الكاملة

> 🔒 **مالك الملف: وكيل الداتا.** **المحلل بيبعت مقاطع، مش ملفات كاملة.** **أي نسخة كاملة بتوصل بتتدمج في نسخة `main` — مش بتستبدلها.** **السبب: ٤ نسخ متتالية وصلت وفيها سطور شغلي ناقصة، ومرة منهم الملف بقى يناقض نفسه.**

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
> العمود ده **سقط فعلًا مرة** من `units-full.csv` واتبنى عليه رقمان اتنشروا، واللي مسكه **وكيل تحقق مستقل**.
>
> ⚠️ **تحذير أسماء (2026-12-17): عمود `名字(name)` الإنجليزي في `armyData` مش موثوق** — **١١ من ١٧ وحدة اسمهم الإنجليزي مش مطابق لاسم ملف اللغة** (النوع ١٤ = 灰熊坦克 في اللغة / «Rhino» في `armyData` · النوع ١٥ = 犀牛坦克 / «Paladin»). **المرجع للأسماء: ملف اللغة. التفاصيل: `docs/analysis/roster-vs-engine.md`.**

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
| مدة المعركة | `?_-n9?/?_-0av?:155,862,934` | مفتاح `timeLimit` في بانل JSON — **السطر اللي بيحدد المدة مش مقروء** | **مفتوح** |

> 🔴 **صفّان في الجدول فوق **متجاوَزين** (تصحيح 2026-12-17 · وكيل الداتا):**
> **١) `_-1rw()` = سقف عدد** → **مرفوض.** `count_tf` = `param2` من توقيع `_-4VJ:1406` (محاولات متبقية)، و`_-1rw()` بتدخل `Math.min` على **`best_tf`** («أفضل مهمة»). **التصحيح في §8.14 والتفاصيل في `verification-log-npcdef.md` §٤١.**
> **٢) مدة المعركة = مفتوح** → **بقت «السيرفر».** `leftTime` بيوصل **نص جاهز** من `activityData` = رسالة بروتوكول `_-0gI`، ومش محسوبة في العميل (بحث ٣٬١٢٢ كلاس · صفر نتيجة). **التصحيح في §8.15 والتفاصيل في §٤٢.**

> **تصحيح على §8.3:** `maxWave = npcList.length` لسه صح ككود، بس **`npcList` = مجموعات تعزيزات المدافع**، مش موجات هجوم عليك.
> **تصحيح على §8.9:** `_-1rw()` مش سقف موجات ولا مدة — ده **سقف عدد (محاولات/جولات)**، والوقت حقل `leftTime` منفصل.

### 8.14) سقف التنزيل · أنواع المعارك · سلسلة الـNPC (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| سقف التنزيل | `data/building-deploy-cap.csv` (**46** صف) | **مبنيين بس** في اللعبة كلها: **Command Center (14)** 31 مستوى **250→2200** · **Group camp (46)** 15 مستوى **3000→22000** — مع `storage` و`storageAir` | **مربوط** |
| نوع 11 | `com/sincetimes/redwar/game/jsonPanel/bossWar/Control/?_-5X7?.pcode` | **Boss War** — `BW_title` · `BW_kill` · `pveboss_fightSuccess` · `pveboss_fightFail` · `invadeDefenseTisp13` | **CODE** |
| نوع 14 | `?_-68J?/?_-6tB?.pcode` | **معركة المستشار اليومية** — `adviserDailyAct` · `AdviserDailyFightEndWnd` · `adviser_daily_txt_fight_reward_get_success` | **CODE** |
| أنواع المعارك | `FightingData:18,24,26` + `?_-54b?:1004–1055` | `11` Boss War · `13` ساحة تدريب (`PROVINGGROUND`) · `14` مستشار يومي · `16` سلب مواد (`MATERIALPLUNDERING`) | **CODE** |
| **سلسلة الـNPC** | `npcDefBase` + `npcDefArmy` | **3 فضاءات أرقام منفصلة:** `npcDefBase.id` = **1001–1835** (**835**) · `npcDefArmy.npc` = **2001–2080** (**80**) · `npcGroupCustom.npcID` = **4000+**. الربط: `npcDefBase` فيه **80 عمود صعوبة**، كل عمود فيه id من **2001–2080** | **CODE** |
| توزيع الأعمدة | `npcDefBase` | **683** صف بـ**80** صعوبة · **118** صف بـ**60** · **34** صف بـ**50** | **CODE** |
| `npcGroupCustom` | `RedWar_npcGroupCustom_zh_CN.tsv` | **30** صف (مش 32): **3** مجموعات (`groupID` 7/8/9) × **10** مراحل (`customOrder` 1–10) · `battleValue` 40,000→300,000 · **نظام منفصل** (id space 4000) | **CODE** |
| `leftTime` | — | **مش معروف** — الحقول موجودة (`leftTime` · `leftTime_tf` · `txt_leftTime`) بس السطر اللي بيحدد المدة مش مقروء | **مفتوح** |

### 8.15) البانل: `leftTime` نص جاهز · `count_tf` = محاولات متبقية · المدة من السيرفر (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| توقيع البانل | `?_-3BT?/NPCDefActivePanel.pcode:1406` | `_-4VJ(param1:String, param2:int, param3:int, param4:int, param5:int) : void` — **`local1`=param1 (String) → `leftTime_tf`** · **`local2`=param2 (int) → `count_tf`** | **CODE** |
| `count_tf` | `?_-md?/?_-4xm?.pcode:5526–5556` | **`maxCount − activityData._-3eG`** — `maxCount` = `npcDefBase` عمود 3 (`每天最大次数`) · `_-3eG` = عدد الاستخدام | **CODE** |
| `_-1rw()` | `?_-3BT?:1482–1489` → `local6` → `local4` | بيحدّ **`best_tf`** (مفتاح `npcDefBestMission`) — **مش `count_tf`** · ويتقيّد بـ`NPCDefArmyData.NPC_TOTAL_AMOUNT` (`:1534–1549`) | **CODE (مصحَّح)** |
| `timer` | `?_-md?/?_-4xm?.pcode:86` | **`private static var timer:int`** — تصفير (4437–4439) · تعيين من باراميتر (4613–4615) · `−1` (5043–5045). **عدّاد واجهة، مش مصدر مدة** | **CODE** |
| `activityData` | `?_-md?/?_-4xm?.pcode:62` → `?-0gI?.pcode` | رسالة بروتوكول: `_-3J7:Boolean` · `_-78X:Boolean` · `_-6ZN:Boolean` · **`_-6Ga:int`** · `_-3sN:Boolean` · **`_-3eG:int`** · `_-1Yk:Boolean` · **`_-11Z:int`** | **CODE** |
| «موجة» في العميل | `?_-4xm?:2470` · `:2572` | **`npcDefWaveError`** (لما `getNPCDataById` يرجّع null) · **`npcDefWaveFirstFail`** — المصطلح موجود في اللعبة | **CODE** |
| **مدة المعركة** | — | **مش في العميل.** `leftTime` بيوصل **نص جاهز** من `?_-4xm?` ومصدره `activityData` (السيرفر). مش موجود في الـ3,122 كلاس | **حدّ العميل** |

### 8.16) المحاولات اليومية · مفيش تكلفة · النص مش متاح (بلوك ٩)

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| `maxCount` | `RedWar_npcDefBase_zh_CN.tsv` عمود 3 | **قيمة واحدة: 3** في **835/835** صف · `reqLevel` = **12** في 835/835 | **CODE** |
| تكلفة المحاولة | — | **مفيش.** `npcDefBase` أعمدة: `id·name·maxCount·reqLevel·startDay·startTime·endDay·endTime` + 80 صعوبة. فحص 43 جدول على `消耗·体力·能量·cost·energy` → كله أنظمة تانية | **CODE** |
| `_-6Ga` · `_-11Z` | `?_-4xm?:629–652` | `NPCDefEndNoReward(Array, index+1, _-6Ga (+1 لو _-3eG>0), _-11Z)` — حقول `int` من رسالة السيرفر، **المعنى مش مقروء** | **جزئى** |
| نص `npcDefWaveError` | `config.xml:28` | `<asset name="lang" value="${storageURL}zh_CN_2026102901.txt"/>` — `storageURL` = `100616028cdn-1251006671.file.myqcloud.com/100616028/res/20120522/` · **CDN بيرجّع 403** في ٦ محاولات (http/https/referer/UA/سرد) | **غير متاح** |
| دليل | `model-7-maxcount-and-locale.txt` | 53 سطر | **جاهز** |

### 8.17) محرّك الزمن: `ENTER_FRAME` بـ**40.0 fps** → 1 Tick = **25 ms** (بلوك ٩ — محسوم)

> ✅ **راجعه وكيل الداتا سطرًا بسطر على الأدلة الخام** (`evidence/tick-driver-and-frame-rate.txt` · `evidence/move-call-sites-and-target-finder.txt` · `evidence/secnum-and-speed-factor.txt` · `evidence/model-8-speed-and-damage.txt`): **٤٠ fps · ٢٥ ms · ٤٠٠٠ بكسل/ث · ٢٤ fps للأصل المحمَّل · stage ٩٥٠×٧٣٠ · `_-33h` كود ميت · `SecNum` مش معامل.** **التحليل الكامل: `docs/analysis/tick-and-time-scale.md` · والتفاصيل والحكم: `verification-log-npcdef.md` §٤٧–§٤٨.**


| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| التسجيل | `RedWar.pcode:7366–7371` | `addEventListener(Event.ENTER_FRAME, GLOBAL.TickFast)` — **مفيش `Timer`** | **CODE** |
| المحرّك | `GLOBAL.pcode:8015` · `:8206–8208` | `TickFast(Event)` بينادي `_-3Oi.Tick(param1)` **كل فريم، بلا throttle** | **CODE** |
| محرّك المعركة | `?_-3Oi?.pcode:21552` · `:21995–21997` | `Tick()` — **صفر `modulo`** في الجسم كله · بيلف على الوحدات وينادي `_-6XM.Tick()` | **CODE** |
| الوحدة | `?_-6XM?.pcode:6429` · `:8936` · `:12996–13013` | `modulo` واحد بس عند `:7451` بيحكم `_-4V0()` **مش** `Move()` · `_x += cos(_angle×PI180) × _speed` بلا `deltaTime` | **CODE** |
| `_frame` | `?_-6XM?:293` · `:590–593` | `private var _frame:SecNum` · `new SecNum(0)` | **CODE** |
| frame rate | `source/client.swf` (بعد فك الضغط) | `RECT` nbits=16 ينتهي عند بايت ٩ · `frame_rate` = `frac 0x00 int 0x28` → **40.0 fps** · `frame_count=1` · stage **950×730** | **محسوم** |
| `PVEBattleMap.swf` | `source/PVEBattleMap.swf` | frame rate **24.0** · stage 550×400 — أصل محمَّل، مش بيحرّك التايملاين | **CODE** |
| السرعة | `?-6XM?:12417–12427` · `:3507–3515` | `_speed = maxSpeed × (1−slow)` · `maxSpeed` خام من `armyData` (100 لـ39 وحدة · 15 لـ18 · 35 قيمة في 80–240) | **CODE** |
| النتيجة | — | **px/ثانية = maxSpeed × 40** · وحدة بـ100 → **4000 px/ثانية** | **محسوم** |
| حارس الخريطة | `?-6XM?:12367–12386` · `:12410–12414` | `MAP.onMap2` false → `_speed = 0` · `_-33h > 0` → override | **CODE** |
| تحليل كامل | `docs/analysis/tick-and-time-scale.md` | **الملف الجديد** | **متحلل** |
| دليل خام | `evidence/tick-driver-and-frame-rate.txt` | **258** سطر · 12 مقطع | **جاهز** |
| `SecNum` | `?-03Z?/SecNum.pcode:132·893·1187` | **مش معامل**: `Set` بيخزّن `{vl}` خام لـ`length<=30` · `_-39d` بيخزّن `round(v×10^k)` مع `m=10^k` · `_-7XD` بيقسم على `10^k` → **يرجّع `v`** | **CODE (نفى الفرضية)** |
| قسمة على `maxSpeed` | `?-6XM?:3507–3515` · `:12721` | **مفيش**: `_-1J0 = GetProperty(...,\"maxSpeed\",0,attacker)` خام · القسمة الوحيدة `80÷(1\|2)` لنداء صوت | **CODE** |
| `_-33h` | `?-6XM?:487` · `:953–954` · `:12410–12414` | `= -1` دايمًا، **مفيش أي كاتب** في 3,122 ملف → فرع الـoverride **كود ميت** | **CODE** |
| بوابة `% 10` | `?-3Oi?:22853–22874` | `_frame % 10 == 0` → `_-4TP()` **كل ٠٫٢٥ ث** · `_frame++` كل Tick | **CODE (جديد)** |
| بذرة عدّاد الوحدة | `?-6XM?:689–697` | `int(Math.random()×40)` = **٠→٣٩** · `% 4` → `_-4V0()` (`:7428–7459`) | **CODE (جديد)** |
| مقياس الخريطة | `PVEBattleMap.swf` · `MAP.pcode:99,3781–3816` | **٩ تاجات** · `PlaceObject2` **بلا matrix** → scale **1.0** → مفيش zoom مخبّي | **محسوم** |
| توصية المعايرة | — | `maxSpeed` كـ**px/ث** (80–240) → قاعدة ٣٦٠ px تتعبّر في **١٫٥–٤٫٥ ث** | **توصية** |
| دليل | `evidence/secnum-and-speed-factor.txt` | **520** سطر | **جاهز** |
| **إغلاق بند السرعة** | `?-6XM?:8936` · `:29278` | **`Move()` مكان نداء واحد بس في 3,122 ملف** ومفيش شرط فريم (`local 13` = true دايمًا، `:6456`) · **`_-4V0()` = باحثة الهدف** (slots: `tempDistance`·`tempAttackRange`·`firstTargetPos`·`targetFinder`) بتنادي `FindTargets` `:29628` و`FindUintTargets` `:29741` → **الحركة ٤٠ هرتز والاستهداف ١٠ هرتز** | **محسوم** |
| معدلات المعايرة | `?-6XM?:7451` · `?-3Oi?:22853` | `Move` **٤٠ هرتز** · `_-4V0` **١٠ هرتز** · `_-4TP` **٤ هرتز** | **CODE** |
| دليل | `evidence/move-call-sites-and-target-finder.txt` | **200** سطر | **جاهز** |

### 8.18) الخريطة والانسحاب: **مفيش تايلات** · ٤٠٠٠×٢٣٢٠ بكسل · `btn_retreat` ≠ `npcDefActivePanelEndBtn` (بلوك ٩)

**كتبه وكيل الداتا من الأدلة الخام — مش منقول.**

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| **مفيش تايلات** | `?_-3pZ?/MAP.pcode` | `grep -iE 'tile\|grid\|cellSize\|cellW\|cellH'` = **صفر نتيجة**. الإحداثيات **بكسل متصل**، مش شبكة | **CODE (نفي)** |
| **مساحة اللعب** | `MAP.pcode:11497–11573` (`onMap2`) | `halfWidth = int(_GROUND.width × 0.5)` · `halfHeight = int(_GROUND.height × 0.5 + 160)` → **٤٠٠٠ × ٢٣٢٠ بكسل** · `x ∈ [−2000,+2000]` · `y ∈ [−1160,+1160]` | **CODE** |
| **مصدر المقاس** | `pvebattlemap.jpg` · `PVEBattleMap-df1ae3bb.swf` | الصورة **٤٠٠٠×٢٠٠٠** والمكان **بلا matrix** = scale **١٫٠** | **CODE** |
| **مقياس اللعب** | `data/building-footprint-code.csv` | المبنى **١٠٠×١٠٠** بكسل (وفيه ٩٠×٩٠ و١٣٠×١٣٠) → **٤٠ مبنى عرضًا · ٢٣ طولًا** | **CODE** |
| **`btn_retreat`** | `?_-5bB?.pcode:439` · `:2864–2881` · `?-6XM?:35386` | زر لكل **نوع وحدة** في `mcAirMenu`: بيجمع وحدات النوع ده ويبعت **رسالة سيرفر `type = 4`** | **CODE** |
| **`npcDefActivePanelEndBtn`** | `npcDefActivePanelEndTip` | **بينهي وضع الدفاع كله** — مش سحب وحدة | **CODE** |
| **الخريطة عندنا** | — | **٢٤×٢٤ تايل × ٦٤ = ١٥٣٦ بكسل** — أصغر **٢٫٦×** من الأصل في العرض | **`OUR_ADDITION`** |

> ⚠️ **تحذير:** **`btn_retreat`** بيسحب **نوع وحدة** أثناء المعركة · **`npcDefActivePanelEndBtn`** بيقفل **وضع الدفاع**. **الاسمين متشابهين والوظيفتين مختلفين — الخلط بينهم يبني زر بيعمل حاجة تانية خالص.**

> 🔴 **سؤال مفتوح بالرقم:** **نكبّر خريطتنا لـ٤٠٠٠×٢٣٢٠ (٤٠×٢٣ مبنى) ونسيب السرعة أصلية؟** **لو آه، مشكلة السرعة بتتحل من جذرها بدل المعايرة.**

**التفاصيل:** `docs/analysis/map-dimensions.md` · `docs/analysis/retreat-button.md` · `verification-log-npcdef.md` §٤٩ · **الدليل:** `evidence/map-dimensions-and-retreat-button.txt`

### 8.20) دائرة الحماية · مدى الأبراج · الطائرات · تغطية الكلاسات · قاعدة العدو (بلوك ٩)

**كتبه وكيل الداتا من الأدلة الخام — والأرقام اللي من الجداول أعدت عدّها بنفسي.**

| القطعة | المسار | المحتوى | الحالة |
|---|---|---|---|
| **دائرة الحماية** | `?_-3Oi?.pcode:499` · `:501` · `:527` · `:7356–7362` | **موجودة في العميل باسم `"ordercircle"`**: `_-1-y:Point` (المركز) و`_-7AL:Number` (**القطر**) · بتنكتب من الـsetter العام `_-0fB(param1,param2,param3)` | **CODE** |
| **تطبيقها** | `?_-3Oi?.pcode:25320–25347` | `dist = _6DJ(unit.x,unit.y, center.x,center.y)` · `if (dist <= _-7AL / 2) return false` → **الرفض بنصف القطر** | **CODE** |
| **قيمة نصف القطر** | فحص الـABC الخام | **مغلقة — مش في العميل، مصدرها السيرفر.** فحص بايت الـABC: string `_-0fB` فهرسه ٤١٤٩ · ١٤ multiname · **`callpropvoid`/`callproperty`/`callprolex` بأي فهرس منهم و٣ باراميتر = صفر نتيجة**. الاحتمال: الـsetter مفتاحه نصّي فالنداء ديناميكي (`MultinameL`) ومش بيظهر كنداء ثابت | **NOT_AVAILABLE** |
| **مدى البرج** | `?_-1il?.pcode:5154–5200` | `rangeIndicator.width = _range × 2` · `height = _range ÷ 0.707` → **المدى نصف قطر من مركز المبنى مش من حرفه** (٠٫٧٠٧ = cos ٤٥) | **CODE** |
| **مدى بالمستوى** | `data/building-stats.csv` | **Gun Turret (21): ٣٠٠ → ٣٩٠ (L1→L45)** · **Mortar Tower (20): ٣٥٠ → ٥٢٣** · id 43 = ٤١٠ · id 44 = ٣٢٠ · id 54: ٣٥٠ → ٥٠٦ (L20) | **CODE** |
| **الطائرات** | `?_-3Oi?:20587` · `:22853–22863` | `_-4TP()` كل ١٠ فريمات = **٤ هرتز**: مسافة لكل مبنى → `sortOn("dist")` → **`[0]` أقرب مبنى** → `drone._-7p` + `building._-4SU(drone)` · قاموسان `BASE._-5Ug` و`BASE._-74` | **CODE** |
| **`_-6Ga` / `_-11Z`** | `?_-4xm?:629–652` | **اتسمّوا من البانل اللي بيغذّوه:** `_-6Ga` = **أفضل نتيجة للاعب** (`best_tf` ← `npcDefEndNoRewardBest`) · `_-11Z` = **المحاولات المتبقية** (`leftCount_tf` ← `npcDefEndNoRewardLeftCount`) · `_-3eG` = المحاولات المستخدمة | **CODE** |
| **تغطية الكلاسات** | `data/class-coverage.csv` | **٤٤٣٦ كلاس · ٣١٨٣ مفكوك = ٧١٫٨٪ · ١٢٥٣ ناقص** · **٨٠ باكدج نسبتهم ٠٪ ومجموعهم ٢٤٩ كلاس بس** · أكبر الغياب: `(root)` ١٨٩/٥٤٨ · `protocol` ٨٩/٩٦٠ · `assets_fla` ٤٢/٦٥ · `?_-7X5?` ٣٠/٣٠ · `as3reflect` ١٦/١٦ | **متحقق (أعدت عدّه)** |
| **قاعدة العدو** | `data/swf-tables-utf8/RedWar_npcDefArmy_zh_CN.tsv` | **٢٩١ صف · ٨٠ `npc` · ٤٤ `enemyId` · `count` ٢→٥٠ · `time` ١٠→٣٢ · نقطة سباون واحدة `(−900, 600)` لكل الـ٢٩١** | **متحقق (أعدت عدّه)** |
| **تخطيط قاعدة العدو** | — | **سيرفر**: مفيش عمود إحداثيات في `pveArmyPosition` ولا تعدد نقاط في `npcDefArmy` | **NOT_AVAILABLE** |

> **⇒ الناقص من الكلاسات مفيش فيه منطق لعب (باكدجات اللعب كلها ١٠٠٪ ما عدا `?-6fk?` ٩٧٫٦٪ · `?-2ID?` ٩٠٫٩٪ · `?-5bq?` ٦٢٫٥٪).** **واللي ناقص فعلًا حاجات سيرفر: قيمة نصف قطر الحماية وتخطيط قاعدة العدو.**

> ⚠️ **حدّ لازم يتكتب مع دائرة الحماية:** **الميكانيكا موجودة في العميل (الفحص والرفض)، لكن **الرقم** بييجي من السيرفر.** **فأي رقم نصف قطر في اللعبة الجديدة = `OUR_ADDITION` أو `FROM_USER`، مش `ORIGINAL`.**

### 8.21) 🔴 معادلتا الـDPS — **الكارت والمحرك بيقولوا رقمين مختلفين، والاتنين أصليين** (2026-12-17 — محسوم بالسطر)

**الكارت بيقول رقم، والمحرك بينفذ أبطأ منه بـ≈٤٣٪. الفرق ده **أصلي في اللعبة**، مش عيب عندنا.**

| البند | التفصيل | الحالة |
|---|---|---|
| **معادلة الكارت** | `dps = int((damage × clipSize × 40) ÷ (fireRate × clipSize + reloadTime))` — **`fireRate`/`reloadTime` خام، صفر تحويل** | `?-6uc?/?_-57K?.pcode:8341–8455` (clipSize `:8352` · fireRate `:8368` · reloadTime `:8397` · المعادلة `:8443–8455`) — **ORIGINAL** |
| **إيقاع النار في المحرك** | `_frame % int(fireRate ÷ (7÷10)) == 0` = **`int(fireRate × 10/7)` فريم** | `?-2ID?/?_-6XM?.pcode:21487–21502` — **ORIGINAL** |
| **إعادة التلقيم في المحرك** | `int(reloadTime × 10/7)` فريم | `:21358–21372` · `:26099–26121` — **ORIGINAL** |
| **الثابت ٧** | `?-3Oi?._-75a` = `new SecNum(7)` (كسول) — الحقل `:427` · التعريف `:1806` · `:1859–1863` | **ORIGINAL** |
| **قاعدة عامة** | **ثانية → فريم = `int(v × 10/7)`** — نفس التحويل على `_animSkip` (`:9028–9038` · `:9457–9467`) ⇒ قاعدة المحرك، مش حالة خاصة بالقتال | **ORIGINAL** |
| **`armyData`** | بيخزن `fireRate`/`reloadTime` **خام** · مفيش عمود DPS ولا حاجة بترجع تكتبه ⇒ الجدول **مدخل**، مش ناتج | **ORIGINAL** |
| **الحكم** | `10/7 = 1.428571` ⇒ دورة المحرك `int(fireRate×10/7)×clip + int(reloadTime×10/7)` فريم مقابل `fireRate×clip + reloadTime` في الكارت ⇒ **الكارت أسرع ≈١٫٤٢٩× = +٤٢٫٩٪ ثابت على كل وحدة** | **ORIGINAL** |
| **الفرق المقاس** | ١٫٢٧×–١٫٤٢× · أكبر فرق نسبة المدفعية +٤١٫٩٪ · أكبر فرق مطلق tianqi ١٢١٧٫٩ DPS | `docs/analysis/roster-vs-engine.md` · `data/roster-vs-engine.csv` |

> **⇒ اللعبة الأصلية كانت دايمًا بتعرض DPS أعلى من اللي بيحصل بـ≈٤٣٪. اللاعب هيقول «الوحدة دي أبطأ من اللي مكتوب» — وده سلوك أصلي، مش باج عندنا.**
> **⇒ أي مقارنة توازن تستخدم معادلة المحرك (`int(x×10/7)`)، وأي رقم بيتعرض للاعب يستخدم معادلة الكارت. والاتنين لازم يتكتبوا مع الافتراض بتاعهم: ٤٠ فريم/ث (1 Tick = 25 ms — §8.17).**
> **الدليل الخام:** `evidence/dps-formula-card-vs-engine.txt` (١٨٨ سطر) · الصفوف: `card_dps_formula` · `engine_fire_rate_conversion` · `second_to_frame_rule` في `docs/origin-ledger.csv`.

### 8.22) 🎯 نطاق المرحلة — **الوضع الأساسي: هجوم على قاعدة عدو، مش دفاع من موجات** (2026-12-17 · قرار)

| البند | القرار | الأساس |
|---|---|---|
| **الوضع الأساسي** | **`MATERIALPLUNDERING` (=16) — هجوم على قاعدة عدو** | محمد وصف ميكانيكا الهجوم بـ**٨ خطوات مفصّلة** في رسالة `160775959` (١٣:٥٨)، وقال قبلها **«مش فاكر إن كان في موجات خالص»** · والثابت في الكود: `MATERIALPLUNDERING:int = 16` (`?_-0Ua?/FightingData.pcode:26`) |
| **التدريب** | **`PROVINGGROUND` (=13)** — نفس حلقة الهجوم على قاعدتك، نتيجة مؤقتة | `PROVINGGROUND:int = 13` (`?_-0Ua?/FightingData.pcode:24`) · `evidence/model-evidence.txt:18–20` |
| **الدفاع من الموجات** | **مؤجل** — `WAVE_COUNT=80` و`npc-waves.json` **مش هيتبني عليهم حاجة دلوقتي** | `npcDefArmy` داتا أصلية، بس مش الوضع الأساسي |
| **حلقة الديمو الحالية** | **عنصر مؤقت بيتشال** لما وضع الهجوم يشتغل (٣ موجات · `baseHp 1000` · `demoOnly`) | §٥١.١ في `verification-log-npcdef.md` |

**الترتيب المتفق عليه:** **إصلاحات الشكل → وضع الهجوم (دائرة الحماية · ٣ دقايق توزيع · بدء) → التدريب بنفس الحلقة → الدفاع من الموجات مؤجل.**

> **⇒ أي شغل على الموجات أو العداد «٨٠» من دلوقتي = شغل بره النطاق.** **والمقياس اللي بيتقاس عليه النجاح: هل اللاعب يقدر يهجم على قاعدة عدو ويحط وحداته بره الدايرة في ٣ دقايق ويبدأ؟**
> **والقرار ده وصف محمد نفسه، مش استنتاج: لو قال عكسه بعدين، بنرجع.**
> **الصفوف:** `primary_mode_attack` = **FROM_USER** · `wave_defence_deferred` = **OUR_ADDITION**.

### 8.23) وضع الهجوم — المرحلة الأولى (2026-12-17 · 14:4x · مستلم من البناء)

> **مصدر الصفوف: ملخص البناء اللي وصلني في رسالة المنسّق 14:44.** **`docs/data-map-pending.md` نفسه ماجاش مع الرسالة — فاللي تحت مسجّل من الملخص، ولما يوصل الملف بيتقارن سطر بسطر.**

| البند | القيمة | الحالة |
|---|---|---|
| **دايرة الحماية (رسم)** | **إهليلج مقفول · بدون تعبئة · إطار 2px لونه `#F08A1E`** | `OUR_ADDITION` |
| **نصف القطر** | **486.4 = 1.6 × 608 ÷ 2** · عرض الصندوق **608 = (18−9 + 17−7) × 32** · RINGBOX **9..18 × 7..17 = 10×11** · الحلقة **38 خلية والحيطان 38** · (القديم 576/460.8/36 مسجّل كتاريخ) | `ORIGINAL` — من الكود بتشغيل فعلي |
| **العدّاد** | **١٨٠ ثانية · بيبدأ من 2:59 وبيمشي لصفر** | `OUR_ADDITION` |
| **سقف التنزيل** | **250 عند مستوى 1** (250 · 320 · 640 · 820 · 1300 · 1650) · العمود 25 = `地面可部署兵力(deployCap)` · والعمود 26 = `空中单位上限(storageAir)` **حد وحدات جوية مش سقف إنزال** | `ORIGINAL` |
| **الدوس جوّه الدايرة** | **صفر وحدات + رسالة رفض** · **برّاها: وحدة واحدة والعدّاد 1/250** | `OUR_ADDITION` (تنفيذ قاعدة `attack_protection_circle`) |
| **هامش حلقة القاعدة** | **`BASE_RING_MARGIN_CELLS = 2`** · الحلقة = محيط صندوق المباني مكبّر ٢ خلية ⇒ **٣٨ حيطة (مشتقة مش ثابت)** · `tests/base-ring.test.ts` | `OUR_ADDITION` |
| **قاعدة العدو المؤقتة** | **`TEMP_ENEMY_BASE` في `src/data/tempEnemyBase.ts`**: نفس الـ٦ مباني مزاحة **١١ خلية** · مصفاة البترول **→ مصنع الصلب** · **مرسوم بس مش محاكى** · معلّم `TODO` | **`OUR_ADDITION` — مؤقت ولازم يتشال** |
| **تقريب المساحة** | **`Math.round` عادي** · الثكنات هي الوحيد اللي عنده `footprintPx` (١٦٠×١٦٠) ⇒ 160÷64 = 2٫5 → **3×3** · **صفر انحراف عن الأصل** | **`CORRECTION`** — محاولة الانحراف اتشالت |
| **السور ككيان** | **محمد:** شكله بيتغير مع قوته · درعه بيتغير · قوته تابعة لدرعه ومستواه · **قابل للتحريك والإزالة والتدمير** | **`FROM_USER` — مسجّل مش مبني** |
| **خطوة الحيطة** | عرض المحتوى × scale × 0.75 = **١٤٫٧ بكسل** | `OUR_ADDITION` |
| **ألوان الفريق** | `TEAM_HUE_PLAYER = 215` · `TEAM_HUE_ENEMY = 0` · دالة واحدة `applyTeamHue` · مطابقة المدى **262–320 بنفسجي** و**340–20 أحمر** | `OUR_ADDITION` |
| **أكياس الرمل** | `buildYardDressing` اتشالت بالكامل — **صفر أكياس رمل** | **`NOT_IN_SOURCE`** (مش في الأصل من أساسه) |

> **⚠️ حاجتين لازم يتقفلوا قبل ما المرحلة تتسمى «خلصت»:**
> **١) `footprintTilesFromPx`: مكتوب إنها `floor`، والأمثلة بتقول 190px→3 — `floor(190÷64) = 2`. يا الشرح غلط، يا الدالة مش floor. محتاج جسم الدالة نفسه.**
> **٢) `TEMP_ENEMY_BASE` مؤقت ومعلّم `TODO` — أي رقم بيتحسب عليه (مدى، تصادم، مسافة) بيبقى مبني على قاعدة مش أصلية.**

> **✅ محسوم بالسطور (2026-12-17 · 14:45 — كود البناء):** **صندوق المباني 11..16 × 9..14 = 6×6** · **`BASE_RING_MARGIN_CELLS = 2`** (`baseRing.ts:18`) · **صندوق الحافة 9..18 × 7..16 = 10×10** (`:54–57`) · **٣٦ خلية = 2×10 + 2×10 − 4** (`:61–62`) والحيطان ٣٦ كمان · **عرض الصندوق ٥٧٦ = (rangeX+rangeY) × TILE_W/2 = (9+9) × 32** (`attack.ts:30–32`) · **نصف القطر ٤٦٠٫٨ = 1.6 × 576 ÷ 2** (`protection.ts:14,18` · `attack.ts:51–57`) · **برج الدفاع `outsideBase`** (`baseRing.ts:38`) فمش داخل في أي قياس.
> **🔁 تصحيح مفهومي مسجّل:** الاستنتاج اللي قال **8×8 → 409.6 غلط**. **والـ«٩» هي `maxX − minX` (فرق) مش عدد خلايا — عدد الخلايا 10.** الصيغة الصح **18 × 32 = 576** مش «٩ × ٦٤». الصف اتحول لـ`CORRECTION`.
> **اللي لسه معلّق على الرقم ده:** ولا حاجة — الرقم مقفول.

#### 8.23.1) مقارنة سطر بسطر مع `docs/data-map-pending.md` (2026-12-17 · 14:45)

**الملف ١٢ صف. المقارنة طلعت ٤ صفوف ناقصة، صف اتشال، و٣ صفوف محتاجة تفاصيل، وواحد حالته اتغيرت.**

| # | اللي اتغير | التفصيل |
|---|---|---|
| ١ | **`footprint_rounding` → `UNKNOWN`** | الدالة **مش floor**: `Math.round` ما عدا الكسر ٠٫٥ بالظبط بينزل لتحت. **الأمثلة كلها متسقة مع القاعدة دي** (190÷64 = 2٫97 → 3 · 130÷64 = 2٫03 → 2 · 160÷64 = 2٫5 → **2**). **المشكلة مش في القاعدة — في مقاس الـart**: الملف بيقول المصفاة **١٠٠×١٢٨ px** (2×2) وإن الـ3×3 كان استنتاج منّا، والرسالة بتقول الأبنية **١٦٠ بكسل**. **محتاج مقاس الـart لكل واحد من الستة.** |
| ٢ | **سقف التنزيل: `OUR_ADDITION` → `ORIGINAL`** | زي ما الملف كاتب، **بس مع تحذير**: المصدر `data/spec/deploy-cap.json` ملف مواصفات عندنا. **لو الرقم ده كان سيرفر في الأصل يبقى الحالة الصح `NOT_AVAILABLE` مش `ORIGINAL`.** |
| ٣ | **`sandbag_barricades` = `WITHDRAWN`** | كان مسجّل عندي `NOT_IN_SOURCE` باسم `buildyard_dressing_removed`. **بقى باسم الملف وحالته `WITHDRAWN`** — ومعناها «كان مسجّل واتلغى»، **وبيفضل في الجدول عشان يبان إنه اتشال مش إنه اتنسى**. |
| ٤ | **٤ صفوف ناقصة اتضافت** | `oil_refinery_footprint` (2×2 من الـart ١٠٠×١٢٨) · `wall_relocation` (الحيطة المحجوزة بتتشال مش بتتنقل) · `base_paving_box` (الرصف = حلقة الحيطة الأصلية ٢٨ خلية) · `outside_base_buildings` (`outsideBase` بيتجاهل في القياس). |
| ٥ | **٣ صفوف اتوسّعت** | `attack_protection_circle` (+ إهليلج مقفول · 2px برتقالي · **نصف القطر الرأسي = نص الأفقي** سحق أيزومتري) · `placement_countdown_ui` (+ **الهجوم بيبدأ لوحده عند الصفر**) · `temp_enemy_base` (+ **المصفاة ومصنع الصلب متبدلين** · TODO يتشال). |

> **⚠️ صف مكرر معروف:** `protection_circle_render` بقى محتواه كله جوّه `attack_protection_circle`. **سايبه في الجدول ومكتوب في مصدره إنه مدمج — مش بيتشال**، عشان مفيش معلومة تختفي.
> **اللي لسه معلّق:** **رقم نصف القطر النهائي من الكود** (متوقع ٦٠٨ / ٤٨٦٫٤) · **وهل building_data.json ملف أصلي ولا بتاعنا** (بيحدد حالة الـ٢٥٠).

> **✅ `footprint_rounding` اتحسم (2026-12-17 · 14:46):** الدالة **`Math.round` عادية**. **الثكنات هي المبنى الوحيد اللي عنده `footprintPx` (١٦٠×١٦٠)** و160÷64 = 2٫5 → **3×3**. **المصفاة كانت 3×3 رقم مكتوب بالإيد في `economy.json` مش من قاعدة التقريب** — والتصادم مع المصنع الحديدي نتيجة الرقم الغلط ده، واتصلح بـ**2×2 من الـart ١٠٠×١٢٨**. **⇒ محاولة الانحراف اتشالت، ورجعنا لقاعدة الأصل، وصفر انحراف.** والست مبانى على مواضعها من `TUTORIAL.pcode:665`.

---

> **📌 قاعدة تسمية (2026-12-17 · 15:39):** الاسم الإنجليزي `名字(name)` **متكرر بين مبانى مختلفة** — مثال: `War Room` عند الصف **11** (注释 = 间谍卫星 · قمر تجسس · له سبرايت في `BuildingRes.dat`) والصف **42** (注释 = 武器中心 · مركز أسلحة · **مالوش سبرايت**). **عمود `注释(unuse)` هو اللي بيفرّق**، وأى مطابقة بالاسم الإنجليزى لوحده هتغلط. غرفة الحرب عندنا = **11**.
