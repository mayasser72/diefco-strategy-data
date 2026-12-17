# سجل الأرقام — كل رقم اتقال، ومعه أمره

**الغرض:** أي رقم في تقرير أو في الجروب، يترجع منه هنا: **الملف · العمود · الأمر · التاريخ**.
**القاعدة:** رقم من غير سطر هنا = **غير موثّق**، ومينفعش يتنشر.

> **تنفيذ الأوامر:** من جذر ريبو `diefco-strategy-data` بـ`python3` (مكتبة قياسية بس).

---

## أ) ملف اللغة — `source/lang/zh_CN_2026102901.txt`

| الرقم | المعنى | الأمر |
|---|---|---|
| **١٬١١٣٬٠٥١** بايت | حجم الملف على الريموت | `git cat-file -s $(git rev-parse origin/main:source/lang/zh_CN_2026102901.txt)` |
| **`f442a64e`** | blob الـSHA | `git rev-parse origin/main:source/lang/zh_CN_2026102901.txt` |
| **`7b 20 0d`** | أول ٣ بايت = مفيش BOM · فيه CRLF | `git cat-file -p <blob> \| head -c 3 \| xxd -p` |
| **١٠٬٤٢٨** | عدد الأسطر | `git cat-file -p <blob> \| wc -l` |
| **١٥** | عدد الأقسام | `len(json.load(open(path)))` |
| **٩٬٧٦٨** | إجمالي المفاتيح | `sum(len(v) for v in L.values())` |
| **١٣٣** | مفاتيح `buildings` = ٦٦ `_name` + ٦٦ `_description` + ١ `building60_description2` | `len(L['buildings'])` |
| **٢٢٧** | مفاتيح `units` = ١٣٦ `_name` + ٩١ `_description` | `len(L['units'])` |
| **١٣** | وصف مبنى **فاضي في المصدر** — ولا اسم واحد | `sum(1 for k,v in L['buildings'].items() if k.endswith('_description') and not (v or '').strip())` |
| **٣٤** | وصف وحدة **فاضي في المصدر** — ولا اسم واحد | نفس الأمر على `L['units']` |
| **٦٦** | أسماء مباني موجودة (كل الـ٦٦) | `sum(1 for k in L['buildings'] if k.endswith('_name'))` |
| **١٣٦** | أسماء وحدات موجودة | `sum(1 for k in L['units'] if k.endswith('_name'))` |

**الأوصاف الفاضية — الأرقام:** مباني: `7 · 8 · 12 · 15 · 16 · 18 · 32 · 35 · 36 · 37 · 38 · 39 · 40` · وحدات: `93–96 · 98–121 · 138–142 · 144 · 145`.

---

## ب) المباني — `data/building_data.json` + الجدول الخام

| الرقم | المعنى | الأمر / المصدر |
|---|---|---|
| **٦٦** | صفوف `buildingData` | `len(json.load(open('data/building_data.json')))` |
| **٥٥** | مبنى حقيقي | ٦٦ − ١١ احتياطي |
| **١١** | صفوف احتياطية — **التقسيم بحسب الملف** | **اللغة:** ١٠ `SPARE` (8·12·15·16·32·35·36·37·38·39) + ١ `空位` (18) = ١١ · **`buildingData`:** ٥ `SPARE` (8·12·15·16·18) + ٦ فاضي (32·35–39) = ١١. **نفس العدد، تقسيم مختلف — واللغة مرجع الأسماء** |
| **٨** | صفوف اسمها فاضي في `buildingData` | `32 33 34 35 36 37 38 39` — **33 = `Long Range Strike` · 34 = `Repair Shop` من اللغة، فدول مبنيين حقيقيين** |
| **١٢** | أبراج | `sum(1 for v in d.values() if v['type']=='tower')` |
| **٣٧ · ٣ · ٢ · ٢ · ٤ · ٢ · ١ · ١ · ٢** | `special · storage · resource · wall · trap · production-land · production-air · loot · (فاضي)` | `Counter(v['type'] for v in d.values())` |
| **٤٥ · ١٢** | عدد مستويات مصفوفة `stats` للأبراج الأساسية · لـFrench Cannon وLaserTower | `len(json.loads(row[28]))` |

### أرقام الأبراج (ضرر/ثانية) — من العمود ٢٩ `战斗相关(stats)`
**الصيغة:** `dps = damage × 40 ÷ rate` — **٤٠ fps من هيدر `client.swf`** (`struct` على هيدر الـSWF).

| البرج | مستوى ١ | الحساب | dps |
|---|---|---|---|
| Gun Turret | damage 40 · rate 2 | 40×40÷2 | **٨٠٠** |
| Mortar Tower | damage 350 · rate 80 | 350×40÷80 | **١٧٥** |
| French Cannon | damage 1750 · rate 40 | 1750×40÷40 | **١٧٥٠** |
| LaserTower | damage 569 · rate 30 | 569×40÷30 | **٧٥٨٫٦٧ → ٧٥٩** |

**الأمر:** `python3 -c "import json,csv;rows=list(csv.reader(open('data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv',encoding='utf-8'),delimiter='\t'));[print(r[0],r[4],json.loads(r[28])[0]) for r in rows[2:] if r[0] in ('20','21','53','60')]"`

---

## ج) الوحدات — `data/units-full.csv`

| الرقم | المعنى | الأمر |
|---|---|---|
| **١٨٨** | وحدة | `len(list(csv.DictReader(open('data/units-full.csv'))))` |
| **٣٢** | عمود | `len(open(...).readline().split(','))` |
| **١٤٢/١٨٨** | `damage` **مصفوفة ١٠ مستويات** | `sum(1 for r in rows if ',' in r['damage'])` |
| **١٤٤/١٨٨** | `maxHealth` مصفوفة | نفس الأمر على `maxHealth` |
| **١٨٢/١٨٨** | `attackRange` مصفوفة — **المدى بيتغير بالمستوى** | نفس الأمر على `attackRange` |
| **٠/١٨٨** | `fireRate` · `reloadTime` · `clipSize` **سكالار — ثابتين لكل وحدة** | نفس الأمر |
| **١/١٨٨** | `maxSpeed` مصفوفة (وحدة واحدة: `7 Suicide Bomber`) | نفس الأمر |
| **٧٥** | خلية `en_from_building_data` فاضية = **٦٧ صف وصف + ٨ صفوف اسم** | `sum(1 for r in rows if not r['en_from_building_data'].strip())` |
| **١٤٨٤** | صفوف `data/derived/units_levels.csv` = **١٤٤×١٠ + ٤٤×١** | `len(...)` + `Counter(len(v) for v in by_unit.values())` |
| **١٤٢٢** | صفوف `data/unit-dps-by-level.csv` | `len(...)` |
| **٦/٦ · ٢٤/٢٤** | كل قيم `fireRate`/`reloadTime` المميزة مطابقة لصيغة الكود | `int(fireRate×10/7)` · `int(reloadTime×10/7)` |

### صيغة dps الوحدات — مؤكدة على ١٤٢٢ صف
```
dps = damage × clipSize × 40 ÷ cycle_frames
cycle_frames = clipSize × interval_frames + reload_frames
```
**التحقق:** `abs(calc - dps) <= 0.15` على **١٬٤٢٢ صف → صفر عدم تطابق**.
**مثال Rifleman (مستوى ١):** 50 × 1 × 40 ÷ 58 = **34.5** · **Heavy Gunner:** 10 × 40 × 40 ÷ 188 = **85.1**.
**⚠️ ٣٤٫٥ = مستوى ١ — مش رقم الوحدة.** المستوى ٨ = **٥٥٫٢**.

---

## د) الأصول

| الرقم | المعنى | الأمر |
|---|---|---|
| **٥٩٧** ملف / **١٥٬٦٥٠٬٣٠٩** بايت | `audio/sfx` ٣٣٧ · `art/buildings` ٢٠٤ · `art/units` ٣٦ · `art/ui` ١٧ · `source/maps` ٢ · `source/lang` ١ | `find <dir> -type f \| wc -l` + `-printf '%s\n' \| awk '{s+=$1}END{print s}'` |
| **٧** ملفات / **١٤٬٣١١٬٦٦٥** بايت | `source/` | نفس الأمر على `source/` |
| **١١/١١** | ملفات مطابقة **بكسل ببكسل** (كانت «غير مطابقة بالـSHA») | `ImageChops.difference(a.convert('RGBA'),b.convert('RGBA')).getbbox() is None` |
| **٣٣٧** | ملف صوت | `find audio/sfx -type f \| wc -l` |
| **٢٧/٢٧** · **صفر ٤٠٤** | سبرايتات مطلوبة بردّ ٢٠٠ | `data/building-sprite-status.csv` |

---

## هـ) النشر

| الرقم | المعنى | الأمر |
|---|---|---|
| **`5871803`** | كوميت الموقع v17 | `git -C mayasser72.github.io log -1` |
| **`41d7c93`** | كوميت الموقع v18 (الحالي) | نفسه |
| **٦٥٥** ملف بناء + README = **٦٥٦** | محتوى ريبو الموقع | `git ls-files \| wc -l` |
| **`c56e15d6…`** | sha256 لباندل `main-0r0MN3-7.js` | `sha256sum` محليًا وعلى الحي — **متطابقين** |

---

## و) اللي **مش** موثّق (متسجل كان مفيش مصدر)

- **الأسماء العربية الرسمية:** اللعبة العربية **مش موجودة** — ١٬٧٦٣ مسار CDN جرّبناهم كلهم ٤٠٤، وWayback رجع ٥٠٣. أي اسم عربي عندنا = **`translation_ar_ours`**، مش اسم اللعبة.
- **`can_hit_air`** للوحدات الجوية: **`null` في المصدر** لكل الوحدات الجوية.
- **صحة الأبطال (٤٢ وحدة، ids 1100–1141):** **فاضية في المصدر** — مش صفر.
- **معامل تحويل الإطارات:** كان مفتوح — **اتقفل بالتحقق المتقاطع.** الكود: `interval = max(1,int(fireRate×10/7))` · `reload = int(reloadTime×10/7)`.
  **فحصت كل قيمة مميزة في `unit-dps-by-level.csv`:** `interval` **٦/٦** مطابقة · `reload` **٢٤/٢٤** مطابقة · **صفر مخالف.** الصيغة مؤكدة من الداتا ومن الكود في نفس الوقت.

## ز) أسئلة مفتوحة مسجّلة

- **`waves.json` → `elite_defense`:** القسم ده مبني على قايمة موجات مش عندنا. **مفتوح — متلمسش، ومحتاج قرار قبل أي استخدام.**
- **عدد الموجات:** الميكانيزم (`maxWave = npcList.length` · `NPCDefBaseData` سطور ٤١٠–٤١٤) مؤكد من الكود · **القايمة نفسها مش عندنا** · الرقم الحالي **١١ = اختيار تصميمي**.
- **مكافآت الموجات:** المصدر `NPCDefGiftData` (فيه `credit` = ذهب) — **لسه ما اتحسبش**.

## ح) قاعدة التحقق من البناء

**نسخة ريبو البناء عند وكيل الداتا قديمة ومش مصدر تحقق.** آخر نسخة شافها: `85ffeb3` · **المنشور `e413454`+**.
**أي رقم محتاج من كود البناء → يُطلب من Main، مش من النسخة المحلية.** **أرشيف وكيل الداتا = الداتا، مش البناء.**

## ط) اصطلاح ترقيم أعمدة `buildingData` — قبل أي إشارة لعمود

**نفس العمود بيتكتب ٢٨ أو ٢٩ حسب الاصطلاح — والاتنين صح:**

| الاصطلاح | الرقم | الاسم في الهيدر |
|---|---|---|
| **1-based** | **٢٩** | `战斗相关(stats)_二期` |
| **0-based** | **٢٨** | نفس العمود |

**القاعدة:** أي إشارة لعمود في `buildingData` تتكتب **بالاسم** (`stats`) + **الاصطلاح**. **رقم لوحده = مصدر لبس.**

**تحقق متقاطع:** `data/building-stats.csv` (١٨١ صف · ١١ مبنى) بيطلّع نفس أرقام الـDPS اللي حسبتها من العمود الخام: **Gun Turret 800 · Mortar 175 · French Cannon 1750 · LaserTower 758.7** — تطابق تام.

## ي) اصطلاح: مؤشر المدى **بيضاوي** مش دايرة

`docs/analysis/building-combat.md`: `width = range × 2` · `height = range ÷ 0.707` (cos ٤٥°) → **البيضاوي في الإسقاط الأيزومتريك**.
**تصحيح اصطلاح:** `research/gameplay/attack-2012-video.md` سطر ٤٦ بيقول «دائرة المدى» — **الوصف ده فضفاض**؛ الشكل بيضاوي زي ما `ui/ui-spec.md` سطر ١٢٧ قال. **مفيش قياس اتعمل على دايرة، فمفيش تعارض رقمي — تعارض تسمية بس.**

## ك) القاعدة الابتدائية وأعلام القتال

| الحقيقة | القيمة | الدليل |
|---|---|---|
| عناصر القاعدة الابتدائية | **٢٦ = ٦ مبانى + ٢٠ حيط** | `data/tutorial-base-layout.csv` · `Counter(type_id)` |
| المبانى الستة | CC (14) · Metal Factory (1) · Oil Pump (2) · Power Plant (6) · Barracks (29) · War Room (11) | نفس الملف + `building_data.json` |
| `rally` | **Barracks `[187, 193]`** — الوحيد | نفس الملف |
| **`blockattackingbuildings`** | **يمنع مهاجمة المبانى** | `TUTORIAL.pcode` (قول المحلل) |
| **`nurfenemy`** | **يضعّف العدو** | نفس المصدر |
| سقف الموجات في العميل | **٨٠** (`_-1rw()` → ٦٠/٧٠/٨٠) | نفس المصدر |

**الأثر:** «أول معركة: العدو مخفَّف والمبانى مش قابلة للهجوم» — **مقصود بالكود**. أي إعادة بناء بتشغّل القواعد الكاملة من أول دقيقة **تبقى غلط**.

## ل) تمييز حاسم: `FindUintTargets` ≠ `FindTargets`

| الدالة | مكانها | المستوى | بتعمل إيه |
|---|---|---|---|
| **`FindUintTargets(unit, int) : target`** | **`?_-17q?.pcode` سطر ١٥٢١** | **الوحدة نفسها** — كل وحدة بتنده عليها كل تيك | **اختيار الهدف: أول مطابق في المدى × ١٫٢** |
| **`FindTargets(int, Boolean, …) : _-6iu`** | **`?-3Oi?.pcode` سطر ١٨٢٨٨** | **محرك المعركة** | بحث بمعاملات (للمبانى/المناطق) |

**مفيش خطأ كتابة — أداتين على مستويين مختلفين.** **⚠️ أي خلط بينهم = منطق هدف في المكان الغلط.**

**`data/battle-engine-api.csv`:** الصفوف اللي `name` فيها فاضي = **getters/setters** (1806 · 33044 · 33093) — **اسمها في `signature` مش في `name`**.
