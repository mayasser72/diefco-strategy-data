# الجداول الـ٤٢ — جرد كامل وحالة كل جدول

**التاريخ:** ٢٠٢٦-١٢-١٨ · **المصدر:** `data/tables/` (٤٢ ملفًا · ٧٬٧٧٧ صفًا) من `source/client.swf`.

**المحصوم: 11 جدولًا · غير المحسوم: 31 جدولًا.**

## الجداول غير المحسومة — بأعمدتها الأولى

| الجدول | صفوف | أعمدة | أول ٤ أعمدة |
| --- | --- | --- | --- |
| `ConstTrapData` | 6 | 5 | 等级Level · 名称 · 说明 · 升级所需条件 |
| `ExplodeTrapData` | 6 | 5 | 等级Level · 名称 · 说明 · 升级所需条件 |
| `GveBuffData` | 2 | 6 | ID · 类型 1:会长使用 2:排行第一使用 · 持续时间 单位秒 · 增加攻击力 百分比 |
| `HeroBeyong` | 14 | 12 | ID · 英雄名称 · 信物id · 超越最大等级 |
| `HeroFusion` | 33 | 17 | ID · 技能名称 · 描述 · 最大等级 |
| `MilitarySoulBaseData` | 2 | 15 | ID · 军魂名称 · 军魂描述 · 军魂最高等级 |
| `MilitarySoulLevelInfoData` | 160 | 11 | ID · 对应军魂ID · 军魂等级 · 升级消耗的军魂点 |
| `MilitarySoulSkillData` | 240 | 16 | id · 技能名称 · 技能描述 · 品质 |
| `MilitarySoulSkillLevleData` | 40 | 5 | id · 品质1 · 品质2 · 品质3 |
| `WCSkillData` | 18 | 8 | ID · 类型 · 等级 · 加成千分比 |
| `WCStrategyData` | 24 | 10 | ID · 类型 · 加成千分比 · 等级一级指挥官等级影响的所有战略等级为一个数组 |
| `admiralBuffData` | 20 | 7 | 将领ID · 名称 · 描述 · 名将buff类型[1：攻击，2：护盾] |
| `admiralData` | 133 | 29 | 将领ID · 名称 · 国家 · 军衔 |
| `admiralTrainUpgrade` | 51 | 6 | 等级 · 下一培养等级需要将魂数 · 每级增加属性 · 每阶段增加属性 |
| `armyGrade` | 15 | 13 | 流水ID · 突破兵种 · 突破等阶 · 需要道具ID |
| `bookData` | 35 | 16 | ID · 书籍名称 · 描述 · 图片 |
| `buffData` | 8 | 7 | 编号 · 建筑类型 · 建筑名称 · 建筑效果 |
| `buildingEnhance` | 9 | 10 | ID · 类型 · 强化类型[1 初级,2中级,3高级] · 勋章消耗 |
| `emblemData` | 135 | 29 | ID · 徽记名称 · 描述 · 图片 |
| `equipmentData` | 144 | 29 | id · 装备名称 · 图片 · 品质 |
| `equipmentStrength` | 3 | 6 | 流水ID · 强化等级 · 增加属性 · 增加相性 |
| `fightPoint` | 22 | 3 | ID · 说明 · 属性价值 |
| `guildTech` | 10 | 9 | 科技ID · 科技名称 · 科技图标 · 说明 |
| `heroData` | 42 | 42 | 英雄ID · 名称 · 描述 · 头像 |
| `mineData` | 6 | 5 | 等级Level · 名称 · 说明 · 升级所需条件 |
| `npcDefBase` | 835 | 88 | 活动ID · 名字 · 每天最大次数 · 最低等级 |
| `npcGroupCustom` | 30 | 20 | 流水ID · 军团ID · NPCID · 描述 |
| `propertyUpgrade` | 20 | 15 | id · 改造名称 · 改造描述 · 作用对象 |
| `pveArmyPosition` | 2358 | 24 | ID · ID · 兵种ID · 兵种数量 |
| `sArmy` | 127 | 15 | ID · 兵种ID · 注释 · 是否能放入战略兵营 |
| `weaponComponentData` | 88 | 36 | ID · 配件名称 · 描述 · 图片 |

## الجداول المحسومة — ومقابلها في السيرفر

| الجدول | صفوف | أعمدة | المقابل |
| --- | --- | --- | --- |
| `RegionCityData` | 16 | 11 | CityData_2019091902 — نظير موسّع |
| `WeaponJammerData` | 105 | 17 | WeaponJammerCraft_2025092801 — group 1–20 |
| `armyData` | 188 | 59 | ArmyRes_2026101501 — 188/188 مفتاح |
| `buildingData` | 66 | 46 | BuildingRes_2026102601 — 66/66 مفتاح |
| `buildingRemould` | 10 | 15 | BuildingRemould_2014032501 — مطابق تمامًا |
| `heroSkillInfo` | 56 | 25 | Adviserskilldata_2023090701 — نفس رأس الأعمدة |
| `npcDefArmy` | 291 | 7 | NPCDefGift_2020052501 — 80/80 |
| `officerRight` | 17 | 12 | Officer_2018122001 — صلة مرجعية |
| `pvpNpcArenaArmy` | 1235 | 24 | ArenaNpcSet_2014102701 — 390/404 |
| `skillInfo` | 217 | 21 | Adviserskilldata_2023090701 — نفس رأس الأعمدة |
| `techData` | 940 | 18 | ScienceLimit_2015072102 — 940/940 |

## ملاحظات

- **`pveArmyPosition` = ٢٣٥٨ صفًا** — أكبر جدول في العميل، ومواضع جيوش PVE.
- **`npcDefBase` = ٨٣٥ صفًا × ٨٨ عمودًا** — ثاني أكبر جدول، ولا نظير له.
- **`heroData` = ٤٢ صفًا × ٤٢ عمودًا** — ٤٢ بطلًا، وهو مصدر أسماء الأبطال.
- **الجداول التسعة الخاصة بالبحرية (`admiral*`) والـ`MilitarySoul*`** لا نظير لها في السيرفر.
- **`weaponComponentGroup`** = ٢٤ صفًا داخل `weaponComponentData` (٨٨ صفًا) — الجدولان في ملف واحد.

**القاعدة:** «غير محسوم» تعني **لم يُبحث بعد**، لا «لا نظير». الفرق مهم.