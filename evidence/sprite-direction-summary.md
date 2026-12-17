# الاتجاه والفريمات — الخلاصة بالأرقام والسطور

المصدر: `/downloads/client-42f5b7f9.swf` → pcode عبر FFDec (`-format script:pcode`).

## ١) معادلة الاتجاه

`?_-2ID?/?_-7WD?.pcode:2404–2447`
```
2414  pushbyte 45              ← إزاحة 45°
2417  callproperty _-05h       ← تحويل الزاوية
2427  getproperty _-550        ← loopLength
2440  pushshort 360
2442  divide
2445  convert_i
2447  setlocal 9               ← direction
```
**`direction = int( _-05h(angle − 45) × loopLength ÷ 360 )`**

## ٢) `loopLength` ← `cols`

- `?_-7WD?:322–325` → `_-550 = manifest.loopLength`
- `?_-4cq?/?_-00C?.pcode:636–646` → لو `_-550 == 0` فإن `_-550 = _-1EN`
- `?_-7WD?:384–385` → `_-1EN = cols`

**النتيجة: `cols` = عدد الاتجاهات.**

## ٣) البحث عن الإطار

`?_-7WD?:2488–2496` → `_-4tM[ 0 ][ animation − 1 ][ direction − 1 ]`

## ٤) مفيش قلب أفقي

- بحث `setproperty/initproperty scaleX` في **3,122** ملف pcode → **110** موضع كتابة · **صفر بقيمة سالبة**.
- `?_-6XM?.pcode` فيه **3** بس:
  - **2296** = `0.92` (و`scaleY = 0.92` في 2290–2293)
  - **2315** = `0.75` (و`scaleY = 0.75` في 2309–2312)
  - **36453** = `0.8`
- كلها **تكبير متساوي**، مش قلب. `scaleX = -1` مش موجود.
- `gotoAndStop` في `?_-2ID?` → **صفر** (الشيت BitmapData بمستطيلات، مش تايم‑لاين).

## ٥) Hercules

`art/units/sheets/sheet_Hercules.png` · **2624×910** · `cols=32` · `rows=14` · `frame=82×65` · `frames=448`.

**32 اتجاه × 14 فريم = 448.** يعني **14 صف = 14 فريم لكل اتجاه، مش 14 حالة**.

## ٦) جدول الوحدات (من المانيفست)

| الوحدة | cols = اتجاهات | rows = فريمات | frames |
|---|---|---|---|
| AAGun | 14 | 4 | 56 |
| Challenger | 16 | 4 | 64 |
| Cobra | 32 | 3 | 96 |
| Flamethrower | 32 | 5 | 160 |
| HeavyGunner | 32 | 5 | 160 |
| Hercules | 32 | 14 | 448 |
| Interceptor | 14 | 2 | 28 |
| Jammer | 8 | 1 | 8 |
| Magnet | 1 | 1 | 1 |
| Razorback | 24 | 3 | 72 |
| Rhino | 64 | 1 | 64 |
| Rifleman | 32 | 6 | 192 |
| RocketLauncher | 32 | 6 | 192 |
| Sniper | 36 | 7 | 252 |
| SuicideBomber | 33 | 5 | 165 |
| Tanya | 52 | 5 | 260 |
| Tech.v2 | 32 | 5 | 160 |
| Thunderbolt | 16 | 2 | 32 |
| UH60Chopper | 32 | 1 | 32 |

## ٧) المانيفست ناقص 7 مفاتيح

الكود بيقرأ 10: `cols · rows · sets · firerows · centerX · centerY · trans · trans1 · fireAnimSkip`.
المانيفست فيه 6: `file · sheet · cols · rows · frame · frames`.
الناقص: **`sets` · `firerows` · `centerX` · `centerY` · `trans` · `trans1` · `fireAnimSkip`** (`?_-7WD?:365–461`).
