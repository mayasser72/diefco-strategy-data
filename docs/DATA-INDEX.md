# DATA-INDEX — فهرس الداتا الواحد

**آخر تحديث:** 2026-12-17 · **المصدر الأم:** `source/client.swf`
**الفهرس الآلي الكامل (515 مدخل):** `data/data-index.csv` — **كل ملف نصي/داتا في الريبو** (MD · CSV · TSV · JSON) + مجلدات الأصول، بنوعه وعدد صفوفه وأعمدته وحجمه.
**التوزيع:** MD **318** · TSV **129** · CSV **36** · JSON **25** · مجلدات أصول **7**.

## إزاي تستخدمه في ١٠ ثواني
1. **دوّر في «فين الرقم ده؟»** تحت.
2. **افتح الملف اللي جنبه** واقرأ العمود المذكور.
3. **لو محتاج تتأكد:** الأمر مكتوب في `docs/analysis/numbers-ledger.md`.

> **قرار الـTSV (2026-12-17):** الـ129 مدخل = **٣ نسخ من نفس الـ٤٣ جدول، وكل واحدة ليها دور — التلاتة بتفضل:**
> **`data/swf-tables-utf8/` = المرجع الوحيد للقراءة** · **`data/swf-tables/` = أرشيف البايتات الأصلية، ميتقراش منه وميتشالش** · **`research/origin/data/` = أرشيف نسخة أقدم، متتقراش منه.** العمود `role` في `data-index.csv` بيقول دور كل نسخة.

---

## ١) فين الرقم ده؟

| عايز تعرف | الملف | العمود / المفتاح |
|---|---|---|
| **اسم أي مبنى** | `data/lang-buildings.csv` | `zh` · مفتاح `building<id>_name` |
| **اسم أي وحدة** | `data/lang-units.csv` | `zh` · مفتاح `unit<id>_name` |
| **أسماء الواجهة** | `data/lang-ui.csv` | `zh` |
| **أرقام مبنى** (صحة · تكلفة · وقت · إنتاج · سعة) | `data/building_data.json` | `hp` · `costs` · `repair_time` · `produce` · `capacity` |
| **أرقام برج** (ضرر · مدى · معدل) | `data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv` | **العمود ٢٩ `战斗相关(stats)`** |
| **ضرر/ثانية لبرج** | محسوب | `dps = damage × 40 ÷ rate` |
| **أرقام وحدة** | `data/units-full.csv` | **٣٢ عمود** — `maxHealth` · `damage` · `attackRange` مصفوفات |
| **`clipSize` · `fireRate` · `reloadTime`** | `data/units-full.csv` | سكالار لكل وحدة |
| **ضرر/ثانية لكل وحدة لكل مستوى** | `data/unit-dps-by-level.csv` | `dps` · `cycle_frames` |
| **صحة/ضرر/تكلفة وحدة لكل مستوى** | `data/derived/units_levels.csv` | `hp` · `damage` · `cost_*` |
| **مقاس أرض المبنى** | `data/building-footprint-code.csv` | `size` · `rect` |
| **سبرايت المبنى** | `data/building-sprite-status.csv` | `spritePath` · `httpStatus` |
| **الأصوات** | `audio/sfx-catalog.csv` | اسم الملف · الحجم |
| **شبكة فريمات الشيتات** | `art/units/manifest.json` | `cols` · `rows` · `frame` · `frames` |
| **فهرس كل ملف (بالحجم والمصدر)** | `docs/file-index.csv` | المسار · الحجم · الوصف |
| **حالة كل رقم** | `docs/verification-log.md` | متحقق · مستنتج · مفتوح · **قرار** |

---

## ٢) الجداول الخام — ٤٣ جدول جوّه `client.swf`
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `data/swf-tables-utf8/RedWar_ConstTrapData_zh_CN.tsv` | TSV | 6 | 5 | 等级Level(lv) · 名称(name) · 说明(description) · 升级所需条件(upgrade) · 制造所需条件(co |
| `data/swf-tables-utf8/RedWar_ExplodeTrapData_zh_CN.tsv` | TSV | 6 | 5 | 等级Level(lv) · 名称(name) · 说明(description) · 升级所需条件(upgrade) · 制造所需条件(co |
| `data/swf-tables-utf8/RedWar_GveBuffData_zh_CN.tsv` | TSV | 2 | 6 | ID(id) · 类型 1:会长使用 2:排行第一使用(type) · 持续时间 单位秒(cdTime) · 增加攻击力 百分比(attPe |
| `data/swf-tables-utf8/RedWar_HeroBeyong_zh_CN.tsv` | TSV | 14 | 12 | ID(id) · 英雄名称(name) · 信物id(letterId) · 超越最大等级(maxLevel) · 超越需要信物数量(lig |
| `data/swf-tables-utf8/RedWar_HeroFusion_zh_CN.tsv` | TSV | 33 | 17 | ID(id) · 技能名称(name) · 描述(description) · 最大等级(maxLevel) · 所在技能栏阶数(step) |
| `data/swf-tables-utf8/RedWar_MilitarySoulBaseData_zh_CN.tsv` | TSV | 2 | 15 | ID(ID) · 军魂名称(name) · 军魂描述(description) · 军魂最高等级(SoulLevMax) · 技能最大等级( |
| `data/swf-tables-utf8/RedWar_MilitarySoulLevelInfoData_zh_CN.tsv` | TSV | 160 | 11 | ID(ID) · 对应军魂ID(soulID) · 军魂等级(lev) · 升级消耗的军魂点(levCost) · 该等级增加勇气值(Cou |
| `data/swf-tables-utf8/RedWar_MilitarySoulSkillData_zh_CN.tsv` | TSV | 240 | 16 | id(id) · 技能名称(name) · 技能描述(desc) · 品质(quality) · 作用部队对象(effGroup)[1-步兵 |
| `data/swf-tables-utf8/RedWar_MilitarySoulSkillLevleData_zh_CN.tsv` | TSV | 40 | 5 | id(id) · 品质1(Quality1) · 品质2(Quality2) · 品质3(Quality3) · 品质4(Quality4) |
| `data/swf-tables-utf8/RedWar_RegionCityData_zh_CN.tsv` | TSV | 16 | 11 | 城市ID(id) · 城市名称(cityName) · 所属国家ID(countryId) · 级别[0:都城1:大城2:小城](cityL |
| `data/swf-tables-utf8/RedWar_WCSkillData_zh_CN.tsv` | TSV | 18 | 8 | ID(id) · 类型(type)1护盾 2伤害 3连击 · 等级(level)数组形式同战略对齐 · 加成千分比(bonusPer) ·  |
| `data/swf-tables-utf8/RedWar_WCStrategyData_zh_CN.tsv` | TSV | 24 | 10 | ID(id) · 类型(type)1攻击 2暴击 3生命 4加速  · 加成千分比(bonusPer) · 等级一级指挥官等级影响的所有战略 |
| `data/swf-tables-utf8/RedWar_WeaponJammerData_zh_CN.tsv` | TSV | 105 | 17 | ID(id) · 配件名称(name) · 描述(description) · 图片(url) · 组别(group) · 品质[1白2绿3 |
| `data/swf-tables-utf8/RedWar_admiralBuffData_zh_CN.tsv` | TSV | 20 | 7 | 将领ID(id) · 名称(name) · 描述(description) · 名将buff类型[1：攻击，2：护盾](buff · buf |
| `data/swf-tables-utf8/RedWar_admiralData_zh_CN.tsv` | TSV | 133 | 29 | 将领ID(id) · 名称(name) · 国家(country) · 军衔(militaryRank) · 描述(description) |
| `data/swf-tables-utf8/RedWar_admiralTrainUpgrade_zh_CN.tsv` | TSV | 51 | 6 | 等级(level) · 下一培养等级需要将魂数(maxCount) · 每级增加属性(add) · 每阶段增加属性() · 每阶段增加的属性 |
| `data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv` | TSV | 188 | 59 | 单位类型(type) · 是否有效(useable) · 组类型(group)【1为步兵、2为坦克、3为飞 · 名字(name) · 注释( |
| `data/swf-tables-utf8/RedWar_armyGrade_zh_CN.tsv` | TSV | 15 | 13 | 流水ID(id) · 突破兵种(type) · 突破等阶(grade) · 需要道具ID(itemid) · 突破需要道具数量(itemco |
| `data/swf-tables-utf8/RedWar_bookData_zh_CN.tsv` | TSV | 35 | 16 | ID(id) · 书籍名称(name) · 描述(description) · 图片(url) · 品质[1白2绿3蓝4紫5橙6红](qua |
| `data/swf-tables-utf8/RedWar_buffData_zh_CN.tsv` | TSV | 8 | 7 | 编号(ID) · 建筑类型(TypeId) · 建筑名称(Name) · 建筑效果(BuffTf) · 所有效果等级加成(BuffData) |
| `data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv` | TSV | 66 | 46 | 编号(id) · (cycle)_客户端 · 不明(sale)_客户端 · 注释(unuse) · 名字(name) · 修复时间(repa |
| `data/swf-tables-utf8/RedWar_buildingEnhance_zh_CN.tsv` | TSV | 9 | 10 | ID(id) · 类型(type) · 强化类型[1 初级,2中级,3高级](boost · 勋章消耗(credit) · 等级限制(lev |
| `data/swf-tables-utf8/RedWar_buildingRemould_zh_CN.tsv` | TSV | 10 | 15 | ID[建筑ID*100+改造等级](id) · 建筑ID(buildId) · 改造等级(level) · 建筑需要达到星级(reqBuil |
| `data/swf-tables-utf8/RedWar_emblemData_zh_CN.tsv` | TSV | 135 | 29 | ID(id) · 徽记名称(name) · 描述(description) · 图片(url) · 组别(group) · 等级(level |
| `data/swf-tables-utf8/RedWar_equipmentData_zh_CN.tsv` | TSV | 144 | 29 | id(id) · 装备名称(name) · 图片(pic) · 品质(quality) · 类型(type) · 勇气(atk) · 魅力( |
| `data/swf-tables-utf8/RedWar_equipmentStrength_zh_CN.tsv` | TSV | 3 | 6 | 流水ID(id) · 强化等级(strengthLv) · 增加属性(abilityAdd) · 增加相性(toAbilityAdd) ·  |
| `data/swf-tables-utf8/RedWar_fightPoint_zh_CN.tsv` | TSV | 22 | 3 | ID(id) · 说明(desc) · 属性价值(value) |
| `data/swf-tables-utf8/RedWar_guildTech_zh_CN.tsv` | TSV | 10 | 9 | 科技ID(id) · 科技名称(name) · 科技图标(icon) · 说明(desc) · 等级类型[1:15级2:80级](maxLe |
| `data/swf-tables-utf8/RedWar_heroData_zh_CN.tsv` | TSV | 42 | 42 | 英雄ID(id) · 名称(name) · 描述(description) · 头像(url_small) · 头像(url_circle) |
| `data/swf-tables-utf8/RedWar_heroSkillInfo_zh_CN.tsv` | TSV | 56 | 25 | 技能ID(id) · 技能名称(name) · 技能类型(type)1英雄技能 2被动合作技能  · 合作技能需要的协作英雄(assisHe |
| `data/swf-tables-utf8/RedWar_mineData_zh_CN.tsv` | TSV | 6 | 5 | 等级Level(lv) · 名称(name) · 说明(description) · 升级所需条件(upgrade) · 制造所需条件(co |
| `data/swf-tables-utf8/RedWar_npcDefArmy_zh_CN.tsv` | TSV | 291 | 7 | ID(id) · 所属NPC(npc) · 兵种/建筑ID(enemyId) · 数量(count) · 起始位置x(x) · 起始位置y( |
| `data/swf-tables-utf8/RedWar_npcDefBase_zh_CN.tsv` | TSV | 835 | 88 | 活动ID(id) · 名字(name) · 每天最大次数(maxCount) · 最低等级(reqLevel) · 开启时间(startDa |
| `data/swf-tables-utf8/RedWar_npcGroupCustom_zh_CN.tsv` | TSV | 30 | 20 | 流水ID(id) · 军团ID(groupID) · NPCID(npcID) · 描述(description) · 等级(level)  |
| `data/swf-tables-utf8/RedWar_officerRight_zh_CN.tsv` | TSV | 17 | 12 | 权限ID(id) · 获取方式(getMethod) · 描述(desc) · 权限类型[0被动1主动](actuateType · 恢复国 |
| `data/swf-tables-utf8/RedWar_propertyUpgrade_zh_CN.tsv` | TSV | 20 | 15 | id(id) · 改造名称(name) · 改造描述(desc) · 作用对象(effGroup)[1-步兵2-坦克3 · 作用组别(abi |
| `data/swf-tables-utf8/RedWar_pveArmyPosition_zh_CN.tsv` | TSV | 2358 | 24 | ID(snid) · ID(id) · 兵种ID(type) · 兵种数量(num) · 等级(level) · 星级(grade) · 增 |
| `data/swf-tables-utf8/RedWar_pvpNpcArenaArmy_zh_CN.tsv` | TSV | 1235 | 24 | ID(snid) · ID(id) · 兵种ID(type) · 兵种数量(num) · 等级(level) · 星级(grade) · 增 |
| `data/swf-tables-utf8/RedWar_sArmy_zh_CN.tsv` | TSV | 127 | 15 | ID(id) · 兵种ID(type) · 注释(unuse) · 是否能放入战略兵营(canEnterBarrac · 兵是否满血才能放入 |
| `data/swf-tables-utf8/RedWar_skillInfo_zh_CN.tsv` | TSV | 222 | 21 | ID(id) · 技能名称(name) · 组别(group) · 技能品质(quality) · 技能等级(level) · 技能图标[1 |
| `data/swf-tables-utf8/RedWar_techData_zh_CN.tsv` | TSV | 940 | 18 | idx(id) · 科技ID(techId) · 科技等级(level) · 荣誉值(costHonor) · 勋章(costCredit) |
| `data/swf-tables-utf8/RedWar_weaponComponentData_zh_CN.tsv` | TSV | 88 | 36 | ID(id) · 配件名称(name) · 描述(description) · 图片(url) · 品质[1白2绿3蓝4紫5橙6红7核心]( |
| `data/swf-tables-utf8/RedWar_weaponComponentGroup_zh_CN.tsv` | TSV | 24 | 11 | ID(id) · 组别(group)[1-步兵2-坦克3-飞机4- · 配件等级(componentLv) · 作用类型(effType)[ |

**الأعمدة الكاملة:** `docs/analysis/tables-schema.md`

---

## ٣) الجداول المشتقة
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `data/derived/building_levels.csv` | CSV | 575 | 12 | id · name · level · hp · metal · oil · other · build_time_sec · requir |
| `data/derived/defenses.csv` | CSV | 115 | 17 | id · name · type · level · hp · damage · range · rate · splash · speed |
| `data/derived/units.csv` | CSV | 188 | 23 | type_id · name · group · useable · pop · hp · speed · damage · range · |
| `data/derived/units_levels.csv` | CSV | 1484 | 12 | type_id · name · group · level · hp · damage · cost_metal · cost_oil · |

---

## ٤) جداول `data/` التحليلية
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `data/air-units.json` | JSON | 13 | 8 | _file · _version · _supersedes · _source · units · sixthAirUnit · unma |
| `data/asset-symbols.csv` | CSV | 700 | 3 | character_id · symbol_name · category |
| `data/building-art-gap.csv` | CSV | 66 | 9 | data_id · name · type · art_folder · art_files · art_state · spare · h |
| `data/building-damage-audit.csv` | CSV | 19 | 12 | path · base_size · has_damaged · has_destroyed · damaged_size · damage |
| `data/building-footprint-code.csv` | CSV | 66 | 6 | id · name · size · rect · source · notes |
| `data/building-hit-clips.csv` | CSV | 48 | 5 | building_id · building_name · character_id · symbol_name · in_building |
| `data/building-names.csv` | CSV | 66 | 6 | id · name_en · name_zh · translation_ar_ours · spare · name_en_source |
| `data/building-reencode-check.csv` | CSV | 11 | 11 | building · file · w · h · repo_bytes · site_bytes · repo_mode · site_m |
| `data/building-sprite-status.csv` | CSV | 66 | 5 | id · name_en · spritePath · source · httpStatus |
| `data/building_data.json` | JSON | 66 | 8 | 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8 |
| `data/data-index.csv` | CSV | 103 | 8 | path · kind · rows · cols · source · used_by · status · note |
| `data/deps-building-to-building.csv` | CSV | 548 | 7 | building_id · building_name · level · requires_type · requires_count · |
| `data/deps-research-to-building.csv` | CSV | 940 | 11 | techId · level · name · techCenterLevel · userLevel · costHonor · cost |
| `data/foreign-keys.csv` | CSV | 22 | 7 | from_table · from_column · to_table · to_column · distinct_values · ma |
| `data/lang-buildings.csv` | CSV | 133 | 5 | key · id · field · zh · en_from_building_data |
| `data/lang-ui.csv` | CSV | 2064 | 2 | key · zh |
| `data/lang-units.csv` | CSV | 227 | 4 | key · id · field · zh |
| `data/projectile-data-code.csv` | CSV | 53 | 12 | type_int · armorType1 · armorType2 · armorType3 · armorType4 · splashR |
| `data/pve-army-position.csv` | CSV | 2358 | 24 | snid · id · type · num · level · grade · pecatk · pecatkph · pechp · p |
| `data/pve-missions.csv` | CSV | 835 | 10 | mission_id · name · maxCount · reqLevel · startDay · startTime · endDa |
| `data/pve-placements.csv` | CSV | 291 | 7 | row_id · npc · enemyId · count · x · y · time |
| `data/table-classes.csv` | CSV | 43 | 4 | define_binary_data_id · table_asset · as3_class · abc_index |
| `data/ui-panels.csv` | CSV | 385 | 14 | panel_id · name · width · height · close · frame · button · view_src · |
| `data/unit-dps-by-level.csv` | CSV | 1422 | 12 | type · name · group · level · damage · clipSize · fireRate · reloadTim |
| `data/unit-names.csv` | CSV | 136 | 3 | id · name_zh · translation_ar_ours |
| `data/unit-sounds.csv` | CSV | 26 | 4 | type_id · unit_name · sound_files · count |
| `data/unit-type-ids.csv` | CSV | 188 | 16 | type_id · name · nickname · group · training_building · pop · cost_met |
| `data/units-full.csv` | CSV | 188 | 32 | type_id · name · group · useable · storage · requires · maxSpeed · pro |

---

## ٥) التحليلات المكتوبة
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `docs/analysis/DATA-MAP.md` | MD | — | — | DATA-MAP — خريطة الداتا الكاملة |
| `docs/analysis/README.md` | MD | — | — | تحليل كود اللعبة — الفهرس |
| `docs/analysis/asset-map.md` | MD | — | — | خريطة الأصول: كل مفتاح مرئي/مسموع في العميل |
| `docs/analysis/building-art-gap.md` | MD | — | — | الفن مقابل الداتا — إيه الناقص (٢٠٢٦-١٢-١٧ · نسخة مصحّحة) |
| `docs/analysis/building-damage-audit.md` | MD | — | — | تدقيق الحزمة — مبنى ضد نسخته المتضررة (الجولة الأولى ٢٠٢٦-١٢-١٧) |
| `docs/analysis/building-footprint.md` | MD | — | — | مقاس الأرض (footprint) لكل مبنى — من الكود، مش من الداتا |
| `docs/analysis/combat-formula.md` | MD | — | — | معادلة الضرر — من كود اللعبة نفسه (pcode) |
| `docs/analysis/combat-model.md` | MD | — | — | معادلات القتال: جدول الضرر ضد التدريع موجود — في عمود واحد |
| `docs/analysis/foreign-keys.md` | MD | — | — | خريطة المفاتيح الأجنبية (من الجداول نفسها، قيمة بقيمة) |
| `docs/analysis/game-tree.md` | MD | — | — | تحليل شجرة اللعبة من كود client.swf |
| `docs/analysis/heroes.md` | MD | — | — | الأبطال: الـ42 وحدة اللي مش في أي جدول جيش — فين بتظهر |
| `docs/analysis/id-links.md` | MD | — | — | ربط المعرّفات: `<id>` ↔ `type_id` (أصوات · صور · طلق) |
| `docs/analysis/language-search.md` | MD | — | — | البحث عن ملف/بناء اللغة العربية — الحصيلة (٢٠٢٦-١٢-١٧) |
| `docs/analysis/name-conflicts.md` | MD | — | — | تعارضات الأسماء (٢٠٢٦-١٢-١٧) |
| `docs/analysis/numbers-ledger.md` | MD | — | — | سجل الأرقام — كل رقم اتقال، ومعه أمره |
| `docs/analysis/pve-map-source.md` | MD | — | — | مصدر بيانات الخريطة/التضاريس لمهام PvE |
| `docs/analysis/pve-structure.md` | MD | — | — | بنية PvE: المهمات ← مستويات الصعوبة ← قواعد الـNPC ← الجيش |
| `docs/analysis/reference-map.md` | MD | — | — | خريطة الريفيرنس: كل عنصر في فريم ٢٠١٢ ← مصدره في الداتا |
| `docs/analysis/scripts/README.md` | MD | — | — | إعادة التشغيل — أوامر توليد كل ملف من `source/client.swf` |
| `docs/analysis/table-consumers.md` | MD | — | — | مستهلك كل جدول: 43/43 جدول ليه كلاس في الـABC |
| `docs/analysis/tables-schema.md` | MD | — | — | جداول البيانات المضمّنة في client.swf |
| `docs/analysis/ui-panels.md` | MD | — | — | شجرة شاشات الواجهة من `dll.xml` |

---

## ٦) فهارس `docs/` والأصول الأصلية
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `docs/file-index.csv` | CSV | 1429 | 6 | path · bytes · what · raw_source · analyzed_in · status |
| `docs/nidaa-units-tree-v7.csv` | CSV | 605 | 8 | ﻿category · entity · field · value · dependency · source · status · no |

| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `source/` | مجلد أصول | 7 | — | 7 ملف غير نصي · 14,295,281 بايت |

---

## ٧) مجلدات الأصول
| الملف | النوع | صفوف | أعمدة | العمود/العنوان |
|---|---|---|---|---|
| `art/` | مجلد أصول | 256 | — | 256 ملف غير نصي · 9,210,401 بايت |
| `audio/` | مجلد أصول | 340 | — | 340 ملف غير نصي · 7,572,109 بايت |
| `design/` | مجلد أصول | 1 | — | 1 ملف غير نصي · 114,292 بايت |
| `docs/` | مجلد أصول | 13 | — | 13 ملف غير نصي · 5,079,408 بايت |
| `media/` | مجلد أصول | 107 | — | 107 ملف غير نصي · 41,048,029 بايت |
| `research/` | مجلد أصول | 188 | — | 188 ملف غير نصي · 14,175,958 بايت |
| `source/` | مجلد أصول | 7 | — | 7 ملف غير نصي · 14,295,281 بايت |

---

## ٨) أرقام ثابتة (أمرها في `numbers-ledger.md`)

| الرقم | إيه هو |
|---|---|
| **٦٦** | صفوف `buildingData` = **٥٥ مبنى حقيقي + ١١ احتياطي** |
| **٥** | صفوف اسمها `SPARE` (8 · 12 · 15 · 16 · 18) |
| **٨** | صفوف باسم فاضي (32–39) — اللغة تسمّي 33 `Long Range Strike` و34 `Repair Shop`، والباقي `SPARE` |
| **١٨٨** | وحدات |
| **١٣٦** | وحدة ليها اسم في اللغة |
| **١٤٨٤** | صف `units_levels` = ١٤٤×١٠ + ٤٤×١ |
| **١٬٤٢٢** | صف `unit-dps-by-level` |
| **٩٬٧٦٨** | مفتاح في ملف اللغة · ١٥ قسم · ١٠٬٤٢٨ سطر · ١٬١١٣٬٠٥١ بايت |
| **٤٠** | إطار/ثانية من هيدر `client.swf` |
| **12** | أبراج في `buildingData` |
