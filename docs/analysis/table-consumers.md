# مستهلك كل جدول: 43/43 جدول ليه كلاس في الـABC

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام | `source/client.swf` → `DoABC` (4,436 class) + الـ43 `DefineBinaryData` |
| المخرج | `docs/analysis/table-consumers.md` + `data/table-classes.csv` |
| الأمر | `docs/analysis/scripts/README.md` §2 (`ffdec -dumpAS3` ثم مطابقة الاسم) |
| ملفات اتولدت | `data/table-classes.csv` (43 صف: id · اسم الأصل · كلاس AS3 · فهرس ABC) |

## النتيجة

**كل الـ43 جدول ليهم كلاس AS3 بنفس الاسم** في حزمة `com.sincetimes.redwar.game`، وده **مستهلك الجدول** (الكلاس اللي بيحمّل الـ`DefineBinaryData` عن طريق `getDefinitionByName`).

| القياس | القيمة |
|---|---|
| جداول ليها كلاس | **43 / 43** |
| كلاسات بيانات في الحزمة | **43** |
| كلاسات تانية في نفس الحزمة | **5**: `RedWar` (0) · `?_-20r?` (209) · `GLOBAL` (291) · `BASE` (345) · `?_-01?` (391) |
| إجمالي الحزمة | **48 كلاس** |

## ترتيب تعريف كلاسات البيانات في الـABC (فهرس التحميل)

| الفهرس | الكلاس | الفهرس | الكلاس |
|---|---|---|---|
| 21 | `armyGrade` | 254 | `skillInfo` |
| 24 | `admiralBuffData` | 264 | `equipmentData` |
| 47 | `weaponComponentData` | 277 | `bookData` |
| 57 | `mineData` | 281 | `sArmy` |
| 61 | `HeroBeyong` | 315 | `ConstTrapData` |
| 64 | `heroData` | 327 | `officerRight` |
| 71 | `RegionCityData` | 357 | **`buildingData`** |
| 82 | `GveBuffData` | 360 | **`pveArmyPosition`** |
| 99 | `WCStrategyData` | 374 | `MilitarySoulLevelInfoData` |
| 103 | `MilitarySoulSkillLevleData` | 406 | `guildTech` |
| 109 | `buildingRemould` | 413 | `equipmentStrength` |
| 111 | `admiralData` | 420 | **`techData`** |
| 119 | **`armyData`** | 446 | `ExplodeTrapData` |
| 120 | `WeaponJammerData` | 156 | `npcDefArmy` |
| 131 | `heroSkillInfo` | 151 | `npcDefBase` |
| 142 | `propertyUpgrade` | 189 | `pvpNpcArenaArmy` |
| 146 | `weaponComponentGroup` | 201 | `npcGroupCustom` |
| 148 | `admiralTrainUpgrade` | 161 | `MilitarySoulSkillData` |
| 163 | `buildingEnhance` | 175 | `MilitarySoulBaseData` |
| 188 | `HeroFusion` | 191 | `fightPoint` |
| 224 | `buffData` | 230 | `emblemData` |
| 237 | `WCSkillData` | — | — |

**ملاحظة مهمة:** ده يربط **الجدول بالكلاس اللي بيمسكه**، لكن **مش** بيربطه بمنطق الاستخدام (مين بيعمل `new` للكلاس ده أو بيقرأ منه). ده محتاج bodies الـAS3 — الحاجز موثّق في `as3-blocker.md`.
