# الأبطال: الـ42 وحدة اللي مش في أي جدول جيش — فين بتظهر

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملفات الخام | `data/swf-tables/RedWar_heroData_zh_CN.tsv` · `RedWar_heroSkillInfo_zh_CN.tsv` · `RedWar_HeroBeyong_zh_CN.tsv` · `RedWar_HeroFusion_zh_CN.tsv` + نصوص الـABC |
| المخرج | `docs/analysis/heroes.md` |
| الأمر | `docs/analysis/scripts/README.md` §11 |
| ملفات اتولدت | — (تحليل فقط) |

## 1) مين هما

`armyData` فيهم **42 وحدة** بـ`group` 4 (أرضي) أو 5 (جوي). **`id` بتاعهم مطابق 100% لـ`id` في `heroData` (42/42)** — يعني الأبطال **وحدات في نفس جدول الوحدات**، مش جدول منفصل، ومفتاحهم واحد (`armyData.type` = `heroData.id`).

**الأسماء (من `heroData`):** `1100 撒旦之子` · `1101 威震天` · `1102 尤里X` · `1103 黑寡妇` · `1104 美国队长` · `1105 红骷髅` · `1106 雷神托尔` · `1107 暴风女` · `1108 毁灭博士` · `1109 大黄蜂` … (كل بطل ×3 نسخ بدرجات مختلفة).

## 2) `heroData` — 42 عمود، والأهم فيهم

| المجموعة | الأعمدة |
|---|---|
| هوية | `id` · `name` · `description` · `herotype` · `quality` · `enable` (**كل الـ42 = 1**) |
| صور | `url_small` (`100_small.jpg`) · `url_circle` (`100_circle.png`) · `url_big` (`100_big.jpg`) — **باسم مختصر مش الـid** |
| **تدريب** | `trainTime` · `trainCostR1` · `trainCostR2` · `trainExp` |
| مهارات | `skillId` · `skillId1` · `skillId2` → `skillInfo` (و`heroSkillInfo.id → skillInfo.id` **56/56 = 100%**) |
| نجوم | `star_limit` · `star_fight` · `base_fight` · `level_fight` · `exp_base` · `exp_extra` |
| حاجات/رسايل | `letterId` · `getlettercnt` · `needletter` · `itemid1/2/3` + `itemnum1/2/3` |
| شروط | `conditions` · `assist_power` · `Aura_width` · `transPer` |

## 3) فين بيظهروا في اللعب (من الكود، مش تخمين)

**65 كلاس** فيه `Hero` في الاسم، معظمهم في حزمة مبهمة اسمها `?_-5LT?` (وحدة الأبطال):

| الحزمة | الكلاسات |
|---|---|
| `?_-5LT?` (11) | `HeroUpgradeData` · `HeroTrainUpgradeData` · `HeroCoreGradeData` · `HeroLikeLvData` · `HeroLikeRankData` · `HeroCoreLevelData` · `HeroVisitData` · `HeroLikeItemData` · `HeroLetterData` · `HeroSkillInfoData` · `HeroCountData` |
| `?_-47i?` (2) | `HeroArenaActiveData` · `HeroPVPRankGiftData` |
| `?_-5Ef?` (3) | `DAT_HeroEquipment` · `DAT_HeroEquipmentPrint` · `DAT_HeroEquipmentSuitBuff` |
| `?_-lF?` (1) | **`PVECustomHeroReader`** — قارئ أبطال مخصص لـPvE |
| الحزمة الأساسية | `RedWar_heroData_zh_CN` (64) · `RedWar_heroSkillInfo_zh_CN` (131) · `RedWar_HeroBeyong_zh_CN` (61) · `RedWar_HeroFusion_zh_CN` (188) |

**870 نص** في الـABC فيه `hero`، منهم أصول: `heroCore/` · `heroSkillIcon/` · `hero/icon` · `pve/pvp_hero.jpg` · `ad/heroPVPpanel`، وثوابت: `HeroConstant` · `HeroBaseData` · `HeroOptData` · `HeroPFightData` · `HeroFusionData` · `CLIP_UserHeros`.

## 4) الخلاصة العملية للباني

1. **الأبطال مش أعداء** — مش موجودين في `npcDefArmy` ولا `pveArmyPosition` ولا `pvpNpcArenaArmy` ولا `sArmy`. الظهور الوحيد ليهم كأعداء محتمل هو `PVECustomHeroReader` + `npcGroupCustom` (مجموعات NPC مخصصة ببفات: `addAttack` · `addHP` · `addRange` · `addMoveSpeed` … 30 صف).
2. **تدريبهم من `heroData` مباشرة**: `trainTime` + `trainCostR1/R2` + `trainExp` — مفيش جدول وسيط.
3. **مهاراتهم في `skillInfo`** (عبر `skillId` · `skillId1` · `skillId2`) — و`heroSkillInfo.id` بيشاور على `skillInfo.id` بنسبة **100%**.
4. **`heroSkillInfo.heroId` فاضي تمامًا** — مفيش ربط مباشر بجدول مهارات الأبطال من ناحية البطل، فالربط بيتم من `heroData.skillId*`.

**نفي مهم:** `npcGroupCustom.npcID` (27 قيمة) **صفر تطابق** مع `npcDefBase` ومع `armyData.type` — مساحة أرقام تالتة منفصلة، و`groupID` فيها 3 قيم بس (7 · 8 · 9). **مش واضح من الكود** إيه اللي بيولّدها.
