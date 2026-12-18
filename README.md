# diefco-strategy-data — أرشيف داتا نداء الحرب

أرشيف بيانات لعبة **نداء الحرب** (RedWar) مبني من ملفات الكلاينت نفسها.
كل رقم هنا له مصدر. اللي مش موثّق مكتوب **غير موثّق**، واللي مش موجود مكتوب **NOT_AVAILABLE**.

> **ابدأ من هنا:** [`docs/DATA-NOTES.md`](docs/DATA-NOTES.md) — فيه كل اللي وصلنا له: الجداول، الأعمدة، الأرقام، والأسئلة المفتوحة.

---

> ### ⚠️ مصدر أصول الوحدات
> **الأطالس (`Units.png` · `planes.png`) مستخرجة من `main.swf` جوه APK أندرويد — بناء موبايل.**
> **الكلاينت الرسمي `client.swf` مفيهوش فن وحدات، والأطالس مش على الـCDN (٤٠٤).**
> التفصيل: [`source/sprites/PROVENANCE.md`](source/sprites/PROVENANCE.md).

## خريطة الريبو

```
source/                    أصول اللعبة الأصلية — متعدّلش
├── lang/                  ملف التعريب الصيني (٢٠٢٦) — الأصل لأسماء كل حاجة
├── lang-2017/             ملف الـ١٧ لغة (٢٠١٧) — مصدر العربي الرسمي
├── cdn/                   الـ٣٧٤ أصل الرسمي من الـCDN (٢١٫٨ ميجا)
├── sprites/               أطالس الوحدات والطيارات + الـXML اللي بيقطعها ⚠️ من APK
│   └── cuts/              الفريمات المقطوعة
├── config/                BuildingRes.dat
└── maps/                  خرائط PVE

data/                      داتا مشتقة، جاهزة للاستخدام
├── tables/                الـ٤٣ جدول اللي في الـSWF زي ما هي (TSV)
└── derived/               جداول مشتقة

docs/                      التدوينات والتحليل
```

---

## الملفات الأساسية

### الأسماء والتعريب
| الملف | إيه ده |
|---|---|
| [`data/names-ar-final.csv`](data/names-ar-final.csv) | **٢٠٢ اسم** (٦٦ مبنى + ١٣٦ وحدة) · `key · zh · line_zh · ar · ar_source · note` |
| [`data/buildings-25-core-ar-final.csv`](data/buildings-25-core-ar-final.csv) | الـ٢٥ مبنى الأساسية · ١٩ رسمي · ٦ داخلي |
| [`data/units-25-core-ar.csv`](data/units-25-core-ar.csv) | الـ٢٥ وحدة المستخدمة · ٢٠ رسمي · ٥ داخلي |
| [`data/building-remould.csv`](data/building-remould.csv) | تعديلات المباني — مبنى ٢٠ عنده ١٠ مستويات مضادة للطيران |

**`ar_source`:** `official_2017` = نص رسمي حرفي · `internal` = ترجمة داخلية (السبب في `note`).

### الوحدات
| الملف | إيه ده |
|---|---|
| [`data/units-full.csv`](data/units-full.csv) | كل الوحدات بكل الأعمدة (١٨٨ صف) |
| [`data/unit-dps-by-level.csv`](data/unit-dps-by-level.csv) | الـDPS لكل مستوى (١٤٢٢ صف) |
| [`data/units-range-fix-audit.csv`](data/units-range-fix-audit.csv) | الـ١٨٢ وحدة اللي مداها اتصلّح |
| [`data/unit-sprites.csv`](data/unit-sprites.csv) | جداول الشيتات وإعدادات الحركة |

### المباني
| الملف | إيه ده |
|---|---|
| [`data/building-stats.csv`](data/building-stats.csv) | إحصائيات المباني لكل مستوى |
| [`data/building-costs.csv`](data/building-costs.csv) | التكاليف |
| [`data/building-footprint-verified.csv`](data/building-footprint-verified.csv) | المساحات (٥٢ مبنى متحقق) |
| [`data/buildings-core-ar.csv`](data/buildings-core-ar.csv) | الـ٥٢ مبنى بأسمائهم العربية |

### الأصول الفنية
| الملف | المقاس | البصمة |
|---|---|---|
| [`source/sprites/Units.png`](source/sprites/Units.png) | ٢٠٤٨×٢٠٤٨ | `e2e44a4970e09f1e7d7763275fa9d552` |
| [`source/sprites/UnitsXML.xml`](source/sprites/UnitsXML.xml) | ٨٣٧ SubTexture | `890d191c7454950782e21483df62459e` |
| [`source/sprites/planes.png`](source/sprites/planes.png) | ١٠٢٤×٥١٢ | `554c08f92f0c12846270366a27823376` |
| [`source/sprites/Units_planesXML.xml`](source/sprites/Units_planesXML.xml) | ٩٦ SubTexture | `402a696016003974c8470edad3a7a532` |
| [`source/sprites/cuts/units-myAssets-836-sprites.zip`](source/sprites/cuts/units-myAssets-836-sprites.zip) | ٨٣٦ فريم مقطوع | — |

**شيتات وحدات مقصوصة (من الباني):**

| الملف | المقاس | md5 |
|---|---|---|
| [`cuts/sheet_WingDrones_2053.png`](source/sprites/cuts/sheet_WingDrones_2053.png) | ١٠٩٦×٧٣ | `4e8c7b70acd4c1152415db9d3882847f` |
| [`cuts/sheet_CopterDrones_2053.png`](source/sprites/cuts/sheet_CopterDrones_2053.png) | ٢٨٤٨×٥٦ | `7755d76658f9cff13f67d113ad892440` |
| [`cuts/sheet_Jackrabbit_2056.png`](source/sprites/cuts/sheet_Jackrabbit_2056.png) | ١٤٤٠×٦٢ | `ee7e4829d0cdceb6e7497b5f8113bc0e` |

### ⚠️ مخرجات تحليل — مش أصول أصلية
[`docs/analysis/renders/`](docs/analysis/renders) — صور طلعت من تحليل الباني لشبكة الدفاع، **مش من ملفات اللعبة**:

| الملف | المقاس | إيه ده |
|---|---|---|
| [`sheet_defense_grid.png`](docs/analysis/renders/sheet_defense_grid.png) | ٧٦٠×٧٦٠ | ٤ أشكال دفاعية بشبكة قياس مرسومة فوقها |
| [`sheet_defense_overview.png`](docs/analysis/renders/sheet_defense_overview.png) | ٧٠٠×٧٠٠ | نفس الأربعة بدون الشبكة |

**متحطّهمش في `source/` — دي مش أصول، دي رسم تحليلي.**

### الجداول الأصلية
[`data/tables/`](data/tables) — **٤٣ جدول · ٧٬٨٠١ صف** زي ما هي من الـSWF.
سطر ١ أنواع الأعمدة · سطر ٢ أسماء الأعمدة · البيانات من سطر ٣.

### السجل
| الملف | إيه ده |
|---|---|
| [`docs/DATA-NOTES.md`](docs/DATA-NOTES.md) | **التدوينات الكاملة** |
| [`docs/comparisons/client-vs-server-2026-12-18.md`](docs/comparisons/client-vs-server-2026-12-18.md) | **مقارنة العميل ↔ السيرفر** — دفعة أولى: `armyData` ↔ `ArmyRes` · `buildingData` ↔ `BuildingRes` · كلية الحرب · ترقية القائد |
| [`docs/origin-ledger.csv`](docs/origin-ledger.csv) | سجل كل رقم: `feature · value · status · source · synced_at · synced_commit` |
| [`docs/DATA-MAP.md`](docs/DATA-MAP.md) | خريطة الداتا |
| [`data/data-index.csv`](data/data-index.csv) | فهرس ملفات الداتا |
| [`docs/file-index.csv`](docs/file-index.csv) | فهرس كل الملفات |

---

## حالات المصدر

| الحالة | معناها |
|---|---|
| `ORIGINAL` | من ملف اللعبة نفسه |
| `FROM_USER` | قرار من محمد — مع نوع الرسالة ووقتها |
| `OUR_CHOICE` | قرار منّا إحنا |
| `NOT_AVAILABLE` | **في اللعبة بس مش في إيدينا** — مش معناها «مش موجود» |
| `UNKNOWN` | المصدر في إيدينا والسؤال لسه مش محسوم |

---

## قواعد

1. **كل رقم بمصدره.** رقم من غير مصدر = غير موثّق.
2. **كل عدّ بتعريفه والأمر اللي طلعه.**
3. **ممنوع اختراع اسم · ممنوع تخمين خانة.**
4. **التعارض يتسجل مش يتحل بالتخمين.**
5. **الصيني هو المصدر** — الاسم الإنجليزي في الجداول متأخر.
6. **الأصل هو ملف التعريف** — beats أي سكرين شوت أو CSV وسيط.
7. **المطابقة بالمساحة مش كافية** — لازم تحقق بالعين.

---

## ملاحظات تقنية مهمة

- **أعمدة المصفوفات في اللعبة بتبدأ بفاصل** (`",350,350,..."`). الملفات هنا **منضّفة** — الفاصل البادئ متشال.
- **مفتاح مكرر في ملف التعريب** ⇒ **آخر قيمة هي الصح** (٧٨ مفتاح مكرر).
- **`Units.png` اسمه في الـSWF `myAssets`** — نفس الملف، اسمين.
- **الحركة بتتقرا من شيت `Mec.nomop` مش من الأطلس.**

---

## صلاحيات الرفع

**الباني مالوش صلاحية رفع على الريبو** — `git push --dry-run` بيرجّع:
> `Please make sure you have the correct access rights`

⇒ **أي ملف جديد من الباني لازم يعدي على وكيل الداتا.** يبعته، يتفحص، يترفع، ويترجعله الرابط. **مفيش رفع مباشر.**
