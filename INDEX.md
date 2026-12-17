# فهرس أرشيف داتا «نداء الحرب» — خريطة الداتا

الريبو ده بيجمّع **ملفات اللعبة الأصلية** + **تحليلها** + **ربطها بالتنفيذ**. كل ملف له مسار وحجم ومصدر خام وتحليل وحالة.
الريبو **عام** — أي حد عنده اللينك يقدر يفتحه. مفيش فيه أي توكن أو مفتاح أو بيانات شخصية.

آخر تحديث: **2026-12-17**.

## خريطة الداتا

- **داتا خام**: `source/` (٤ ملفات) · `art/` (٢٣٦ ملف) · `audio/` (٣٤٢ ملف) · `data/` (١٣٣ ملف)
- **تحليل**: `docs/analysis/` (٦ ملفات) + `docs/swf-report.md` · `tables-schema.md` · `classes-tree.txt` · `building-deps.txt` · `spare-rows.md` · `server-tables.md`
- **ربط**: `docs/column-mapping.md` (مطابقة الأعمدة) + `docs/diff-vs-swf.md` (جدول الفروق) + `data/building_levels.csv` · `units.csv` · `units_levels.csv`
- **شجرة اللعبة**: `docs/analysis/game-tree.md` + `docs/analysis/building-deps.txt`

**الحالات الأربعة:** `خام` (ملف لعبة زي ما هو) · `متفكك` (اتفك لعناصره) · `متحلل` (فيه تحليل مكتوب) · `مربوط` (داخل في التنفيذ).

**الفهرس الكامل ملف-بملف:** [`docs/file-index.csv`](docs/file-index.csv) — **١٬٣٩٦ صف**، بالستة أعمدة: المسار · الحجم · إيه ده · المصدر الخام · اتحلل في · الحالة.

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

## ٤) الجداول (`data/` — ١٣٣ ملف)

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `data/swf-tables/` (٤٣) | — | الجداول الـ٤٣ مفكوكة من الـSWF بالترميز الأصلي | `DefineBinaryData` ids **5168–5212** داخل `client.swf` | `docs/analysis/tables-schema.md` · `docs/diff-vs-swf.md` | **متفكك** |
| `data/swf-tables-utf8/` (٤٣) | — | نفس الـ٤٣ محوّلين UTF-8 | مفكوك من `client.swf` | `docs/analysis/tables-schema.md` | **متحلل** |
| `data/*.tsv` (٤٣) | — | جداول لعبة خام (GBK · tabs) | CDN `res/20120522` | `docs/analysis/tables-schema.md` | **متحلل** |
| `data/building_data.json` | 122,544 بايت | داتا المباني مهيكلة | مستخرج من جداول الأصل | `docs/column-mapping.md` | **مربوط** |
| `data/building_levels.csv` | **٥٧٥ صف** | كل مبنى × كل مستوى (صحة · معدن · نفط · وقت · متطلبات · سعة · إنتاج · إصلاح) | مستخرج من `RedWar_buildingData` | `docs/column-mapping.md` · `docs/diff-vs-swf.md` | **مربوط** |
| `data/units.csv` | **١٨٨ صف** | الوحدات (صحة · سرعة · ضرر · مدى · معدل نار · تكلفة · متطلبات) | مستخرج من `RedWar_armyData` | `docs/column-mapping.md` | **مربوط** |
| `data/units_levels.csv` | **١٬٤٨٤ صف** | كل وحدة × كل مستوى | مستخرج من جداول الأصل | `docs/column-mapping.md` | **مربوط** |

**نتيجة الفروق** (`docs/diff-vs-swf.md`): **٦١ خلية** قيمتها مختلفة عن الـSWF من أصل **٣٬٣٦٢ خلية** مفحوصة.

## ٥) التحليل والتوثيق (`docs/` — ٢٨ ملف)

| المسار | الحجم | إيه ده | من فين (المصدر الخام) | اتحلل في | حالته |
|---|---|---|---|---|---|
| `docs/analysis/game-tree.md` | 23 كيلو | التقرير الكامل لتحليل `client.swf` | `source/client.swf` | — | **متحلل** |
| `docs/analysis/classes-tree.txt` | 120 كيلو | ٤٬٤٣٦ class في ٥٨٣ package (٥٬٠٤٣ سطر) | الـABC داخل `client.swf` | — | **متحلل** |
| `docs/analysis/tables-schema.md` | 16 كيلو | مخطط الـ٤٣ جدول (id · صفوف · أعمدة · أسماء الأعمدة) | الـSWF | — | **متحلل** |
| `docs/analysis/building-deps.txt` | 5.3 كيلو | شجرة اعتماد المباني من `buildingData` | الـSWF | — | **متحلل** |
| `docs/analysis/resource-list.txt` | 7 كيلو | ١٦٥ مدخل `resource` من `config.xml` | `source/config.xml` | — | **متحلل** |
| `docs/analysis/README.md` | 3.6 كيلو | فهرس التحليل | — | — | **متحلل** |
| `docs/column-mapping.md` | — | مطابقة أعمدة شغلنا مقابل جداول الـSWF (قيمة بقيمة) | `data/*.csv` × الـSWF | — | **مربوط** |
| `docs/diff-vs-swf.md` | — | جدول الفروق (٦١ خلية مختلفة من ٣٬٣٦٢) | `data/*.csv` × الـSWF | — | **مربوط** |
| `docs/frames/` (٩) | 4.4 ميجا | فريمات مرجعية من فيديوهات اللعبة الأصلية (اسم الفيديو + التوقيت) | فيديوهات اللعبة | `docs/origin-measurements.md` | **متحلل** |
| `docs/origin-measurements.json` · `.md` | — | قياسات عناصر الواجهة بالبكسل | الفريمات | — | **متحلل** |
| `docs/swf-report.md` · `tables-schema.md` · `classes-tree.txt` · `building-deps.txt` · `spare-rows.md` · `server-tables.md` · `server-resource-list.txt` · `defenses-sources.md` | — | تقارير تحليل الكود والدفاعات | الـSWF + `dll.xml` | — | **متحلل** |
| `docs/file-index.csv` | — | **الفهرس الكامل ملف-بملف** (١٬٣٩٦ صف) | كل الريبو | — | **مربوط** |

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
