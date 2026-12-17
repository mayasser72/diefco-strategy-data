# ربط المعرّفات: `<id>` ↔ `type_id` (أصوات · صور · طلق)

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `source/client.swf` → ABC constant pool (75,765 نص) + `data/swf-tables/RedWar_armyData_zh_CN.tsv` |
| المخرج | `docs/analysis/id-links.md` + `data/unit-sounds.csv` + `data/unit-portraits.csv` + `data/projectile-art.csv` |
| الأمر/السكربت | `docs/analysis/scripts/README.md` §7 (استخراج نصوص الـABC + مطابقة `units_<id>_<n>.wav`) |
| ملفات اتولدت | `data/unit-sounds.csv` · `data/unit-portraits.csv` · `data/projectile-art.csv` |

## 1) قوالب التسمية الموجودة حرفيًا في الكود

الـABC فيه 4 قوالب بتتبني بالمعرّف والليفل — دي الجسر بين `<id>` و`type_id`:

| القالب | معناه |
|---|---|
| `unit-[id]-[level]` | مفتاح الوحدة = type_id + الليفل |
| `building-[id]-[level]` | مفتاح المبنى = id + الليفل |
| `mine-[id]` | مفتاح اللغم = id |
| `[id]` / `[level]` | أجزاء تُركّب جوه القوالب |

## 2) أصوات الوحدات: `units_<type_id>_<n>.wav`

**233 ملف صوت** بالقالب ده، بتغطي **26 type_id** من أصل 188 وحدة. (و8 ملفات صوت واجهة: `ui_voice_*.wav`)

| type_id | الوحدة | عدد الملفات | الملفات |
|---|---|---|---|
| 2 | Rifleman | 9 | `units_2_1.wav` · `units_2_2.wav` · `units_2_3.wav` · `units_2_4.wav` · `units_2_5.wav` · `units_2_6.wav` · `units_2_7.wav` · `units_2_8.wav` · `units_2_9.wav` |
| 3 | Heavy Gunner | 6 | `units_3_1.wav` · `units_3_2.wav` · `units_3_3.wav` · `units_3_4.wav` · `units_3_5.wav` · `units_3_6.wav` |
| 4 | Rocket Launcher | 11 | `units_4_1.wav` · `units_4_2.wav` · `units_4_3.wav` · `units_4_4.wav` · `units_4_5.wav` · `units_4_6.wav` · `units_4_7.wav` · `units_4_8.wav` · `units_4_9.wav` · `units_4_10.wav` · `units_4_11.wav` |
| 5 | Flamethrower | 7 | `units_5_1.wav` · `units_5_2.wav` · `units_5_3.wav` · `units_5_4.wav` · `units_5_5.wav` · `units_5_6.wav` · `units_5_7.wav` |
| 6 | Sniper | 12 | `units_6_1.wav` · `units_6_2.wav` · `units_6_3.wav` · `units_6_4.wav` · `units_6_5.wav` · `units_6_6.wav` · `units_6_7.wav` · `units_6_8.wav` · `units_6_9.wav` · `units_6_10.wav` · `units_6_11.wav` · `units_6_12.wav` |
| 7 | Suicide Bomber | 6 | `units_7_1.wav` · `units_7_2.wav` · `units_7_3.wav` · `units_7_4.wav` · `units_7_5.wav` · `units_7_6.wav` |
| 8 | Tech | 6 | `units_8_1.wav` · `units_8_2.wav` · `units_8_3.wav` · `units_8_4.wav` · `units_8_5.wav` · `units_8_6.wav` |
| 9 | Medic | 11 | `units_9_1.wav` · `units_9_2.wav` · `units_9_3.wav` · `units_9_4.wav` · `units_9_5.wav` · `units_9_6.wav` · `units_9_7.wav` · `units_9_8.wav` · `units_9_9.wav` · `units_9_10.wav` · `units_9_11.wav` |
| 11 | Rocket Buggy | 12 | `units_11_2.wav` · `units_11_3.wav` · `units_11_4.wav` · `units_11_5.wav` · `units_11_6.wav` · `units_11_7.wav` · `units_11_8.wav` · `units_11_9.wav` · `units_11_10.wav` · `units_11_11.wav` · `units_11_12.wav` · `units_11_13.wav` |
| 12 | Humvee | 9 | `units_12_2.wav` · `units_12_3.wav` · `units_12_4.wav` · `units_12_5.wav` · `units_12_6.wav` · `units_12_7.wav` · `units_12_8.wav` · `units_12_9.wav` · `units_12_10.wav` |
| 13 | Razorback | 11 | `units_13_1.wav` · `units_13_2.wav` · `units_13_3.wav` · `units_13_4.wav` · `units_13_5.wav` · `units_13_6.wav` · `units_13_7.wav` · `units_13_8.wav` · `units_13_9.wav` · `units_13_10.wav` · `units_13_11.wav` |
| 14 | Rhino | 8 | `units_14_1.wav` · `units_14_2.wav` · `units_14_3.wav` · `units_14_4.wav` · `units_14_5.wav` · `units_14_6.wav` · `units_14_7.wav` · `units_14_8.wav` |
| 15 | Paladin | 9 | `units_15_1.wav` · `units_15_2.wav` · `units_15_3.wav` · `units_15_4.wav` · `units_15_5.wav` · `units_15_6.wav` · `units_15_7.wav` · `units_15_8.wav` · `units_15_9.wav` |
| 16 | Challenger | 11 | `units_16_1.wav` · `units_16_2.wav` · `units_16_3.wav` · `units_16_4.wav` · `units_16_5.wav` · `units_16_6.wav` · `units_16_7.wav` · `units_16_8.wav` · `units_16_9.wav` · `units_16_10.wav` · `units_16_11.wav` |
| 17 | Laser Tank | 10 | `units_17_1.wav` · `units_17_2.wav` · `units_17_3.wav` · `units_17_4.wav` · `units_17_5.wav` · `units_17_6.wav` · `units_17_7.wav` · `units_17_9.wav` · `units_17_10.wav` · `units_17_11.wav` |
| 18 | AA Gun | 8 | `units_18_1.wav` · `units_18_2.wav` · `units_18_3.wav` · `units_18_4.wav` · `units_18_5.wav` · `units_18_6.wav` · `units_18_7.wav` · `units_18_8.wav` |
| 19 | Jammer | 9 | `units_19_1.wav` · `units_19_2.wav` · `units_19_3.wav` · `units_19_4.wav` · `units_19_5.wav` · `units_19_6.wav` · `units_19_7.wav` · `units_19_8.wav` · `units_19_9.wav` |
| 20 | Interceptor | 8 | `units_20_1.wav` · `units_20_2.wav` · `units_20_3.wav` · `units_20_4.wav` · `units_20_5.wav` · `units_20_6.wav` · `units_20_7.wav` · `units_20_8.wav` |
| 21 | Mega Tank | 10 | `units_21_1.wav` · `units_21_2.wav` · `units_21_3.wav` · `units_21_4.wav` · `units_21_5.wav` · `units_21_6.wav` · `units_21_7.wav` · `units_21_8.wav` · `units_21_9.wav` · `units_21_10.wav` |
| 24 | Cobra | 9 | `units_24_1.wav` · `units_24_2.wav` · `units_24_3.wav` · `units_24_4.wav` · `units_24_5.wav` · `units_24_6.wav` · `units_24_7.wav` · `units_24_8.wav` · `units_24_9.wav` |
| 25 | UH-60 Chopper | 9 | `units_25_1.wav` · `units_25_2.wav` · `units_25_3.wav` · `units_25_4.wav` · `units_25_5.wav` · `units_25_6.wav` · `units_25_7.wav` · `units_25_8.wav` · `units_25_9.wav` |
| 26 | Thunderbolt | 10 | `units_26_1.wav` · `units_26_3.wav` · `units_26_4.wav` · `units_26_5.wav` · `units_26_6.wav` · `units_26_7.wav` · `units_26_8.wav` · `units_26_9.wav` · `units_26_10.wav` · `units_26_11.wav` |
| 27 | Raptor | 10 | `units_27_2.wav` · `units_27_3.wav` · `units_27_4.wav` · `units_27_5.wav` · `units_27_6.wav` · `units_27_7.wav` · `units_27_8.wav` · `units_27_9.wav` · `units_27_10.wav` · `units_27_11.wav` |
| 28 | Hercules | 5 | `units_28_1.wav` · `units_28_2.wav` · `units_28_3.wav` · `units_28_4.wav` · `units_28_5.wav` |
| 33 | Tanya | 9 | `units_33_1.wav` · `units_33_2.wav` · `units_33_3.wav` · `units_33_4.wav` · `units_33_5.wav` · `units_33_6.wav` · `units_33_7.wav` · `units_33_8.wav` · `units_33_9.wav` |
| 34 | Magnet | 8 | `units_34_1.wav` · `units_34_2.wav` · `units_34_3.wav` · `units_34_4.wav` · `units_34_5.wav` · `units_34_6.wav` · `units_34_7.wav` · `units_34_8.wav` |

**بدون صوت (162 وحدة):** 0 Drone · 1 Worker · 10 Jackrabbit · 22 Wing Drones · 23 Copter Drones · 29 Comanche · 30 Kirov Airship · 31 MineKiller · 32 GoldMegaTank · 35 GoldMagnet · 36 RedXi · 37 PurpleXi · 38 Airdefence · 39 MagnetS · 40 GoldMegaTankS · 41 Laser TankS · 42 SuperEndMegaTank · 43 ThorMecha · 44 B25Fly · 45 Mammoth

## 3) صور الوحدات: `units/portrait/<type_id>_<n>.jpg`

**27 صورة** بنفس مفتاح `type_id`. أمثلة: `10` · `11` · `12` · `13` · `14` · `15`

**type_id اللي عندها صورة:** 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28

## 4) الطلق: `projectileid` → فن الطلق

**23 قيمة `projectileid` مختلفة** في `armyData` (185 وحدة عندها قيمة غير صفر). التوزيع:

| projectileid | عدد الوحدات |
|---|---|
| `0` | 26 |
| `1` | 5 |
| `2` | 5 |
| `3` | 7 |
| `4` | 1 |
| `5` | 72 |
| `6` | 3 |
| `7` | 1 |
| `21` | 1 |
| `22` | 4 |
| `23` | 20 |
| `24` | 3 |
| `25` | 4 |
| `26` | 3 |
| `27` | 3 |
| `28` | 3 |
| `29` | 3 |
| `30` | 3 |
| `31` | 3 |
| `32` | 24 |
| `33` | 9 |
| `34` | 1 |
| `37` | 3 |
| `(فاضي)` | 3 |

**34 ملف فن للطلق** في `units/projectiles/`، وأغلبها مسمّاة باسم الوحدة مش بالـid: `units/projectiles/DoctorDoom.shoot.png` · `units/projectiles/FranceCannon_toushiche.png` · `units/projectiles/Hulk.shoot.png` · `units/projectiles/OroroMunroe.shoot.png` · `units/projectiles/RedSkull.shoot.png` · `units/projectiles/fire.v1.png` · `units/projectiles/fire.v2.png` · `units/projectiles/huojianpao.png` · `units/projectiles/huojianpao_1.png` · `units/projectiles/huojianpao_2.png`

**12 كلاس `BULLET_*`** (رصاص الأبراج/المدفعية): BULLET_ARTI_1, BULLET_ARTI_2, BULLET_ARTI_3, BULLET_ARTI_4, BULLET_ARTI_4_1, BULLET_ARTI_4_2, BULLET_ARTI_4_3, BULLET_ARTI_4_4, BULLET_GT_N1, BULLET_GT_N13, BULLET_GT_N13S, BULLET_GT_N1S

**مهم:** `projectileid` **مش** بيتطابق مع `id` في `skillInfo` ولا `weaponComponentData` ولا `equipmentData` (صفر تقاطع) — يعني جدول الطلق الحقيقي (`Obj_projectileData`) مش في الـSWF كجدول بيانات، هو كلاس في الكود + فن في المسار فوق.

## 5) جدول `type_id` الرقمي لكل وحدة (الملف المطلوب للباني)

`data/unit-type-ids.csv` — **188 صف**، الأعمدة: `type_id` · `name` · `nickname` · `group` · `training_building` · `pop` · `cost_metal_L1` · `cost_oil_L1` · `production_time` · `requires_type` · `requires_name` · `levels` · `has_sounds` · `sound_files` · `sheet_png` · `portrait_jpg`.

**الأرقام:**
- **188** وحدة · **146** اسم فريد (يعني **42 اسم مكرر** بين وحدات مختلفة: `Paladin` · `Challenger` · `Laser Tank` · `Hercules` · `GoldMegaTank` · `PurpleXi` … ) → **الاسم لوحده مش مفتاح**، لازم `type_id`.
- **26** وحدة عندها ملفات صوت · **43** عندها `units/sheets/<Name>.png` · **30** عندها `units/portrait/...`.
- `group = -1` لـ Drone وWorker (مش وحدات قتال، ومفيش لهم صوت).

## 6) ⚠️ مفيش `type_id` نصي في اللعبة

`armyData` مفيهاش أي عمود مفتاح نصي: الهوية = **`type` رقمي** + **`name`** إنجليزي (`Rifleman`) + **`nickname`** (`Grunt`).
والـABC (75,765 نص) **مفيهوش** أي من الأسماء النصية اللي في `units.json` بتاعنا — بحثت عن `intruder_fighter` وأمثاله: **صفر نتيجة**. الـ3,676 نص snake_case اللي في الـABC كلهم عناصر واجهة (`btn_ok`, `mc_barracks`, `tf_lv`, `stream_title`…).

**الخلاصة للباني:** مفتاح الصوت = `type_id` الرقمي، ومفتاح الصورة/الشيت = **الاسم** (`units/sheets/Rifleman.png` · `units/portrait/Rifleman_90.jpg`) وفي حالات بصيغة `<type_id>_90.jpg`. أي مفتاح نصي في `units.json` هو **مصطلح من عندنا** ومحتاج جدول ترجمة عندنا: `name` (أو `nickname`) ← `type_id`.
