# تحليل كود اللعبة — الفهرس

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `source/client.swf` (12,120,873 بايت · CWS/zlib · SWF v11) |
| ملفات مساندة | `source/config.xml` · `source/dll.xml` |
| الجداول المستخرجة | `data/swf-tables/RedWar_<name>_zh_CN.tsv` (43 ملف) + `data/swf-tables-utf8/` (43) |
| المخرج | `docs/analysis/` (الفهرس ده + `game-tree.md` + الشجرة + المخطط + الاعتماد + الموارد) |
| الأمر/السكربت | `docs/analysis/scripts/README.md` |
| خريطة كل الداتا | **`docs/analysis/DATA-MAP.md`** |

**الخلاصة في ٦ سطور:**
- **43 جدول بيانات مضمّن جوه `client.swf`** كـ`DefineBinaryData` ids **5168–5212** · ترميز **GBK** · فواصل **tabs**.
- **165 مدخل** في سجل `resource` بـ`config.xml` بيتم طلبهم من التخزين/السيرفر — **صفر تقاطع** بينهم وبين الـ43 المضمّنين (المجموعتين منفصلتين: 43 محلي + 165 من الشبكة = 208 اسم).
- **شجرة الاعتماد:** Command Center (`id 14`) مجاني وكل حاجة معلّقة عليه → Metal Factory / Oil Pump → Barracks (`29`) → Rifleman → Gun Turret (`21`).
- **13 صف مش مباني** لازم يتشالوا من أي شجرة: **5 باسم `SPARE`** (ids 8 · 12 · 15 · 16 · 18) + **8 صفوف فاضية الاسم** (ids 32–39).
- **Laser Cannon** و**Tesla Coil** مربوطين بـ`Command Center lv99` — يعني مش قابلين للفتح في اللعب العادي.
- **مفيش أي نص عربي في العميل** — أي تعريب في المشروع ده شغل من عندنا، مش من الأصل.

## الملفات

| الملف | إيه ده | أهم اللي فيه | الحالة |
|---|---|---|---|
| `DATA-MAP.md` | خريطة الداتا الكاملة | كل قطعة: مسارها الخام · مسار تحليلها · حالتها · الثغرات | **خلص** |
| `game-tree.md` | التقرير الكامل لتحليل `client.swf` | هوية اللعبة (`Thor` 2.1.8 · qzoneuu · zh_CN) · شجرة الـclasses · الجداول المضمّنة · شجرة الاعتماد · الموارد · المخالفات · حدود التحليل | **خلص** |
| `classes-tree.txt` | شجرة الـclasses من الـABC (5,043 سطر) | 4,436 class في 583 package · أكبر حزمة `com.sincetimes.redwar.game.comnunicate.protocol` = 960 class · أسماء مبهمة معلّمة `?_-xxx?` | **خلص** |
| `tables-schema.md` | مخطط الـ43 جدول المضمّنة | لكل جدول: `DefineBinaryData id` · عدد الصفوف · عدد الأعمدة · أسماء الأعمدة | **خلص** |
| `building-deps.txt` | شجرة اعتماد المباني من `buildingData` | 66 سطر · `id | name | type | size | order | L1 requires | L1 r1 | L1 r2 | L1 time | levels` | **خلص** |
| `resource-list.txt` | قائمة `resource` من `config.xml` | 165 مدخل (اسم:نسخة) — موديولات/جداول بتُطلب من السيرفر/التخزين | **خلص** |
| `scripts/` | أوامر إعادة التشغيل | FFDec + Python — يخلي أي حد يعيد توليد كل ملف فوق من `source/client.swf` | **خلص** |

## أرقام مثبتة من الملف نفسه

| الحقيقة | القيمة |
|---|---|
| الاسم الداخلي / النسخة / المنصّة | `Thor` · `2.1.8` · `[qzoneuu]` (من `source/config.xml` → `<app>`) |
| عدد الـtags في الـSWF | 5,659 (منها `DoABC` واحد · `SymbolClass` واحد بـ700 رمز · 45 `DefineBinaryData`) |
| عدد الـclass / package | 4,436 class · 583 package (من `DoABC`) |
| الجداول المضمّنة | 43 جدول (ids 5168–5212، منها 5208 و5210 كود AS2 مش جداول) |
| سجل `resource` | 165 مدخل · تقاطع مع الـ43 = **صفر** |
| لوحات الواجهة في `dll.xml` | 385 `<panel>` |
| أطول جدول | `techData` = 941 صف · `pveArmyPosition` = 2,358 صف · `pvpNpcArenaArmy` = 1,235 · `npcDefBase` = 835 |
| مبانٍ في `buildingData` | 66 صف · منها 13 مش مباني (5 SPARE + 8 فاضية) · 584 ليفل |
| وحدات في `armyData` | 188 صف · 1,484 ليفل |

## مرتبط

- مطابقة أعمدة شغلنا مقابل الـSWF: `docs/column-mapping.md`
- الفروق الرقمية: `docs/diff-vs-swf.md`
- صفوف SPARE: `docs/spare-rows.md`
- مصادر أعمدة الدفاعات: `docs/defenses-sources.md`
- جداول السيرفر: `docs/server-tables.md`
