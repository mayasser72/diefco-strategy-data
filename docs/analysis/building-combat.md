# قتال المبانى — مين بيضرب وإزاي

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| المصدر | `/downloads/client-42f5b7f9.swf` → pcode في `/tmp/pcode/scripts/` |
| كلاس قاعدة المبنى | `?_-6fk?/?_-1il?.pcode` (**8,996** سطر) — `Building23 extends _-1il` (`Building23.pcode:14`) |
| جدول الـ11 | `data/building-fire-buildings.csv` |
| الإحصائيات الكاملة | `data/building-stats.csv` (**181** صف) |
| مخرَج هذا الملف | `docs/analysis/building-combat.md` |

---

## ١) `Fire` الأساسية **فاضية**

`?_-6fk?/?_-1il?.pcode:5071`:
```
public function Fire(param1:§_-6XM§) : *
{
   ... returnvoid          ← سطور 5087–5089، مفيش أي منطق
}
```

**مفيش هجوم مبنى عام.** كل مبنى بيعمل `override Fire` ويكتب هجومه بنفسه.

## ٢) الـ11 مبنى اللي بتضرب

| id | الاسم | damage L1 | rate | range | splash | speed | مستويات | سطر `Fire` |
|---|---|---|---|---|---|---|---|---|
| 20 | Mortar Tower | 350 | 80 | 350 | 100 | 5 | 45 | `Building20:942` |
| 21 | Gun Turret | 40 | 2 | 300 | 0 | 10 | 45 | `Building21:337` |
| 22 | Bunker | — | — | 300 | — | — | 5 | `Building22:3833` |
| 23 | Laser Cannon | 120 | 80 | 160 | 50 | 0 | 10 | `Building23:180` |
| 25 | Tesla Coil | 10 | 40 | 250 | 0 | 10 | 10 | `Building25:602` |
| 41 | Yellow_Gnu | 40 | 2 | 300 | 0 | 10 | 20 | `Building41:709` |
| 43 | Mortar Tower | 0 | 80 | 410 | 120 | 5 | 1 | `Building43:663` |
| 44 | Gun Turret | 0 | 2 | 320 | 0 | 10 | 1 | `Building44:342` |
| 53 | LaserTower | 569 | 30 | 320 | 0 | 5 | 12 | `Building53:801` |
| 54 | Mortar Tower | 350 | 80 | 350 | 100 | 5 | 20 | `Building54:674` |
| 60 | French Cannon | 1750 | 40 | 351 | 200 | 10 | 12 | `Building60:1178` |

**Bunker (22) هو الوحيد بلا `damage`** — مبنى مدى بس، مش بيضرب.
**Mortar Tower متكرر ٣ مرات** (20 · 43 · 54) و**Gun Turret مرتين** (21 · 44) — نفس المبنى بسلاسل تطوير مختلفة.

## ٣) تسلسل الطلق — `Building21` (Gun Turret) كمثال كامل

`Building21.pcode:337`:
```
Fire(unit):
   if (_-2w8) return;        ← حارس
   if (!unit) return;
   fire2(unit);              ← سطر 387
```

`Building21.pcode:394` — `fire2(unit)`:
1. `callsupervoid Fire` (سطر 437) → الأب الفاضي.
2. `BASE.sceneInfo` (439–442).
3. `_-73m._-3i7(Point(unit._x, unit._y − unit._height))` (443–455) → **موضع الهدف محوَّل**.
4. `_-73m._-3i7(Point(_mc.x, _mc.y))` ثم `.add(Point(35,35))` (456–473) → **موضع الفوهة** (+35,+35).
5. `Math.atan2( هدف.y − فوهة.y , هدف.x − فوهة.x )` (474–487) → **زاوية الطلق**.
6. `setlocal 6 = 32` (488–489) → إزاحة/طول.

**الخلاصة:** المبنى بيحسب **زاوية** من فوهته (متحركة +35,+35) لموضع الوحدة، ويطلق مقذوف. الضرر نفسه بيتطبق في نظام المقذوفات (`?_-7Hg?/?_-1ui?` — `damage = max(1, ceil(damage × armorTypeN))`).

## ٤) تحويل الإحداثيات

`?_-3pZ?/?_-5fI?.pcode:1859`:
```
public static function _-3i7(param1:Number, param2:Number) : Point
   → return _-73m._-00r(param1, param2)
```
`?_-51Z?/?_-73m?.pcode:3293` — `_-00r` بيبدأ بـ **`× 0.5`** (سطر داخل الدالة) — متسق مع إسقاط أيزومتريك.

**مش واضح:** مصفوفة التحويل الكاملة. الـpcode متشابك في الدالة دي ومقدرتش أطلع المعاملين بشكل مؤكد. مسجّل كمفتوح.

## ٥) مؤشر المدى — بيضاوي مش دايرة

`?_-1il?.pcode:5154–5200` (`onMCFollowMouseEnterFrame`):
```
width  = _range × 2
height = _range ÷ 0.707
```
**0.707 = cos 45°** → المؤشر **بيضاوي أيزومتريك**. ده اللي بيدّي شكل «الدايرة» على الأرض المائلة.

## ٦) Tesla Coil — تأكيد بالصوت

`Building25.pcode:602`:
```
callsupervoid Fire, 1                 (652)
setproperty _target = param1          (665)
if (_-7J2 == 0) { _-7J2 = 1; SOUNDS.Play("lightningstart") }   (675–689)
```
الصوت `"lightningstart"` بيأكد إن 25 = برج صاعقة، مش مدفع.
