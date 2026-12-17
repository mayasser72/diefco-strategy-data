# مصدر بيانات الخريطة/التضاريس لمهام PvE

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| كلاس الخريطة | `?_-3pZ?/MAP.pcode` (كونستراكتور سطر **253**، `MAP(param1:String)`) |
| تحميل خريطة PvE | `?_-3pZ?/MAP.pcode` سطور **2041–2051** |
| تحميل خريطة حرب الجيلد | `?_-3pZ?/MAP.pcode` سطور **653–660** |
| جدول المهام | `data/swf-tables-utf8/RedWar_npcDefBase_zh_CN.tsv` (**835** صف × **88** عمود) |
| مواقع الوحدات | `RedWar_npcDefArmy_zh_CN.tsv` (x,y) · `RedWar_pveArmyPosition_zh_CN.tsv` (**2,358** صف) |
| أمر الاستخراج | `java -jar ffdec.jar -format script:pcode -export script /tmp/pcode source/client.swf` |
| المخرج | `docs/analysis/pve-map-source.md` |

## 1) الإجابة: التضاريس **مش جوه `client.swf`** — ملف SWF خارجي

`?_-3pZ?.MAP` بتبني `SWFLoader` على المسار:

```
GLOBAL._storageURL + "pveBattleIcon/PVEBattleMap.swf"
```

**الدليل** (`MAP.pcode` سطور 2040–2051، نصّي):
```
findpropstrict SWFLoader
getlex GLOBAL
getproperty _storageURL
pushstring "pveBattleIcon/PVEBattleMap.swf"
add
pushstring "name" / pushstring "PVEBattleMap" / pushstring "onComplete"
newobject 2
constructprop SWFLoader, 2
```

ونفس النمط لحرب الجيلد (سطور 653–660): `_storageURL + "guildIcons/GuildBattleMap.swf"`.
الخريطة **مش** من الـ43 جدول، ولا من `DefineBinaryData`، ولا من `config.xml`.

## 2) أسماء الخرايط اللي الكود بيطلبها

| الاسم في الكود | السياق |
|---|---|
| `PVEBattleMap` | مهام PvE (`MAP.pcode:1968 · 2043 · 2046 · 12561 · 12633`) |
| `GVGMap` · `GVGBattleMap` | معارك GvG |
| `GVEMap` | GvE |
| `guildBattleMap` | حرب الجيلد |
| `countryMap` · `RegionCountryMap` | خريطة الدولة |
| `mcGardenMap` | الحديقة/القاعدة |

## 3) اللي في الجداول فعلاً (ومفيش فيه إحداثيات خريطة)

| الجدول | الصفوف | اللي فيه |
|---|---|---|
| `npcDefBase` | **835** | `maxCount · reqLevel · startDay/Time · endDay/Time` + **80 عمود صعوبة** (`难度1..难度80`) |
| `npcDefArmy` | — | `npc · enemyId · count · x · y · time` — وكل الصفوف على **x = −900 · y = 600** (نقطة واحدة) |
| `pveArmyPosition` | **2,358** | `snid · id · type · num · level · grade` + بافات `pecatk/pecatkph/pechp/…/pecdmgdel` — **مفيش x,y** |

**النتيجة:** الداتا بتقول **مين** بيحارب (تشكيل الوحدات ومستوياتها وبافاتها) و**امتى**،
لكن **مش بتقول فين** على الأرض ولا شكل التضاريس. الموضع الوحيد = نقطة ظهور واحدة (−900, 600).

## 4) يعني إيه للريميك

1. **التضاريس لازم تتبني** (أو نلاقي `PVEBattleMap.swf` من نفس الـ`_storageURL`).
2. أي «خريطة PvE» في الريميك **مش مستخرجة من اللعبة** — لازم تتسجّل كقرار تصميم، مش كرقم من الداتا.
3. التشكيل والمواجهة (مين ضد مين، بأي مستوى وباف إيه) **مستخرجة بالكامل** من `npcDefBase` + `npcDefArmy` + `pveArmyPosition`.
