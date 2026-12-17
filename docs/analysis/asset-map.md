# خريطة الأصول: كل مفتاح مرئي/مسموع في العميل

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام | `source/client.swf` (tag 76 `SymbolClass` = 700 رمز · ABC strings = 75,765) |
| المخرج | `docs/analysis/asset-map.md` + `data/asset-symbols.csv` + `data/building-hit-clips.csv` |
| الأمر | `docs/analysis/scripts/README.md` §8 |
| ملفات اتولدت | `data/asset-symbols.csv` · `data/building-hit-clips.csv` · `data/unit-sounds.csv` · `data/unit-portraits.csv` · `data/projectile-art.csv` |

## 1) رموز `SymbolClass` (700)

| الفئة | العدد |
|---|---|
| أسماء مباشرة | 501 |
| assets_fla.* | 65 |
| building<N>… | 49 |
| com.sincetimes.* | 44 |
| all_fla.* | 21 |
| frame_* | 17 |
| com.cc.ui.* | 3 |

**`com.sincetimes.*` = 44**: الـ43 جدول بيانات + `com.sincetimes.redwar.game.RedWar` (الكلاس الرئيسي).

## 2) مباني: `building<N>hit` (كلاش الضربة)

**48 كلاش** بأسماء `building<id>hit` — وكلهم **موجودين في `buildingData`** (صفر يتيم). ده مفتاح مباشر `building_id` → asset.

**المباني اللي مالهاش كلاش (18):** 7 MINE · 8 SPARE · 15 SPARE · 16 SPARE · 27 Outpost Command Center · 32  · 33  · 34  · 35  · 36  · 37  · 38  · 39  · 41 Yellow_Gnu · 43 Mortar Tower · 44 Gun Turret · 54 Mortar Tower · 63 Blast Trap

## 3) بصمة المساحة: `buildingFootprint<S>x<S>` (12)

`buildingFootprint100x100` · `buildingFootprint130x130` · `buildingFootprint140x140` · `buildingFootprint160x160` · `buildingFootprint190x160` · `buildingFootprint20x20` · `buildingFootprint220x220` · `buildingFootprint30x30` · `buildingFootprint40x40` · `buildingFootprint70x70` · `buildingFootprint80x80` · `buildingFootprint90x90`

**قيم `size` في `buildingData`:** `10` · `100` · `120` · `190` · `200` · `50` · `64` · `80` → **مفيش تطابق مباشر** بينها وبين مقاسات الـfootprint، فاختيار الـfootprint بيحصل في الكود (**مش واضح من البيانات**).

## 4) الأصوات (241 ملف `.wav`)

- **233** صوت وحدة بالقالب `units_<type_id>_<n>.wav` (26 type_id).
- **8** صوت واجهة: `.wav` · `ui_voice_notenoughmetal.wav` · `ui_voice_notenoughroom.wav` · `ui_voice_notenoughoil.wav` · `ui_voice_constructioncomplete.wav` · `ui_voice_overdrivedisabled.wav` · `ui_voice_overdriveenabled.wav` · `ui_voice_upgradecomplete.wav`

## 5) صور الوحدات

- **90** شيت: `units/sheets/<Name>.png` (+`<Name>.dead.png`).
- **56** بورتريه: `units/portrait/…` (بصيغة `<Name>_90.jpg` و`<type_id>_90.jpg`).

## 6) الطلق

- **34** ملف فن في `units/projectiles/` (أغلبه باسم الوحدة: `Hulk.shoot.png` · `FranceCannon_toushiche.png` · `projectile_tanya.v1.png`).
- **12** كلاس `BULLET_*`.
- **24** قيمة `projectileid` في `armyData` (185 وحدة).

## 7) اللي لسه ناقص في الأصول

| الناقص | العدد | ملاحظة |
|---|---|---|
| وحدات بدون صوت | 162 من 188 | مفيش ملف صوت في العميل — الصوت بيجي من `sounds/` على السيرفر لو موجود |
| وحدات بدون شيت | 145 من 188 | الشيتات 43 بس |
| مباني بدون كلاش | 18 من 66 | 7 · 8 · 15 · 16 · 27 · 32 · 33 · 34 · 35 · 36 · 37 · 38 · 39 · 41 · 43 · 44 · 54 · 63 |
| جدول الطلق | — | `Obj_projectileData` كلاس في الكود مش جدول بيانات |

## 8) تنزيل الأصول من السيرفر — القاعدة والقيود

`config.xml` بيحدد المسارات:
- الأصوات: `soundPathURL` = `${storageURL}sounds/`
- الأصول الحيّة: `swfURL` = `${storageURL}ActiveResource/`
- الكتيّب: `handbookPathURL` = `${storageURL}handbook/`
- القاعدة: `storageURL` = `http://100616028cdn-1251006671.file.myqcloud.com/100616028/res/20120522/`

**⚠️ السيرفر بيرفض الوصول المباشر:** جرّبت **26 طلب** على `sounds/units_<type_id>_1.wav` → **كلهم `HTTP 403`**. يعني الـCDN بيعمل **hotlink protection** ومحتاج `Referer` بتاع اللعبة (أو كوكي). أي حد هيحاول ينزّل الأصوات/الأصول من غير الـ`Referer` الصح هيصطدم بنفس الـ403.
