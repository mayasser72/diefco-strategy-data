# DATA-INDEX — فهرس الداتا الواحد

**آخر تحديث:** 2026-12-17 · **المصدر الأم:** `source/client.swf`
**الفهرس الآلي الكامل (١٠٣ مدخل):** `data/data-index.csv` — كل ملف ومعه نوعه وعدد صفوفه وأعمدته ومصدره.
**الملف ده** هو اللي تفتحه لما حد يسأل «الرقم ده منين؟».

## إزاي تستخدمه في ١٠ ثواني
1. **دوّر على الكلمة في القسم «فين الرقم ده؟»** تحت.
2. **افتح الملف اللي جنبها** — واقرأ العمود المذكور.
3. **لو محتاج تتأكد:** الأمر مكتوب جنب كل رقم في `docs/analysis/numbers-ledger.md`.

---

## ١) فين الرقم ده؟ (الخريطة السريعة)

| عايز تعرف | الملف | العمود / المفتاح |
|---|---|---|
| **اسم أي مبنى** (بالعربي أو الصيني أو الإنجليزي) | `data/lang-buildings.csv` | `zh` · مفتاح `building<id>_name` |
| **اسم أي وحدة** | `data/lang-units.csv` | `zh` · مفتاح `unit<id>_name` |
| **أسماء الواجهة كلها** | `data/lang-ui.csv` | `zh` |
| **أرقام مبنى** (صحة · تكلفة · وقت · إنتاج · سعة) | `data/building_data.json` | `hp` · `costs` · `repair_time` · `produce` · `capacity` (كلها مصفوفة لكل مستوى) |
| **أرقام برج** (ضرر · مدى · معدل) | `data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv` | **العمود ٢٩ `战斗相关(stats)`** — JSON لكل مستوى |
| **ضرر/ثانية لبرج** | (محسوب) `dps = damage × 40 ÷ rate` | العمود ٢٩ · ٤٠ fps من هيدر الـSWF |
| **أرقام وحدة** (صحة · ضرر · مدى · سرعة · تكلفة) | `data/units-full.csv` | **٣٢ عمود** — `maxHealth` · `damage` · `attackRange` مصفوفات ١٠ مستويات |
| **`clipSize` · `fireRate` · `reloadTime`** | `data/units-full.csv` | سكالار لكل وحدة (مش لكل مستوى) |
| **ضرر/ثانية لكل وحدة لكل مستوى** | `data/unit-dps-by-level.csv` | `dps` · `cycle_frames` |
| **صحة/ضرر/تكلفة وحدة لكل مستوى** | `data/derived/units_levels.csv` | `hp` · `damage` · `cost_*` |
| **مقاس أرض المبنى** | `data/building-footprint-code.csv` | `size` · `rect` |
| **سبرايت المبنى موجود ولا لأ** | `data/building-sprite-status.csv` | `spritePath` · `httpStatus` |
| **حالة الأصوات** | `audio/sfx-catalog.csv` | اسم الملف · الحجم |
| **شبكة فريمات شيتات الوحدات** | `art/units/manifest.json` | `cols` · `rows` · `frame` · `frames` |
| **فهرس كل ملف في الريبو** | `docs/file-index.csv` | المسار · الحجم · الوصف · المصدر |

---

## ٢) الجداول الخام — ٤٣ جدول جوّه `client.swf`
| الملف | نوعه | صفوف | أعمدة | مصدره | ملاحظة |
|---|---|---|---|---|---|
| `data/swf-tables-utf8/RedWar_ConstTrapData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 6 | 5 | source/client.swf · DefineBinaryData | 等级Level(lv) | 名称(name) | 说明(description) | 升级所需条件(upgrade) | |
| `data/swf-tables-utf8/RedWar_ExplodeTrapData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 6 | 5 | source/client.swf · DefineBinaryData | 等级Level(lv) | 名称(name) | 说明(description) | 升级所需条件(upgrade) | |
| `data/swf-tables-utf8/RedWar_GveBuffData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 2 | 6 | source/client.swf · DefineBinaryData | ID(id) | 类型 1:会长使用 2:排行第一使用(type) | 持续时间 单位秒(cdTime) | 增加攻击力 |
| `data/swf-tables-utf8/RedWar_HeroBeyong_zh_CN.tsv` | جدول SWF خام (UTF-8) | 14 | 12 | source/client.swf · DefineBinaryData | ID(id) | 英雄名称(name) | 信物id(letterId) | 超越最大等级(maxLevel) | 超越 |
| `data/swf-tables-utf8/RedWar_HeroFusion_zh_CN.tsv` | جدول SWF خام (UTF-8) | 33 | 17 | source/client.swf · DefineBinaryData | ID(id) | 技能名称(name) | 描述(description) | 最大等级(maxLevel) | 所在技 |
| `data/swf-tables-utf8/RedWar_MilitarySoulBaseData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 2 | 15 | source/client.swf · DefineBinaryData | ID(ID) | 军魂名称(name) | 军魂描述(description) | 军魂最高等级(SoulLevMax) |
| `data/swf-tables-utf8/RedWar_MilitarySoulLevelInfoData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 160 | 11 | source/client.swf · DefineBinaryData | ID(ID) | 对应军魂ID(soulID) | 军魂等级(lev) | 升级消耗的军魂点(levCost) | 该等 |
| `data/swf-tables-utf8/RedWar_MilitarySoulSkillData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 240 | 16 | source/client.swf · DefineBinaryData | id(id) | 技能名称(name) | 技能描述(desc) | 品质(quality) | 作用部队对象(effG |
| `data/swf-tables-utf8/RedWar_MilitarySoulSkillLevleData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 40 | 5 | source/client.swf · DefineBinaryData | id(id) | 品质1(Quality1) | 品质2(Quality2) | 品质3(Quality3) | 品质4 |
| `data/swf-tables-utf8/RedWar_RegionCityData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 16 | 11 | source/client.swf · DefineBinaryData | 城市ID(id) | 城市名称(cityName) | 所属国家ID(countryId) | 级别[0:都城1:大城2 |
| `data/swf-tables-utf8/RedWar_WCSkillData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 18 | 8 | source/client.swf · DefineBinaryData | ID(id) | 类型(type)1护盾 2伤害 3连击 | 等级(level)数组形式同战略对齐 | 加成千分比(bo |
| `data/swf-tables-utf8/RedWar_WCStrategyData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 24 | 10 | source/client.swf · DefineBinaryData | ID(id) | 类型(type)1攻击 2暴击 3生命 4加速 5对坦克伤害 6减伤 | 加成千分比(bonusPer |
| `data/swf-tables-utf8/RedWar_WeaponJammerData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 105 | 17 | source/client.swf · DefineBinaryData | ID(id) | 配件名称(name) | 描述(description) | 图片(url) | 组别(group)  |
| `data/swf-tables-utf8/RedWar_admiralBuffData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 20 | 7 | source/client.swf · DefineBinaryData | 将领ID(id) | 名称(name) | 描述(description) | 名将buff类型[1：攻击，2：护盾]( |
| `data/swf-tables-utf8/RedWar_admiralData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 133 | 29 | source/client.swf · DefineBinaryData | 将领ID(id) | 名称(name) | 国家(country) | 军衔(militaryRank) | 描述(de |
| `data/swf-tables-utf8/RedWar_admiralTrainUpgrade_zh_CN.tsv` | جدول SWF خام (UTF-8) | 51 | 6 | source/client.swf · DefineBinaryData | 等级(level) | 下一培养等级需要将魂数(maxCount) | 每级增加属性(add) | 每阶段增加属性()  |
| `data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 188 | 59 | source/client.swf · DefineBinaryData | 单位类型(type) | 是否有效(useable) | 组类型(group)【1为步兵、2为坦克、3为飞机、4为地面英 |
| `data/swf-tables-utf8/RedWar_armyGrade_zh_CN.tsv` | جدول SWF خام (UTF-8) | 15 | 13 | source/client.swf · DefineBinaryData | 流水ID(id) | 突破兵种(type) | 突破等阶(grade) | 需要道具ID(itemid) | 突破需要道 |
| `data/swf-tables-utf8/RedWar_bookData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 35 | 16 | source/client.swf · DefineBinaryData | ID(id) | 书籍名称(name) | 描述(description) | 图片(url) | 品质[1白2绿3蓝4 |
| `data/swf-tables-utf8/RedWar_buffData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 8 | 7 | source/client.swf · DefineBinaryData | 编号(ID) | 建筑类型(TypeId) | 建筑名称(Name) | 建筑效果(BuffTf) | 所有效果等级加成 |
| `data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 66 | 46 | source/client.swf · DefineBinaryData | 编号(id) | (cycle)_客户端 | 不明(sale)_客户端 | 注释(unuse) | 名字(name) | |
| `data/swf-tables-utf8/RedWar_buildingEnhance_zh_CN.tsv` | جدول SWF خام (UTF-8) | 9 | 10 | source/client.swf · DefineBinaryData | ID(id) | 类型(type) | 强化类型[1 初级,2中级,3高级](boosttype) | 勋章消耗(cre |
| `data/swf-tables-utf8/RedWar_buildingRemould_zh_CN.tsv` | جدول SWF خام (UTF-8) | 10 | 15 | source/client.swf · DefineBinaryData | ID[建筑ID*100+改造等级](id) | 建筑ID(buildId) | 改造等级(level) | 建筑需要达到 |
| `data/swf-tables-utf8/RedWar_emblemData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 135 | 29 | source/client.swf · DefineBinaryData | ID(id) | 徽记名称(name) | 描述(description) | 图片(url) | 组别(group)  |
| `data/swf-tables-utf8/RedWar_equipmentData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 144 | 29 | source/client.swf · DefineBinaryData | id(id) | 装备名称(name) | 图片(pic) | 品质(quality) | 类型(type) | 勇气( |
| `data/swf-tables-utf8/RedWar_equipmentStrength_zh_CN.tsv` | جدول SWF خام (UTF-8) | 3 | 6 | source/client.swf · DefineBinaryData | 流水ID(id) | 强化等级(strengthLv) | 增加属性(abilityAdd) | 增加相性(toAbil |
| `data/swf-tables-utf8/RedWar_fightPoint_zh_CN.tsv` | جدول SWF خام (UTF-8) | 22 | 3 | source/client.swf · DefineBinaryData | ID(id) | 说明(desc) | 属性价值(value) |
| `data/swf-tables-utf8/RedWar_guildTech_zh_CN.tsv` | جدول SWF خام (UTF-8) | 10 | 9 | source/client.swf · DefineBinaryData | 科技ID(id) | 科技名称(name) | 科技图标(icon) | 说明(desc) | 等级类型[1:15级2: |
| `data/swf-tables-utf8/RedWar_heroData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 42 | 42 | source/client.swf · DefineBinaryData | 英雄ID(id) | 名称(name) | 描述(description) | 头像(url_small) | 头像(u |
| `data/swf-tables-utf8/RedWar_heroSkillInfo_zh_CN.tsv` | جدول SWF خام (UTF-8) | 56 | 25 | source/client.swf · DefineBinaryData | 技能ID(id) | 技能名称(name) | 技能类型(type)1英雄技能 2被动合作技能 3主动合作技能 | 合作 |
| `data/swf-tables-utf8/RedWar_mineData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 6 | 5 | source/client.swf · DefineBinaryData | 等级Level(lv) | 名称(name) | 说明(description) | 升级所需条件(upgrade) | |
| `data/swf-tables-utf8/RedWar_npcDefArmy_zh_CN.tsv` | جدول SWF خام (UTF-8) | 291 | 7 | source/client.swf · DefineBinaryData | ID(id) | 所属NPC(npc) | 兵种/建筑ID(enemyId) | 数量(count) | 起始位置x(x |
| `data/swf-tables-utf8/RedWar_npcDefBase_zh_CN.tsv` | جدول SWF خام (UTF-8) | 835 | 88 | source/client.swf · DefineBinaryData | 活动ID(id) | 名字(name) | 每天最大次数(maxCount) | 最低等级(reqLevel) | 开启 |
| `data/swf-tables-utf8/RedWar_npcGroupCustom_zh_CN.tsv` | جدول SWF خام (UTF-8) | 30 | 20 | source/client.swf · DefineBinaryData | 流水ID(id) | 军团ID(groupID) | NPCID(npcID) | 描述(description) |  |
| `data/swf-tables-utf8/RedWar_officerRight_zh_CN.tsv` | جدول SWF خام (UTF-8) | 17 | 12 | source/client.swf · DefineBinaryData | 权限ID(id) | 获取方式(getMethod) | 描述(desc) | 权限类型[0被动1主动](actuate |
| `data/swf-tables-utf8/RedWar_propertyUpgrade_zh_CN.tsv` | جدول SWF خام (UTF-8) | 20 | 15 | source/client.swf · DefineBinaryData | id(id) | 改造名称(name) | 改造描述(desc) | 作用对象(effGroup)[1-步兵2-坦克3- |
| `data/swf-tables-utf8/RedWar_pveArmyPosition_zh_CN.tsv` | جدول SWF خام (UTF-8) | 2358 | 24 | source/client.swf · DefineBinaryData | ID(snid) | ID(id) | 兵种ID(type) | 兵种数量(num) | 等级(level) | 星级( |
| `data/swf-tables-utf8/RedWar_pvpNpcArenaArmy_zh_CN.tsv` | جدول SWF خام (UTF-8) | 1235 | 24 | source/client.swf · DefineBinaryData | ID(snid) | ID(id) | 兵种ID(type) | 兵种数量(num) | 等级(level) | 星级( |
| `data/swf-tables-utf8/RedWar_sArmy_zh_CN.tsv` | جدول SWF خام (UTF-8) | 127 | 15 | source/client.swf · DefineBinaryData | ID(id) | 兵种ID(type) | 注释(unuse) | 是否能放入战略兵营(canEnterBarracks |
| `data/swf-tables-utf8/RedWar_skillInfo_zh_CN.tsv` | جدول SWF خام (UTF-8) | 222 | 21 | source/client.swf · DefineBinaryData | ID(id) | 技能名称(name) | 组别(group) | 技能品质(quality) | 技能等级(level |
| `data/swf-tables-utf8/RedWar_techData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 940 | 18 | source/client.swf · DefineBinaryData | idx(id) | 科技ID(techId) | 科技等级(level) | 荣誉值(costHonor) | 勋章(c |
| `data/swf-tables-utf8/RedWar_weaponComponentData_zh_CN.tsv` | جدول SWF خام (UTF-8) | 88 | 36 | source/client.swf · DefineBinaryData | ID(id) | 配件名称(name) | 描述(description) | 图片(url) | 品质[1白2绿3蓝4 |
| `data/swf-tables-utf8/RedWar_weaponComponentGroup_zh_CN.tsv` | جدول SWF خام (UTF-8) | 24 | 11 | source/client.swf · DefineBinaryData | ID(id) | 组别(group)[1-步兵2-坦克3-飞机4-英雄] | 配件等级(componentLv) | 作 |

**الأعمدة الكاملة لكل الـ٤٣ جدول:** `docs/analysis/tables-schema.md`

---

## ٣) الجداول المشتقة والمحللة
| الملف | نوعه | صفوف | أعمدة | مصدره | ملاحظة |
|---|---|---|---|---|---|
| `data/derived/building_levels.csv` | جدول مشتق | 575 | 12 | data/swf-tables-utf8/ | id · name · level · hp · metal · oil · other · build_time_se |
| `data/derived/defenses.csv` | جدول مشتق | 115 | 17 | data/swf-tables-utf8/ | id · name · type · level · hp · damage · range · rate |
| `data/derived/units.csv` | جدول مشتق | 188 | 23 | data/swf-tables-utf8/ | type_id · name · group · useable · pop · hp · speed · damage |
| `data/derived/units_levels.csv` | جدول مشتق | 1484 | 12 | data/swf-tables-utf8/ | type_id · name · group · level · hp · damage · cost_metal ·  |
| `data/asset-symbols.csv` | جدول تحليلي | 700 | 3 | مصادر متعددة (انظر docs/analysis) | character_id · symbol_name · category |
| `data/building-art-gap.csv` | جدول تحليلي | 66 | 9 | مصادر متعددة (انظر docs/analysis) | data_id · name · type · art_folder · art_files · art_state · |
| `data/building-damage-audit.csv` | جدول تحليلي | 19 | 12 | مصادر متعددة (انظر docs/analysis) | path · base_size · has_damaged · has_destroyed · damaged_siz |
| `data/building-footprint-code.csv` | جدول تحليلي | 66 | 6 | مصادر متعددة (انظر docs/analysis) | id · name · size · rect · source · notes |
| `data/building-hit-clips.csv` | جدول تحليلي | 48 | 5 | مصادر متعددة (انظر docs/analysis) | building_id · building_name · character_id · symbol_name · i |
| `data/building-names.csv` | جدول تحليلي | 66 | 6 | مصادر متعددة (انظر docs/analysis) | id · name_en · name_zh · translation_ar_ours · spare · name_ |
| `data/building-reencode-check.csv` | جدول تحليلي | 11 | 11 | مصادر متعددة (انظر docs/analysis) | building · file · w · h · repo_bytes · site_bytes · repo_mod |
| `data/building-sprite-status.csv` | جدول تحليلي | 66 | 5 | مصادر متعددة (انظر docs/analysis) | id · name_en · spritePath · source · httpStatus |
| `data/deps-building-to-building.csv` | جدول تحليلي | 548 | 7 | مصادر متعددة (انظر docs/analysis) | building_id · building_name · level · requires_type · requir |
| `data/deps-research-to-building.csv` | جدول تحليلي | 940 | 11 | مصادر متعددة (انظر docs/analysis) | techId · level · name · techCenterLevel · userLevel · costHo |
| `data/foreign-keys.csv` | جدول تحليلي | 22 | 7 | مصادر متعددة (انظر docs/analysis) | from_table · from_column · to_table · to_column · distinct_v |
| `data/lang-buildings.csv` | جدول تحليلي | 133 | 5 | مصادر متعددة (انظر docs/analysis) | key · id · field · zh · en_from_building_data |
| `data/lang-ui.csv` | جدول تحليلي | 2064 | 2 | مصادر متعددة (انظر docs/analysis) | key · zh |
| `data/lang-units.csv` | جدول تحليلي | 227 | 4 | مصادر متعددة (انظر docs/analysis) | key · id · field · zh |
| `data/projectile-data-code.csv` | جدول تحليلي | 53 | 12 | مصادر متعددة (انظر docs/analysis) | type_int · armorType1 · armorType2 · armorType3 · armorType4 |
| `data/pve-army-position.csv` | جدول تحليلي | 2358 | 24 | مصادر متعددة (انظر docs/analysis) | snid · id · type · num · level · grade · pecatk · pecatkph |
| `data/pve-missions.csv` | جدول تحليلي | 835 | 10 | مصادر متعددة (انظر docs/analysis) | mission_id · name · maxCount · reqLevel · startDay · startTi |
| `data/pve-placements.csv` | جدول تحليلي | 291 | 7 | مصادر متعددة (انظر docs/analysis) | row_id · npc · enemyId · count · x · y · time |
| `data/table-classes.csv` | جدول تحليلي | 43 | 4 | مصادر متعددة (انظر docs/analysis) | define_binary_data_id · table_asset · as3_class · abc_index |
| `data/ui-panels.csv` | جدول تحليلي | 385 | 14 | مصادر متعددة (انظر docs/analysis) | panel_id · name · width · height · close · frame · button ·  |
| `data/unit-dps-by-level.csv` | جدول تحليلي | 1422 | 12 | مصادر متعددة (انظر docs/analysis) | type · name · group · level · damage · clipSize · fireRate · |
| `data/unit-names.csv` | جدول تحليلي | 136 | 3 | مصادر متعددة (انظر docs/analysis) | id · name_zh · translation_ar_ours |
| `data/unit-sounds.csv` | جدول تحليلي | 26 | 4 | مصادر متعددة (انظر docs/analysis) | type_id · unit_name · sound_files · count |
| `data/unit-type-ids.csv` | جدول تحليلي | 188 | 16 | مصادر متعددة (انظر docs/analysis) | type_id · name · nickname · group · training_building · pop  |
| `data/units-full.csv` | جدول تحليلي | 188 | 32 | مصادر متعددة (انظر docs/analysis) | type_id · name · group · useable · storage · requires · maxS |
| `data/air-units.json` | JSON | 13 | 6 | data/swf-tables-utf8/ | _file · _version · _supersedes · _source · units · sixthAirU |
| `data/building_data.json` | JSON | 66 | 6 | data/swf-tables-utf8/ | 1 · 2 · 3 · 4 · 5 · 6 |

---

## ٤) التحليلات المكتوبة (٢٠)
| الملف | نوعه | صفوف | أعمدة | مصدره | ملاحظة |
|---|---|---|---|---|---|
| `docs/analysis/DATA-MAP.md` | تحليل مكتوب | — | — | — | # DATA-MAP — خريطة الداتا الكاملة |
| `docs/analysis/README.md` | تحليل مكتوب | — | — | — | # تحليل كود اللعبة — الفهرس |
| `docs/analysis/asset-map.md` | تحليل مكتوب | — | — | — | # خريطة الأصول: كل مفتاح مرئي/مسموع في العميل |
| `docs/analysis/building-art-gap.md` | تحليل مكتوب | — | — | — | # الفن مقابل الداتا — إيه الناقص (٢٠٢٦-١٢-١٧ · نسخة مصحّحة) |
| `docs/analysis/building-damage-audit.md` | تحليل مكتوب | — | — | — | # تدقيق الحزمة — مبنى ضد نسخته المتضررة (الجولة الأولى ٢٠٢٦- |
| `docs/analysis/building-footprint.md` | تحليل مكتوب | — | — | — | # مقاس الأرض (footprint) لكل مبنى — من الكود، مش من الداتا |
| `docs/analysis/combat-formula.md` | تحليل مكتوب | — | — | — | # معادلة الضرر — من كود اللعبة نفسه (pcode) |
| `docs/analysis/combat-model.md` | تحليل مكتوب | — | — | — | # معادلات القتال: جدول الضرر ضد التدريع موجود — في عمود واحد |
| `docs/analysis/foreign-keys.md` | تحليل مكتوب | — | — | — | # خريطة المفاتيح الأجنبية (من الجداول نفسها، قيمة بقيمة) |
| `docs/analysis/game-tree.md` | تحليل مكتوب | — | — | — | # تحليل شجرة اللعبة من كود client.swf |
| `docs/analysis/heroes.md` | تحليل مكتوب | — | — | — | # الأبطال: الـ42 وحدة اللي مش في أي جدول جيش — فين بتظهر |
| `docs/analysis/id-links.md` | تحليل مكتوب | — | — | — | # ربط المعرّفات: `<id>` ↔ `type_id` (أصوات · صور · طلق) |
| `docs/analysis/language-search.md` | تحليل مكتوب | — | — | — | # البحث عن ملف/بناء اللغة العربية — الحصيلة (٢٠٢٦-١٢-١٧) |
| `docs/analysis/name-conflicts.md` | تحليل مكتوب | — | — | — | # تعارضات الأسماء (٢٠٢٦-١٢-١٧) |
| `docs/analysis/pve-map-source.md` | تحليل مكتوب | — | — | — | # مصدر بيانات الخريطة/التضاريس لمهام PvE |
| `docs/analysis/pve-structure.md` | تحليل مكتوب | — | — | — | # بنية PvE: المهمات ← مستويات الصعوبة ← قواعد الـNPC ← الجيش |
| `docs/analysis/reference-map.md` | تحليل مكتوب | — | — | — | # خريطة الريفيرنس: كل عنصر في فريم ٢٠١٢ ← مصدره في الداتا |
| `docs/analysis/table-consumers.md` | تحليل مكتوب | — | — | — | # مستهلك كل جدول: 43/43 جدول ليه كلاس في الـABC |
| `docs/analysis/tables-schema.md` | تحليل مكتوب | — | — | — | # جداول البيانات المضمّنة في client.swf |
| `docs/analysis/ui-panels.md` | تحليل مكتوب | — | — | — | # شجرة شاشات الواجهة من `dll.xml` |

---

## ٥) الأصول الأصلية — ٧ ملفات في `source/`
| الملف | نوعه | صفوف | أعمدة | مصدره | ملاحظة |
|---|---|---|---|---|---|
| `source/client.swf` | أصل أصلي | 12120873 | — | اللعبة الأصلية |  |
| `source/config.xml` | أصل أصلي | 38938 | — | اللعبة الأصلية |  |
| `source/config/BuildingRes.dat` | أصل أصلي | 27888 | — | اللعبة الأصلية |  |
| `source/dll.xml` | أصل أصلي | 398598 | — | اللعبة الأصلية |  |
| `source/lang/zh_CN_2026102901.txt` | أصل أصلي | 1113051 | — | اللعبة الأصلية |  |
| `source/maps/GuildBattleMap.swf` | أصل أصلي | 531914 | — | اللعبة الأصلية |  |
| `source/maps/PVEBattleMap.swf` | أصل أصلي | 64019 | — | اللعبة الأصلية |  |

**باقي الأصول (خارج `source/`):** `audio/sfx/` **٣٣٧ ملف** · `art/buildings/` **٢٠٤ ملف** · `art/units/` **٣٦ ملف** · `art/ui/` **١٧ ملف**.

---

## ٦) أرقام ثابتة في الداتا (متأكد منها، ومعاها أمرها في `numbers-ledger.md`)

| الرقم | إيه هو |
|---|---|
| **٦٦** | صفوف `buildingData` = **٥٥ مبنى حقيقي + ١١ احتياطي** |
| **٥** | صفوف اسمها حرفيًا `SPARE` في `buildingData` (8 · 12 · 15 · 16 · 18) |
| **٨** | صفوف اسمها فاضي في `buildingData` (32–39) — واللغة تسمّي 32 و35–39 `SPARE`، وتسمّي 33 `Long Range Strike` و34 `Repair Shop` |
| **١٨٨** | وحدات (`units-full.csv` · `units.csv` · `units_levels` كلهم متسقين) |
| **١٣٦** | وحدة ليها اسم في ملف اللغة |
| **١٤٨٤** | صف `units_levels` = **١٤٤ وحدة × ١٠ مستويات + ٤٤ وحدة × مستوى واحد** |
| **١٬٤٢٢** | صف `unit-dps-by-level` (الـ١٤٢ وحدة اللي ليها ضرر) |
| **٩٬٧٦٨** | مفتاح في ملف اللغة · **١٥** قسم · **١٠٬٤٢٨** سطر · **١٬١١٣٬٠٥١** بايت |
| **٤٠** | إطار/ثانية — من هيدر `source/client.swf` |
| **12** | أبراج في `buildingData` (من أصل 66) |
