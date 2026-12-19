# شيتات موت الوحدات — الحالة الكاملة

**آخر تحديث:** 2026-12-19 · **المصدر الوحيد:** `source/cdn/config/ArmyRes_2026101501.dat`
(العمود ٥ `死亡资源路径` · العمود ٦ `死亡资源` — JSON فيه `frames · loopLength · frameWidth · frameHeight · cols · rows`)

## القاعدة
`ArmyRes` فيه **١٨٨ وحدة**. عمود «شيت الموت» فيه إحدى ثلاث حالات، وكلها مسجّلة في
`data/units-death-sheets.csv` تحت العمود **`dead_status`**:

| `dead_status` | العدد | المعنى |
|---|---|---|
| **`has_sheet`** | **١٣٧** | `ArmyRes` معرّف شيت موت، والملف موجود في `art/units/death/` |
| **`has_sheet_server_only`** | **٢** | **`ArmyRes` بيقول `null`، بس الملف موجود على السيرفر** — اتأكد بـ200 ونُزّل |
| **`null_in_source`** | **٤٨** | لا الجدول ولا السيرفر فيهم شيت — **مش ناقص عندنا** |
| **`missing_404`** | **١** | معرّف في الداتا بس الملف **٤٠٤** على الـCDN |

## ⚠️ قرار مسجّل: `null_in_source` = «الأصل مفيهوش» مش «ناقص عندنا»
**السيرفر هو الحكم مش عمود `dead`.** عمود `dead` في `ArmyRes` ناقص: فحصت **كل الـ٥٠ `null`** على السيرفر بـ**٣ صيغ (`.dead` · `.dead1` · `.dead_b`) = ١٥٠ فحص**، وطلع **ملفين بس زيادة**.
**ممنوع لفّقة شيت أو إعادة استخدام شيت وحدة تانية.**
الوحدات اللي الباني سأل عليها وطلعت في الحالة دي:
`medic` (id 9) · `thunder` (id 26) · `blackhawk` (id 27) · `wzhi` (id 23) · `cobra` (id 24) ·
`suicidebomber` (id 7) · `tiger` (id 29) · `wingdrones` (id 22).

**٤ من ١٠ لهم شيت:**
- `lasertank` (id 17) → **`LaserTank1.dead.png`** (معرّف في `ArmyRes`)
- `engineer` (id 50) → **`Tech.v2.dead1.png`** (معرّف في `ArmyRes`)
- **`medic` (id 9) → `Medic.v2.dead.png`** (`null` في الجدول، موجود على السيرفر · ٦٬٣٤٧ بايت)
- **`suicidebomber` (id 7) → `SuicideBomber.dead.png`** (`null` في الجدول، موجود على السيرفر · ١٠٬٥٦٤ بايت)

**📌 `SuicideBomber` عنده ملفين مختلفين: `.dead.png` (`69918a58c000`) و`.dead1.png` (`77009fe89df8` · ٣٣٬٥٢٣ بايت). الاتنين في `art/units/death/`، والأساسي `.dead.png`.**

## الملف الوحيد الناقص (٤٠٤)
**`units/sheets/PurpleXi.dead.png`** — الوحدة `PurpleXi` id 37 (年兽)، وهي نفس الوحدة اللي
**شيت حياتها كمان ٤٠٤**. يعني الوحدة كلها مش موجودة على الـCDN، مش شيت الموت بس.

## الأرقام
- **١٣٨ صف** في الداتا ليهم شيت موت، **٩٧ اسم ملف فريد** (وحدات كتير بتشترك في نفس الشيت:
  `Mammoth.dead.png` ×٣ · `SuperEndMegaTank.dead.png` ×٣ · `Tech.v2.dead1.png` ×٢ …)
- **٩٩ ملف** منزّل في `art/units/death/` · **٢٤ ميجا** · كلهم PNG صحيح (تحقق بايتات سحرية)
- **الفريمات:** ٨١ وحدة `frames=16` · ٥٧ وحدة `frames=32`
- **`loopLength`:** ٨٦ بـ١٦ · ٥٢ بـ٣٢

## المصدر على الـCDN
```
https://redwar-cdn.sincetimes.com/100616028/res/20120522/units/sheets/<Name>.dead1.png
https://redwar-cdn.sincetimes.com/100616028/res/20120522/units/sheets/<Name>.dead.png
```
نفس المسار اللي جيت منه شيتات الحياة (`.png` بدون `.dead`).

## اللي **مش** موجود ومش هيتخترع
**مدة بقاء الجثة بعد ما أنيميشن الموت يخلص** — مفيش عمود ليها في أي جدول من الـ٤٣،
ولا في `ArmyRes`. تتنقاس من فيديو جيم بلاي، مش من الداتا.
