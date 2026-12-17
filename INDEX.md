> ## ⛔ بناء الموبايل — **متجاهل**
>
> اتنزّل بناء موبايل روسي (APK/AIR) مرة واحدة للفحص، **واترفض بأمر محمد**: «نسخ الموبايل دي لأ .. مش عايزها دي زبالة ابعدو عنها» (٠٨:٤٨) · «دي غلط لإنها من موبايل مش النسخة المطلوبة» (٠٩:٤٩).
>
> **متجاهل — مش أساس ومش جزء من الداتا ومش دليل.** الملفات اتشالت من الفرع (كوميت `cacdc6c`)، وأي نسخة منها لسه في تاريخ الريبو عند كوميت `66853ad` **مش محسوبة ومتتجاهل**. مفيش إعادة كتابة تاريخ بقرار المستخدم.
>
> النطاق المعتمد: **نسخة الفيسبوك ٢٠١٢–٢٠١٥**.

# فهرس أرشيف داتا «نداء الحرب» — خريطة الداتا

الريبو ده بيجمّع **ملفات اللعبة الأصلية** + **تحليلها** + **ربطها بالتنفيذ**. كل ملف له مسار وحجم ومصدر خام وتحليل وحالة.
الريبو **عام** — أي حد عنده اللينك يقدر يفتحه. مفيش فيه أي توكن أو مفتاح أو بيانات شخصية.

آخر تحديث: **2026-12-17**.

## خريطة الداتا

- **داتا خام**: `source/` (٤ ملفات) · `art/` (٢٣٦ ملف) · `audio/` (٣٤٢ ملف) · `data/` (٩١ ملف)
- **تحليل**: `docs/analysis/` (٩ ملفات) + `docs/spare-rows.md` · `server-tables.md` · `defenses-sources.md`
- **ربط**: `docs/column-mapping.md` + `docs/diff-vs-swf.md` + `data/derived/` (٤ ملفات) + `docs/analysis/scripts/`
- **شجرة اللعبة**: `docs/analysis/game-tree.md` + `docs/analysis/building-deps.txt`

**الخريطة الكاملة:** [`docs/analysis/DATA-MAP.md`](docs/analysis/DATA-MAP.md) — تربط كل مرحلة باللي بعدها.

**تعريف «مربوط»:** الملف اللي **داخل في البيلد فعلاً** وبيتحمّل وقت التشغيل (زي `public/assets/`). لحد دلوقتي **صفر** ملفات في الريبو داخلة البيلد — اللي في `data/derived/` **مشتق** مش مربوط، ومسجّل كده.

**الحالات:** `خام` (ملف لعبة زي ما هو) · `متفكك` (اتفك لعناصره) · `متحلل` (فيه تحليل مكتوب) · `مشتق` (مستخرج/محوّل من الأصل) · `مربوط` (داخل في البيلد فعلاً).

**الفهرس الكامل ملف-بملف:** [`docs/file-index.csv`](docs/file-index.csv) — **١٬٣٥٣ صف**، بالستة أعمدة: المسار · الحجم · إيه ده · المصدر الخام · اتحلل في · الحالة.

| الحالة | عدد الملفات |
|---|---|
| خام | ٥٣٥ |
| متفكك | ٤٣ |
| متحلل | ٨١٤ |
| مربوط | ٤ |

## ١) ملفات اللعبة الأصلية (`source/`)

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `source/client.swf` | 12,120,873 بايت | ملف اللعبة الرئيسي (CWS/zlib · SWF v11 · 21,120,610 بايت بعد الفك · ٥٬٦٥٩ tag) | CDN البيلد `res/20120522` | `docs/swf-report.md` · `docs/analysis/game-tree.md` | **متحلل** |
| `source/dll.xml` | 398,598 بايت | تعريف **٣٨٥ بانل** واجهة (روت `<dll>` · ٦٬٣٣٣ سطر) | CDN `config/` | `docs/analysis/game-tree.md` | **متحلل** |
| `source/config.xml` | 38,938 بايت | إعدادات التطبيق (`Thor` 2.1.8 · qzoneuu · zh_CN) + **٣٨٣ موديول أصول** | CDN `config/` | `docs/analysis/resource-list.txt` | **متحلل** |
| `source/config/BuildingRes.dat` | 27,888 بايت | خريطة فن كل مبنى: **٢٧ `baseurl`** + إزاحات/مقاسات `top` · `yinying` · `donghua` لكل مستوى | CDN `config/BuildingRes.dat` | `INDEX.md` (قسم أبراج الدفاع) | **متحلل** |

بصمات SHA-256:

```
9b88ec28d56058a7786c13b7d8b12186a2318d402ffd3a49ad57fcebf57e2ec3  source/client.swf
3572cc1c5dfb027b7079dcb75bc72ba5aa17e6928ba0d3b0c825fa612ba0c315  source/dll.xml
abe97a134fd28b4779aa609e789d1a93458e99d5d2f33669e025217eb7f9f425  source/config.xml
9f90ebce2dfd1f71da907503c9d742c72496fc0c5d73a3d38fd78bda6264e05a  source/config/BuildingRes.dat
```

## ٢) الفن (`art/` — ٢٣٦ ملف)

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `art/buildings/` (١٧٧) | 1.5 ميجا | سبرايتات المباني الأصلية — ٢٢ مبنى · مستويات ١→٥ · `top.N` · `.damaged` · `.destroyed` · `yinying` (ظل) · `donghua` (أنيميشن) · `flag` | CDN `buildings/` | `INDEX.md` · `docs/analysis/building-deps.txt` | **خام** |
| `art/buildings/towers/` (٦) | 1.9 ميجا | فن الأبراج المركّب: قاعدة (`tower_base_*`) + رأس (`tower_head_*`) | بيلد المشروع — المصدر الأصلي **مش مثبت** | `INDEX.md` (أبراج الدفاع) | **خام** |
| `art/units/sheets/` (٢٧) | 2.6 ميجا | **٢٦ شيت وحدة** + `manifest.json` (مقاس الشيت · أعمدة/صفوف · مقاس الفريم · عدد الفريمات) | أصول اللعبة | `art/units/manifest.json` | **متحلل** |
| `art/units/` (٩) | 2.4 ميجا | فن وحدات من بيلد المشروع (`unit_infantry*` · `unit_tank*`) | بيلد المشروع | `INDEX.md` | **خام** |
| `art/ui/` (١٧) | 138 كيلو | أيقونات موارد (٦٠×٦٠) · عناصر واجهة · أيقونات HUD | CDN `icon/` + بيلد المشروع | `docs/origin-measurements.md` | **متحلل** |

## ٣) الصوت (`audio/` — ٣٤٢ ملف)

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `audio/sfx/` (٣٣٧) | 5.6 ميجا | أصوات اللعبة: وحدات ٢٢٩ · واجهة ٥٤ · هجوم ٣٤ · تعليم ٩ · موسيقى ٥ · متفرقات ٦ | CDN `sounds/sounds_{units,ui,attack,tutorial,music}.v13.swf` — **اللاحقة `.v13` هي السر** | `INDEX.md` (قسم الصوت) | **خام** |
| `audio/bgm_Map.mp3` · `bgm_PVE.mp3` · `bgm_PVP.mp3` · `build_loop.wav` · `build_ready.wav` | 2.5 ميجا | موسيقى وتراكات خام | CDN + بيلد المشروع | `INDEX.md` | **خام** |

مصادر الأصوات بأحجامها وعددها:

| ملف المصدر | الحجم | عدد الأصوات |
|---|---|---|
| `sounds_units.v13.swf` | 2,552,616 بايت | ٢٤٩ |
| `sounds_ui.v13.swf` | 612,373 بايت | ٤٠ |
| `sounds_attack.v13.swf` | 101,917 بايت | ٣٤ |
| `sounds_tutorial.v13.swf` | 33,909 بايت | ٩ |
| `sounds_music.v13.swf` | 1,486,775 بايت | ٥ |

كلهم اتأكدوا بـ`ffprobe` (مدة + بت ريت) — **صفر ملف صفر أو غير مقروء**. الخمسة الأصلية للموسيقى كلها موجودة: `music_base_1…4` + `music_GOGO`.

## ٤) الجداول (`data/` — ٩١ ملف)

**المرجع الوحيد للجداول هو `data/swf-tables/`** (بايتات أصلية من الـSWF). مفيش مرجع تاني.

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `data/swf-tables/` (٤٣) | — | **المرجع القانوني** — الـ٤٣ جدول بايتات أصلية من الـSWF | `DefineBinaryData` ids **5168–5212** داخل `client.swf` | `docs/analysis/tables-schema.md` · `docs/diff-vs-swf.md` | **متفكك** |
| `data/swf-tables-utf8/` (٤٣) | — | نفس الـ٤٣ محوّلين UTF-8 (نسخة مشتقة معلّمة) | `data/swf-tables/` | `docs/analysis/tables-schema.md` | **متحلل** |
| `data/building_data.json` | 122,544 بايت | داتا المباني مهيكلة (مشتق) | `data/swf-tables/RedWar_buildingData_zh_CN.tsv` | `docs/column-mapping.md` | **متحلل** |
| `data/derived/building_levels.csv` | 39,445 بايت | كل مبنى × كل مستوى (مشتق) | `data/swf-tables/` | `docs/column-mapping.md` · `docs/diff-vs-swf.md` | **مشتق** |
| `data/derived/units.csv` | 87,889 بايت | الوحدات (مشتق) | `data/swf-tables/` | `docs/column-mapping.md` | **مشتق** |
| `data/derived/units_levels.csv` | 105,525 بايت | كل وحدة × كل مستوى (مشتق) | `data/swf-tables/` | `docs/column-mapping.md` | **مشتق** |
| `data/derived/defenses.csv` | 11,225 بايت | الدفاعات (مشتق) | `data/swf-tables/` | `docs/column-mapping.md` · `docs/defenses-sources.md` | **مشتق** |

**اتشال (تكرار):** الـ٤٣ `data/*_zh_CN.tsv` (نفس محتوى `data/swf-tables/` باسم مختلف) + `data/building_levels.csv` · `units.csv` · `units_levels.csv` (بقوا في `data/derived/`). **مرجع واحد، مش اتنين.**

**نتيجة الفروق** (`docs/diff-vs-swf.md`): **٦١ خلية** قيمتها مختلفة عن الـSWF من أصل **٣٬٣٦٢ خلية** مفحوصة.

## ٥) التحليل والتوثيق (`docs/` — ٢٧ ملف)

**النسخة القانونية للتحليل في `docs/analysis/`.** مفيش نسخة تانية في `docs/` الجذر.

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `docs/analysis/DATA-MAP.md` | 8 كيلو | **خريطة الداتا الكاملة** — كل مرحلة واللي بعدها | كل الريبو | — | **متحلل** |
| `docs/analysis/README.md` | 4.8 كيلو | فهرس التحليل + الخلاصة | — | — | **متحلل** |
| `docs/analysis/game-tree.md` | 24 كيلو | التقرير الكامل لتحليل `client.swf` | `source/client.swf` | — | **متحلل** |
| `docs/analysis/classes-tree.txt` | 120 كيلو | ٤٬٤٣٦ class في ٥٨٣ package | الـABC داخل `client.swf` | — | **متحلل** |
| `docs/analysis/tables-schema.md` | 16 كيلو | مخطط الـ٤٣ جدول (id · صفوف · أعمدة) | `data/swf-tables/` | — | **متحلل** |
| `docs/analysis/building-deps.txt` | 5.3 كيلو | شجرة اعتماد المباني | `RedWar_buildingData` | — | **متحلل** |
| `docs/analysis/resource-list.txt` | 7 كيلو | ١٦٥ مدخل `resource` من `config.xml` | `source/config.xml` | — | **متحلل** |
| `docs/analysis/scripts/compare_columns.py` + `README.md` | 8.6 كيلو | سكربت مقارنة الأعمدة قيمة-بقيمة (قابل لإعادة التشغيل) | `data/derived/` × `data/swf-tables/` | — | **مربوط** |
| `docs/column-mapping.md` | 4.6 كيلو | مطابقة أعمدة شغلنا مقابل جداول الـSWF | `data/derived/` × الـSWF | — | **متحلل** |
| `docs/diff-vs-swf.md` | 8.6 كيلو | جدول الفروق (٦١ خلية من ٣٬٣٦٢) | `data/derived/` × الـSWF | — | **متحلل** |
| `docs/defenses-sources.md` | 2.8 كيلو | مصادر أرقام الدفاعات | الـSWF + المصادر الخارجية | — | **متحلل** |
| `docs/server-tables.md` | 15.8 كيلو | الجداول اللي بتُطلب من السيرفر | `source/config.xml` | — | **متحلل** |
| `docs/spare-rows.md` | 1.9 كيلو | صفوف SPARE اللي لازم تتشال | `RedWar_buildingData` | — | **متحلل** |
| `docs/frames/` (٩) | 4.4 ميجا | فريمات مرجعية من فيديوهات اللعبة الأصلية | فيديوهات اللعبة | `docs/origin-measurements.md` | **متحلل** |
| `docs/origin-measurements.json` · `.md` | — | قياسات عناصر الواجهة بالبكسل | الفريمات | — | **متحلل** |
| `docs/file-index.csv` | — | **الفهرس الكامل ملف-بملف** (١٬٣٥٣ صف) | كل الريبو | — | **متحلل** |

**اتشال (تكرار):** `docs/swf-report.md` · `docs/classes-tree.txt` · `docs/tables-schema.md` · `docs/building-deps.txt` · `docs/server-resource-list.txt` — النسخ القانونية في `docs/analysis/`.

## ٦) البحث (`research/` — ٣٢٧ ملف)

| المسار | إيه ده | حالته |
|---|---|---|
| `research/origin/` | نسخة المصدر من الأصول (سبرايتات · جداول · فريمات · قياسات) | **خام** |
| `research/document/` | خطة المشروع — **v7 الحالية** + v5 أرشيف | **متحلل** |
| `research/gameplay/` · `mechanics/` · `defenses/` · `units/` · `ui/` · `map/` · `economy/` · `buildings/` · `design/` · `media/` | تحليل وأبحاث وتعارضات المشروع | **متحلل** |
| ملفات التحليل في الـroot (`conflicts.md` · `sources.md` · `_index.md` · …) | سجل التعارضات والمصادر والفهارس | **متحلل** |

## أبراج الدفاع — نتيجة الفحص (٢٠٢٦-١٢-١٧)

الفحص اتعمل على CDN البيلد `res/20120522` (الوصول من المتصفح السحابي، لأن شبكة الوكيل مش بتوصل للـCDN).

| السؤال | النتيجة |
|---|---|
| فيه مجلد فن منفصل للأبراج (`defense/` · `tower/` · `turret/` · `army/`)؟ | **لأ — كلهم ٤٠٤.** مفيش مجلد أبراج منفصل في البيلد ده |
| الأبراج فنها فين؟ | في `buildings/` نفسه. `BuildingRes.dat` بيقول `buildings/MortarTower/` · `buildings/GunTurret/` · `buildings/RadioTower/` |
| `GunTurret` بتاعنا هو الأصلي؟ | **أيوه — مطابق بالبصمة.** اللي على الـCDN: ١٬١٦٦ بايت · ٥٠×٤١ · SHA-256 `fce045e3fadbcc603b6c4458598345de0c2eee8a3af239ac042ae7552a9dfb89` = نفس الملف اللي عندنا بالحرف |
| شكل «المنصة الدائرية + المدفع المزدوج» جاي منين؟ | من **فن مركّب**: `tower_base_*` + `tower_head_*` في `art/buildings/towers/`. **مش موجودين على أي مسار CDN اتفحص** — الأرجح من الـSWF (مش متأكد) |
| مباني في `BuildingRes.dat` مالها فن؟ | **٥**: `LaserCannon` · `LongRangeStrike` · `TeslaCoil` · `RepairShop` · `Blueprints` — الـ`baseurl` موجود، الفن مش موجود على الـCDN |

## قواعد

- **مفيش أي توكن أو مفتاح أو بيانات شخصية في الريبو.**
- كل ملف جديد يتضاف: يتسجل هنا وفي `docs/file-index.csv` بمساره وحجمه ومصدره وتحليله وحالته.
- أي تعارض بين رقمين مايتحلّش بالتخمين — يتسجل في `conflicts.md`.
- اللي مش موثّق مكتوب **«غير موثّق»** — مش بنكمّل الفراغات بتقديرات.

## الناقص (مسجّل)

- **البورتريهات (`units/portrait/*_90.jpg`)** — مش عندنا؛ الشيتات الـ٢٦ اترفعت.
- **٥ مباني في `BuildingRes.dat` مالهم فن** على الـCDN.
- **مصدر `tower_base_*` / `tower_head_*` مش مثبت** — محتاج تأكيد من فكّ الـSWF.
- **تعارض `resource`**: `resource-list.txt` بيعلّم الـ١٦٥ كلهم `[SRV]`، والتقرير بيقول ١٢٢ سيرفر و٤٣ مضمّن — محتاج تقاطع.

## ملفات محلل الشجرة (٢٠٢٦-١٢-١٧)

١٥ ملف وصلوا من المحلل واترفعوا زي ما هم. كلهم مسجّلين في `docs/file-index.csv`.

| المسار | بايت | إيه هو |
|---|---|---|
| `docs/analysis/id-links.md` | 10,933 | مستند الربط: <id> بـ type_id (نسخة مكمّلة) |
| `data/deps-building-to-building.csv` | 15,085 | تبعيات مبنى→مبنى |
| `data/deps-research-to-building.csv` | 47,271 | تبعيات بحث→مبنى |
| `data/unit-sounds.csv` | 3,892 | أصوات الوحدات |
| `data/units-full.csv` | 101,391 | جدول الوحدات الكامل |
| `data/unit-type-ids.csv` | 24,849 | معرّفات أنواع الوحدات (١٨٨ صف) |
| `docs/analysis/asset-map.md` | 3,657 | خريطة الأصول |
| `docs/analysis/ui-panels.md` | 2,686 | لوحات الواجهة |
| `data/building-hit-clips.csv` | 1,861 | مقاطع إصابة المباني |
| `data/asset-symbols.csv` | 23,200 | رموز الأصول |
| `data/ui-panels.csv` | 56,098 | جدول لوحات الواجهة |
| `docs/analysis/pve-structure.md` | 3,598 | بنية PvE |
| `data/pve-missions.csv` | 549,973 | مهام PvE |
| `data/pve-placements.csv` | 8,330 | توزيعات PvE |
| `data/pve-army-position.csv` | 147,372 | مواضع جيوش PvE |

**ملاحظة:** `docs/analysis/id-links.md` اترفع بالنسخة المكمّلة (١٠٬٩٣٣ بايت) وبتحل محل النسخة الأولى (٩٬٠٣٥ بايت).

## نسخ الموبايل — مرفوضة (٢٠٢٦-١٢-١٧)

**قرار محمد:** نسخ الموبايل (Android/APK/AIR) **مرفوضة** — «مش عايزها دي زبالة ابعدو عنها» (٠٨:٤٨) · «دي غلط لإنها من موبايل مش النسخة المطلوبة» (٠٩:٤٩).

اتنزّل بناء موبايل روسي مرة واحدة للفحص واتشال من الريبو. **مفيش أي ملف موبايل في الريبو.** النطاق: **نسخة الفيسبوك ٢٠١٢–٢٠١٥**.

## ملفين جداد من المحلل (٢٠٢٦-١٢-١٧)

| المسار | بايت | إيه هو |
|---|---|---|
| `docs/analysis/table-consumers.md` | 2,772 | من بيقرأ كل جدول (محلل الشجرة) |
| `data/table-classes.csv` | 5,134 | فئات الجداول |


## بلوك ٦ من المحلل (٢٠٢٦-١٢-١٧)

| المسار | بايت | إيه هو |
|---|---|---|
| `docs/analysis/foreign-keys.md` | 5,226 | المفاتيح الأجنبية بين الجداول |
| `data/foreign-keys.csv` | 1,581 | جدول المفاتيح الأجنبية |
| `docs/analysis/heroes.md` | 4,470 | الأبطال/الجنرالات |
| `docs/analysis/pve-structure.md` | 6,867 | بنية PvE (نسخة محدّثة ٦٬٨٦٧ — تحل محل السابقة) |


## مسار اللغة العربية — الحصيلة (٢٠٢٦-١٢-١٧)

`docs/analysis/language-search.md` — **مقفول**: **١٬٧٦٣ مسار** اتجرّبوا على CDN البيلد (**صفر نتيجة**) + بناء AIR روسي كامل اتفحص (**`ar_SA` = ٠**).

**الاستنتاج (فرضية قوية مش إثبات):** التوطين كان بيتشحن **بناء كامل لكل لغة** (`{لغة}_{منصة}_{نسخة}`)، والنسخة العربية كانت بناء `ar_SA` على هوست/فيسبوك ما وصلناش له.

**الأدلة:** `config.xml` فيه `locale=zh_CN` ومفيش أي مسار لغة · `dll.xml` فيه ٣ URLs بس · `client.swf` فيه ١٣٠ `zh_CN` و٨٦ جدول مضمّن و`ar_SA` مرة واحدة كتوكن و**صفر نص عربي** · ٤ هوستات جديدة في الـSWF الروسي كلها `dns=none` · Wayback = **٥٠٣ Temporarily Offline**.


## بلوك ٧ من المحلل (٢٠٢٦-١٢-١٧)

| المسار | بايت | إيه هو |
|---|---|---|
| `docs/analysis/combat-model.md` | 5,874 | نموذج القتال |
| `docs/analysis/reference-map.md` | 4,747 | خريطة المراجع |
| `docs/analysis/foreign-keys.md` | 7,256 | المفاتيح الأجنبية (نسخة محدّثة ٧٬٢٥٦) |
| `docs/analysis/asset-map.md` | 4,491 | خريطة الأصول (نسخة محدّثة ٤٬٤٩١) |


## تدقيق الحزمة — مبنى ضد المتضرر (٢٠٢٦-١٢-١٧)

**١٩ مبنى** اتقارنوا (أصل / متضرر / مهدوم). الشريحة البصرية: `docs/analysis/building-damage-sheet.png`.

- **11** صف فيه اختلاف مقاس (متضرر أو مهدوم) — **مش عيب**: كل حالة سبرايت مستقل بمرساة في `BuildingRes.dat`.
- **`GunTurret`** مالوش نسخة متضررة.
- الفحص البصري: الحالات الثلاثة مختلفة وواضحة، مفيش نسخة مكررة ولا فريم مقصوص.


## الفن مقابل الداتا — إيه الناقص (٢٠٢٦-١٢-١٧ · مصحّح)

| الحالة | العدد |
|---|---|
| فن كامل (فيه `top*` أساسي) | **٣٤** |
| فن جزئي (حالات بس) | **٥** |
| مفيش فن | **٢٧** |
| **الإجمالي** | **٦٦** |

**الـ٢٧ (سبب واحد لكل صف، مجموعهم ٢٧):** اسم فاضي **٨** · زينة/مدن **٦** · `SPARE` **٥** · `baseurl` بدون فن **٣** · برج/فخ **٣** · تاني **٢** (`Group camp` · `Arms Center`).

**تصحيحات:** `RedSquare`/`StateBuilding` عندهم حالات على الـCDN (نزّلناها) · `Scrap Metal` عنده `doo/lv1/cars.png` · `OilPump`/`MetalStorage` كانوا ناقصين `top.1.png` واتنقلوا من بيلد الموقع (الـCDN ٤٠٤) · **أرقام `BuildingRes.dat` متطابقة مع `building_data` من ١–٤٠** (٢٤/٢٧ نفس الاسم بنفس الرقم، والـ٣ حالاتهم مشروحة في التقرير).

التفاصيل: `docs/analysis/building-art-gap.md` · `data/building-art-gap.csv`


## `footprintStatus` — عُرف التسجيل (٢٠٢٦-١٢-١٧)

`file-index.csv` فاضل **٦ أعمدة** زي ما هو (مفيش عمود سابع، عشان أي أداة بتقراه ماتتكسرش). حالة الأرض بتتكتب **آخر عمود `status`** كده:

- `footprintStatus=KNOWN` — المقاس من الكود/الفريم (مصدر موثّق).
- `footprintStatus=SUBSTITUTE` — المبنى والفن موجودين بس **مقاس الأرض مش موثّق** (كليب فاضي في الفريم).
- `footprintStatus=NONE` — مفيش فن ولا مقاس.

**المبانٍ الأربعة الجديدة (`SlaveRoom` · `HeroesCenter` · `WarCollege` · `Trap`) = `SUBSTITUTE`** — الفن أصلي وموجود، بس الـfootprint بيتقاس من فريم اللعبة مش من السبرايت، ومفيش رقم مخترع.

**ملاحظة على `building-footprint.md`:** جدوله فيه **٨٢ سطر** بـ**٦٧ id فريد**، و**٧ ids مكررة** (20 · 30 · 40 · 45 · 55 · 56 · 59) = ١٥ سطر مكرر. مسجّل زي ما هو، مش مصحّح من عندنا.


## أرقام مفتاحية (٢٠٢٦-١٢-١٧)

**٣٠ من ٥٥ مبنى عندهم أصل فن** (`has_base`، من الريبو) · **٢٦ بحالات كاملة** (`states_complete`) · **٤٢ بطل hp فاضي في المصدر** (1100–1141) — فجوة في اللعبة · **الأسماء العربية في `building-names.csv`/`unit-names.csv` ترجمتنا (`translation_ar_ours`) مش أسماء اللعبة**.
