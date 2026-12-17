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
