# مقاس الأرض (footprint) لكل مبنى — من الكود، مش من الداتا

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| دالة اختيار البصمة | `?_-6fk?/?_-3qS?.pcode` — `_-6Bp()` سطر **25665** |
| سلسلة الشروط | نفس الملف، سطور **25710 → 25938** (12 فرع) |
| رموز البصمات في الـSWF | `data/asset-symbols.csv` (12 صف، character id 1146–1457) |
| عمود المقاس | `data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv` عمود `size` |
| المخرج | `docs/analysis/building-footprint.md` |

## 1) إزاي الربط بيتحدد (من الكود)

`_-6Bp()` بتقرا `this._footprint` (كليب) وتاخد **`.width` بالبكسل**، وتقارنها بسلسلة `if`:

| عرض الكليب (px) | البصمة المختارة |
|---|---|
| 20 | `buildingFootprint20x20` |
| 30 | `buildingFootprint30x30` |
| 40 | `buildingFootprint40x40` |
| 70 | `buildingFootprint70x70` |
| 80 | `buildingFootprint80x80` |
| 90 | `buildingFootprint90x90` |
| 100 | `buildingFootprint100x100` |
| 130 | `buildingFootprint130x130` |
| 140 | `buildingFootprint140x140` |
| 160 | `buildingFootprint160x160` |
| 190 | `buildingFootprint190x160` |
| 280 | `buildingFootprint220x220` |
| أي عرض تاني | **`new MovieClip()` فاضي** (سطر 25945–25947) — يعني **مفيش بصمة** |

**مهم:** الربط **مش** بعمود `size` — الربط بعرض كليب `_footprint` بتاع المبنى. عمود `size` بيتطابق مع 3 قيم بس (100 · 190 · 80).


## 2) جدول كل مبانى `buildingData` (60 صف)

| id | name | size | البصمة |
|---|---|---|---|
| 1 | Metal Factory | 100 | `buildingFootprint100x100` |
| 2 | Oil Pump | 100 | `buildingFootprint100x100` |
| 3 | Metal Storage | 100 | `buildingFootprint100x100` |
| 4 | Oil Storage | 100 | `buildingFootprint100x100` |
| 5 | Mine Factory | 190 | `buildingFootprint190x160` |
| 6 | Power Plant | 120 | **مفيش** (كليب فاضي) |
| 7 | MINE | 10 | **مفيش** (كليب فاضي) |
| 8 | SPARE | 120 | **مفيش** (كليب فاضي) |
| 9 | Junkyard | 120 | **مفيش** (كليب فاضي) |
| 10 | Blueprints | 120 | **مفيش** (كليب فاضي) |
| 11 | War Room | 120 | **مفيش** (كليب فاضي) |
| 12 | SPARE | 80 | `buildingFootprint80x80` |
| 13 | Airfield | 120 | **مفيش** (كليب فاضي) |
| 14 | Command Center | 190 | `buildingFootprint190x160` |
| 15 | SPARE | 200 | **مفيش** (كليب فاضي) |
| 16 | SPARE | 80 | `buildingFootprint80x80` |
| 17 | Wall | 50 | **مفيش** (كليب فاضي) |
| 18 | SPARE | 50 | **مفيش** (كليب فاضي) |
| 19 | Go-Go Bar | 120 | **مفيش** (كليب فاضي) |
| 20 | Mortar Tower | 64 | **مفيش** (كليب فاضي) |
| 21 | Gun Turret | 64 | **مفيش** (كليب فاضي) |
| 22 | Bunker | 120 | **مفيش** (كليب فاضي) |
| 23 | Laser Cannon |  | **مفيش** (كليب فاضي) |
| 24 | Light Mine | 50 | **مفيش** (كليب فاضي) |
| 25 | Tesla Coil |  | **مفيش** (كليب فاضي) |
| 26 | Academy |  | **مفيش** (كليب فاضي) |
| 27 | Outpost Command Center | 190 | `buildingFootprint190x160` |
| 28 | Radio Tower | 80 | `buildingFootprint80x80` |
| 29 | Barracks | 120 | **مفيش** (كليب فاضي) |
| 30 | War Factory | 120 | **مفيش** (كليب فاضي) |
| 31 | Tech Center |  | **مفيش** (كليب فاضي) |
| 40 | Scrap Metal | 190 | `buildingFootprint190x160` |
| 41 | Yellow_Gnu | 64 | **مفيش** (كليب فاضي) |
| 42 | War Room | 120 | **مفيش** (كليب فاضي) |
| 43 | Mortar Tower | 64 | **مفيش** (كليب فاضي) |
| 44 | Gun Turret | 64 | **مفيش** (كليب فاضي) |
| 45 | SlaveRoom | 120 | **مفيش** (كليب فاضي) |
| 46 | Group camp | 120 | **مفيش** (كليب فاضي) |
| 47 | Tower of Pisa |  | **مفيش** (كليب فاضي) |
| 48 | Eiffel |  | **مفيش** (كليب فاضي) |
| 49 | BigBen |  | **مفيش** (كليب فاضي) |
| 50 | Liberty |  | **مفيش** (كليب فاضي) |
| 51 | RedSquare |  | **مفيش** (كليب فاضي) |
| 52 | StateBuilding |  | **مفيش** (كليب فاضي) |
| 53 | LaserTower | 64 | **مفيش** (كليب فاضي) |
| 54 | Mortar Tower | 64 | **مفيش** (كليب فاضي) |
| 55 | Trap | 50 | **مفيش** (كليب فاضي) |
| 56 | Heroes Center | 120 | **مفيش** (كليب فاضي) |
| 57 | RedSquare |  | **مفيش** (كليب فاضي) |
| 58 | StateBuilding |  | **مفيش** (كليب فاضي) |
| 59 | War College | 120 | **مفيش** (كليب فاضي) |
| 60 | French Cannon | 120 | **مفيش** (كليب فاضي) |
| 61 | Trap Factory | 190 | `buildingFootprint190x160` |
| 62 | Standstill Trap | 50 | **مفيش** (كليب فاضي) |
| 63 | Blast Trap | 50 | **مفيش** (كليب فاضي) |
| 64 | Arms Center |  | **مفيش** (كليب فاضي) |
| 65 | Guild | 120 | **مفيش** (كليب فاضي) |
| 66 | The tree | 100 | `buildingFootprint100x100` |

**الحصيلة: 13 مبنى ليه بصمة مطابقة لـ`size` · 45 مبنى `size` بتاعه مش في سلسلة الشروط.**


## 3) الأربعة المطلوبين

| id | name | size | البصمة من سلسلة الشروط |
|---|---|---|---|
| 45 | SlaveRoom | 120 | **مفيش** |
| 55 | Trap | 50 | **مفيش** |
| 56 | Heroes Center | 120 | **مفيش** |
| 59 | War College | 120 | **مفيش** |

**الخلاصة:** الأربعة (`size` = 120 · 120 · 120 · 50) **مالهمش بصمة** في سلسلة الشروط → الكود بيديهم كليب فاضي. مقاس أرضهم **مش موجود في الداتا**، ولازم يتسجّل كقرار موسوم.

---

## 4) ✅ الحقيقة: `_footprint` = `flash.geom.Rectangle` مُعرَّف في كل كلاس مبنى

**مين بيعيّنها؟** كل كلاس `Building<N>` في الباكدج `?_-6fk?` بيعمل `initproperty _footprint` بقيمة
`new Rectangle(0, 0, W, H)` **ثابتة في الكود** (مثال `Building4.pcode:96`). مش من الداتا، ومش من `getBounds()`.

| id | name | size (الداتا) | Rectangle من الكود (W×H) | المصدر |
|---|---|---|---|---|
| 1 | Metal Factory | 100 | 0x0x100x100 | own |
| 2 | Oil Pump | 100 | 0x0x100x100 | own |
| 3 | Metal Storage | 100 | 0x0x90x90 | own |
| 4 | Oil Storage | 100 | 0x0x100x100 | own |
| 5 | Mine Factory | 190 | 0x0x130x130 | own |
| 6 | Power Plant | 120 | 0x0x130x130 | own |
| 7 | MINE | 10 | **مفيش** | - |
| 8 | SPARE | 120 | **مفيش** | - |
| 9 | Junkyard | 120 | 0x0x160x160 | own |
| 10 | Blueprints | 120 | 0x0x100x100 | own |
| 11 | War Room | 120 | 0x0x130x130 | own |
| 12 | SPARE | 80 | **مفيش** | - |
| 13 | Airfield | 120 | 280×160 أو 160×160 (شرطي) | موروث §_-1IR§ |
| 14 | Command Center | 190 | 0x0x160x160 | own |
| 15 | SPARE | 200 | **مفيش** | - |
| 16 | SPARE | 80 | **مفيش** | - |
| 17 | Wall | 50 | 0x0x20x20 | own |
| 18 | SPARE | 50 | 0x0x20x20 | own |
| 19 | Go-Go Bar | 120 | 0x0x100x100 | own |
| 20 | Mortar Tower | 64 | 0x0x70x70 | own |
| 21 | Gun Turret | 64 | 0x0x70x70 | own |
| 22 | Bunker | 120 | 0x0x100x100 | own |
| 23 | Laser Cannon |  | 0x0x70x70 | own |
| 24 | Light Mine | 50 | 0x0x20x20 | own |
| 25 | Tesla Coil |  | 0x0x70x70 | own |
| 26 | Academy |  | **مفيش** | none |
| 27 | Outpost Command Center | 190 | 0x0x130x130 | own |
| 28 | Radio Tower | 80 | 0x0x30x30 | own |
| 29 | Barracks | 120 | 280×160 أو 160×160 (شرطي) | موروث §_-1IR§ |
| 30 | War Factory | 120 | 280×160 أو 160×160 (شرطي) | موروث §_-1IR§ |
| 31 | Tech Center |  | **مفيش** | none |
| 32 |  |  | **مفيش** | - |
| 33 |  |  | 0x0x90x90 | own |
| 34 |  |  | **مفيش** | - |
| 35 |  |  | **مفيش** | - |
| 36 |  |  | **مفيش** | - |
| 37 |  |  | **مفيش** | - |
| 38 |  |  | **مفيش** | - |
| 39 |  |  | **مفيش** | - |
| 40 | Scrap Metal | 190 | 0x0x40x40 | own |
| 41 | Yellow_Gnu | 64 | 0x0x70x70 | own |
| 42 | War Room | 120 | **مفيش** | none |
| 43 | Mortar Tower | 64 | 0x0x70x70 | own |
| 44 | Gun Turret | 64 | 0x0x70x70 | own |
| 45 | SlaveRoom | 120 | **مفيش** | none |
| 46 | Group camp | 120 | 0x0x160x160 | own |
| 47 | Tower of Pisa |  | 0x0x130x130 | own |
| 48 | Eiffel |  | 0x0x130x130 | own |
| 49 | BigBen |  | 0x0x130x130 | own |
| 50 | Liberty |  | 0x0x130x130 | own |
| 51 | RedSquare |  | 0x0x130x130 | own |
| 52 | StateBuilding |  | 0x0x130x130 | own |
| 53 | LaserTower | 64 | 0x0x70x70 | own |
| 54 | Mortar Tower | 64 | 0x0x70x70 | own |
| 55 | Trap | 50 | 0x0x70x70 | own |
| 56 | Heroes Center | 120 | 0x0x130x130 | own |
| 57 | RedSquare |  | 0x0x130x130 | own |
| 58 | StateBuilding |  | 0x0x130x130 | own |
| 59 | War College | 120 | 0x0x130x130 | own |
| 60 | French Cannon | 120 | 0x0x140x140 | own |
| 61 | Trap Factory | 190 | 0x0x130x130 | own |
| 62 | Standstill Trap | 50 | **مفيش** | - |
| 63 | Blast Trap | 50 | **مفيش** | - |
| 64 | Arms Center |  | **مفيش** | none |
| 65 | Guild | 120 | **مفيش** | none |
| 66 | The tree | 100 | 0x0x130x130 | own |

**46 مبنى ليه Rectangle في الكود.** اللي مكتوب «مفيش» = الكلاس مش بيعيّن `_footprint` ولا بيورثها.


### الأربعة المطلوبين

| id | name | Rectangle من الكود |
|---|---|---|
| 45 | SlaveRoom | **مفيش** (الكلاس مش بيعيّنها) |
| 56 | Heroes Center | 0x0x130x130 |
| 59 | War College | 0x0x130x130 |
| 55 | Trap | 0x0x70x70 |

### ليه الـ45 اللي «مش في السلسلة» مش معطّلين

سلسلة الـ12 بصمة في `_-6Bp()` بتختار **الشكل المرئي** (الماركر) من عرض الـRectangle — مش المقاس المنطقي.
المقاس المنطقي هو الـ`Rectangle` نفسه، وهو موجود لكل مبنى تقريبًا. اللي مش داخل السلسلة بياخد ماركر فاضي، **بس أرضه على الخريطة بتفضل مقاس الـRectangle**.

---

## 5) تصحيح ثاني (2026-12-17): `_footprint` **مصفوفة** مش Rectangle واحدة

**الإعلان** في الكلاس الأساسي `?_-6fk?/?_-3qS?.pcode` سطر **648**:
```
public var _footprint:Array;
```

يعني `_footprint` = **مصفوفة من `Rectangle`** (خانة لكل مستوى/طور للمبنى)، والكود بيقراها بفهرس ديناميكي:
`_-6Bp()` سطر 25708: `this._footprint[<index>].width`.

### SlaveRoom (45) — **بيورث، ومش ناقص**

سلسلة الوراثة: `Building45` → `§_-7-9§` → `§_-3qS§`.
`?_-6fk?/?_-7-9?.pcode` سطور **82–98**:
```
_footprint = [ new flash.geom.Rectangle(0, 0, 140, 140) ]
```
**يعني SlaveRoom = 140 × 140** — مش «مفيش». (التصحيح على جدول §4.)

### Airfield (13) و Barracks (29) — وراثة شرطية

`Building13` و`Building29` بيمتدوا `§_-1IR§`، والكلاس ده بيعمل `initproperty _footprint` **مرتين**:

| السطر | القيمة |
|---|---|
| `?_-1IR?.pcode:191` | `[ Rectangle(0, 0, 280, 160) ]` |
| `?_-1IR?.pcode:238` | `[ Rectangle(0, 0, 160, 160) ]` |

**الشرط اللي بيحدد أنهي واحدة — لسه مش مقروء.** مفيش `tileWidth` ولا `gridSize` في الكلاسات المتاحة.
الثابت الوحيد شبه-شبكي: `MAP._-3nT = 200` (سطر 63) وبيستخدم كإزاحة تمركز `x − 200/2` (سطور 12173–12211) — **مش مقاس بلاطة**.

**بالبكسل ولا بلاطات؟ مش مؤكد من الكود.** أقرب مؤشر (مش دليل): أصغر قيمة بصمة = **20×20** لـ`Wall`، فلو البلاطة 20px يبقى `Wall` = 1×1 و280 = 14×14.
