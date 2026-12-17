# تدقيق ملفات التدوين — ٣١٨ ملف MD

**التاريخ:** 2026-12-17 · **السؤال:** ٣١٨ ملف كتير — إيه المفيد وإيه اللي اتجاوزه الزمن؟

## المنهج (عشان الحكم يبقى قابل للمراجعة، مش رأي)
كل ملف اتحط في واحد من ٤:
- **حالي** = بيغذّي شغل النهاردة (الباني بيقرا منه أو بيتحدّث مع كل نسخة).
- **مرجعي** = مصدر مش بيتكرر (بايتات أصلية · قراءة من فيديو/صورة · أرشيف شجرة) — **ميتمسحش حتى لو مش مستخدم يوميًا**.
- **متجاوَز** = فيه ملف أحدث بنفس المعلومة **وبدليل أقوى** (داتا مقاسة بدل قراءة بصرية).
- **سجل عملية** = محضر شغل (بحث فشل · مراجعة · عدّ) — قيمته تاريخية بس.

**مفيش ملفات مكررة بالبايت إلا واحد:** `docs/origin-measurements.md` = `research/origin/origin-measurements.md` (متطابقين تمامًا).

---

## التوزيع

| المجلد | ملفات | بايت | الدور | الحكم |
|---|---|---|---|---|
| `research/` | ٧٣ | ٤٨٨٬٢٥٣ | ٢ منها بس MD في `origin/` — الباقي **٢٣٤ ملف أصول** | **مرجعي** |
| `ui/` | ٤٤ | ٤٢٩٬٧٥١ | تحليل شاشة + مواصفة تنفيذية | **حالي** |
| `(الجذر)` | ٣٦ | ٧٣٠٬٣٥٤ | محاضر شغل ودفعات تحليل | **سجل عملية** أغلبه |
| `units/` | ٣٢ | ١٥٥٬٧٦٧ | كارت لكل وحدة (مشاة/مركبات) | **حالي** |
| `docs/` | ٣١ | ٢٣٧٬٢٢٨ | التحليل الرسمي + الفهارس | **حالي** |
| `mechanics/` | ٢٩ | ١٥٧٬٧٣٨ | ميكانيكا اللعب | **حالي** |
| `defenses/` | ١٧ | ٩٣٬٢٠٢ | الدفاعات | **حالي** |
| `buildings/` | ١٦ | ٦٠٬٤٧٩ | المباني | **حالي** |
| `agents-batch2-2026-12-17/` | ١١ | ٢٨٬١٧٧ | مخرجات دفعة وكلاء | **سجل عملية** |
| `economy/` | ١١ | ٥٥٬٦٥٧ | الاقتصاد | **حالي** |
| `map/` | ١٠ | ٣٠٬٥٤٤ | الخريطة | **حالي** |
| `media/` | ٧ | ١٬٣٠٤٬٥٢٣ | فهارس الفريمات والفيديوهات | **مرجعي** |
| `procedures/` | ١ | ٤٬٣٩٧ | إجراءات | **حالي** |
| **الإجمالي** | **٣١٨** | **٣٬٧٧٦٬٠٧٠** | | |

---

## ١) اللي فعلاً متجاوَز (بالدليل) — ٧ ملفات

| الملف | ليه اتجاوزه | البديل |
|---|---|---|
| `research/gameplay/damage-multipliers.md` | جدول مضاعفات مبني على استنتاج | **`docs/analysis/combat-formula.md`** — مضاعفات من كود اللعبة نفسه (`projectile.armorType1..4`) |
| `research/gameplay/units-stats-cn.md` | أرقام من النسخة الصينية بالعين | **`data/units-full.csv`** (١٨٨×٣٢ من `armyData`) |
| `research/gameplay/infantry-table-2012.md` | جدول مشاة من مصدر تاني | **`data/units-full.csv`** + `data/derived/units_levels.csv` |
| `research/gameplay/ranges-observed.md` | مديات مرصودة بالعين | **`attackRange` في `data/units-full.csv`** (مصفوفة ١٠ مستويات) |
| `research/gameplay/names-ar.md` | أسماء عربية مكتوبة يدويًا | **`data/lang-buildings.csv` · `lang-units.csv`** (المرجع) |
| `research/gameplay/names-glossary.md` | مسرد صيني/عربي | نفس الملفين + **`data/lang-ui.csv`** |
| `research/gameplay/conflicts.md` | تعارضات قديمة | **`docs/analysis/name-conflicts.md`** (محدّث ومربوط بالـid) |

**⚠️ استثناء مهم:** **`research/gameplay/units-star-curves.md` (٢٨KB) مش متجاوَز** — ده **قراءة من كروت اللعبة نفسها على الشاشة** (١★→٨★)، ومفيش في الداتا حاجة تتعادل معاه. **مرجعي.**

---

## ٢) `ui/` — مش تكرار، دول موجتين
٩ أزواج شكلها تكرار، وطلعت **مكمّلة**: `*-panel.md` = **تحليل طويل**، و`*-screen.md` = **مواصفة تنفيذية في قالب موحد** للباني.

| التحليل | المواصفة | الحجم |
|---|---|---|
| `base-hud.md` | `base-hud-screen.md` | ١٧KB ← ٨KB |
| `build-panel.md` | `build-panel-screen.md` | ١٢KB ← ٩KB |
| `shop-panel.md` | `shop-screen.md` | ١١KB ← ٧KB |
| `spy-satellite-panel.md` | `spy-satellite-screen.md` | ١١KB ← ٧KB |
| `training-academy.md` | `training-academy-screen.md` | ٢KB ← ٥KB |
| `development-center.md` | `development-center-screen.md` | ١KB ← ٧KB |
| `building-column-mission-cards.md` | `buildings-column-screen.md` | ١٢KB ← ٥KB |
| `loading-screens-2012.md` | `loading-screens.md` | ٩KB ← ٦KB |

**مش محتاج حذف — محتاج سطر واحد في كل ملف يقول «المواصفة التنفيذية في X».**

### 🔴 أهم مشكلة لقيتها في الـ٣١٨ ملف
**`ui/_index.md` = ٤٩٨ بايت · ٩ سطور** — ده أول ملف بيفتحه أي حد يدخل مجلد الواجهات.
**الفهرس الحقيقي `ui/_index-2026-12-16.md` = ١٨٬٨٥٩ بايت · ١٨٠ سطر.** **الملف الصغير بيخفي الملف الكبير.**
**التوصية: محتوى `_index-2026-12-16.md` يبقى هو `_index.md`.** **مش عملته — محتاج قرارك.**

---

## ٣) سجل عملية (قيمته تاريخية — ميتقراش للشغل)
- **`blocked-*` (٤ ملفات):** `blocked-screens` · `blocked-web-search` · `blocked20-web` · `blocked28` — محاضر بحث فشل.
- **`readiness-recount.md` + `readiness-recount2.md`:** عدّين متتاليين، التاني بيلغي الأول.
- **`ANALYSIS-BATCH-2026-12-16.md` · `ANALYSIS-BATCH-2026-12-17.md` · `ANALYSIS-TEMPLATE.md`:** قوالب ودفعات.
- **`dual-review-*` · `review-instinct-json` · `defenses-dual-review`:** مراجعات ثنائية.
- **`agents-batch2-2026-12-17/` (١١):** مخرجات دفعة وكلاء — **قيمتها إنها سجل «مين قال إيه»**، والخلاصة في `docs/analysis/`.

## ٤) اقرأ من هنا (١٢ ملف بس)
| الملف | ليه |
|---|---|
| `docs/DATA-INDEX.md` | **ابدأ من هنا** — فين أي رقم |
| `docs/analysis/numbers-ledger.md` | كل رقم وأمره |
| `docs/verification-log.md` | حالة كل حقيقة |
| `docs/analysis/DATA-MAP.md` | خريطة الداتا والحالة |
| `docs/analysis/tables-schema.md` | الـ٤٣ جدول وأعمدتها |
| `docs/analysis/combat-formula.md` | صيغة الضرر من الكود |
| `docs/analysis/building-footprint.md` | مقاسات الأرض |
| `docs/analysis/name-conflicts.md` | التعارضات وحكمها |
| `docs/file-index.csv` | فهرس كل ملف بحجمه |
| `data/data-index.csv` | الفهرس الآلي (٥١٥ مدخل) |
| `research/gameplay/units-star-curves.md` | كروت اللعبة من الشاشة — مفيش بديل |
| `docs/analysis/language-search.md` | البحث العربي اتقفل (١٬٧٦٣ مسار) |

**الباقي مش محتاج يتشال — محتاج يتقرأ لما تحتاجه بس، والفهرس بيوصلك له.**
