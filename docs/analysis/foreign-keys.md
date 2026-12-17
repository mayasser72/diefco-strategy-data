# خريطة المفاتيح الأجنبية (من الجداول نفسها، قيمة بقيمة)

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملفات الخام | الـ43 جدول في `data/swf-tables/` |
| المخرج | `docs/analysis/foreign-keys.md` + `data/foreign-keys.csv` |
| الأمر | `docs/analysis/scripts/README.md` §10 |
| ملفات اتولدت | `data/foreign-keys.csv` (22 مفتاح مؤكد) |

**الطريقة:** استخراج كل قيم عمود، ثم اختبار **احتواء** (⊆) على مفاتيح الجداول التانية. مفتاح مؤكد = **احتواء 100%** + الاسم يدل على المعنى + الحجم منطقي. أي احتواء جزئي أو مساحة أرقام مختلفة اتسجل كـ«نفي».

## 1) المفاتيح المؤكدة (22)

| من | العمود | إلى | العمود | قيم | مطابقة | ملاحظة |
|---|---|---|---|---|---|---|
| `buildingData` | `costs[].re[0]` | `buildingData` | `id` | 548 | 100% | 548 حافة تبعية على 569 ليفل · 13 نوع هدف |
| `armyData` | `requires` | `armyData` | `type` | 30 | 100% | سلسلة تطور الوحدات |
| `heroData` | `id` | `armyData` | `type` | 42 | 100% | الأبطال وحدات في armyData |
| `sArmy` | `type` | `armyData` | `type` | 127 | 100% | الجيش الاستراتيجي |
| `armyGrade` | `type` | `armyData` | `type` | 3 | 100% | النجوم لأنواع 1 · 2 · 3 |
| `npcDefArmy` | `enemyId` | `armyData` | `type` | 44 | 100% | وحدات قواعد PvE |
| `pveArmyPosition` | `type` | `armyData` | `type` | 72 | 100% | تعديلات PvE |
| `pvpNpcArenaArmy` | `type` | `armyData` | `type` | 45 | 100% | وحدات ساحة PvP |
| `equipmentData` | `type` | `armyData` | `type` | 6 | 100% | فئة العدة |
| `equipmentData` | `toArmy` | `armyData` | `type` | 4 | 100% | مضاد مشاة |
| `equipmentData` | `toTank` | `armyData` | `type` | 4 | 100% | مضاد مدرعات |
| `equipmentData` | `toPlane` | `armyData` | `type` | 4 | 100% | مضاد طيران |
| `equipmentData` | `toBuilding` | `buildingData` | `id` | 4 | 100% | مضاد مباني |
| `npcDefArmy` | `npc` | `npcDefBase` | `npc (80 عمود) ` | 80 | 100% | قواعد PvE |
| `heroSkillInfo` | `id` | `skillInfo` | `id` | 56 | 100% | مهارات الأبطال = مهارات |
| `HeroBeyong` | `id` | `heroData` | `id` | 14 | 100% | تجاوز الأبطال |
| `admiralBuffData` | `id` | `admiralData` | `id` | 20 | 100% | بفات القادة |
| `WeaponJammerData` | `id` | `equipmentData` | `id` | 105 | 100% | عدة التشويش |
| `buildingEnhance` | `id` | `buildingData` | `id` | 9 | 100% | تعزيز المباني |
| `armyGrade` | `itemid` | `equipmentData` | `id` | 3 | 100% | أدوات الترقية |
| `bookData` | `id` | `equipmentData` | `id` | 35 | 100% | الكتب = عدة |
| `guildTech` | `id` | `techData` | `id` | 9 | 90% | 9 من 10 (واحد بـ0) |

**أهم 4 مفاتيح للباني:**

1. **`armyData.type` هو المفتاح المركزي للوحدات** — 9 جداول بتشاور عليه (heroData · sArmy · armyGrade · npcDefArmy · pveArmyPosition · pvpNpcArenaArmy · equipmentData ×4).

2. **`buildingData.id` هو مفتاح المباني** — `costs[].re` · `equipmentData.toBuilding` · `buildingEnhance.id`.

3. **`npcDefArmy.npc → npcDefBase`** بأعمدتها الـ80 (قواعد PvE).

4. **`heroData.id` = `armyData.type`** → الأبطال مش جدول منفصل، دول وحدات بنفس المفتاح.

## 2) نفي (مساحات أرقام منفصلة — متخلطهمش)

| العمود | جرّبت أوصله بـ | النتيجة |
|---|---|---|
| `pveArmyPosition.id` | `npcDefBase.id` | **0.5%** (5/1,081) → مساحة تانية (10001+) **مش** معرّف مهمة |
| `pvpNpcArenaArmy.id` | `npcDefBase.id` | **0.9%** (5/555) → نفس الحكاية |
| `pveArmyPosition.id` | `pvpNpcArenaArmy.id` | **27.8%** (300/1,081) → تداخل جزئي بس |
| `HeroFusion.id` | `heroData.id` | **0%** (33 قيمة 10001+) |
| `propertyUpgrade.id` | `buildingData.id` | **0%** (20 قيمة 10001+) |
| `buildingRemould.id` | `buildingData.id` | **0%** (10 قيم 2001+) |
| `npcGroupCustom.id` | `npcDefBase.id` | **0%** (30 قيمة 1+) |
| `techData.arg1` | `buildingData.id` / `armyData.type` | **25.4% / 43.8%** → **مش واضح** (مزيج) |
| `skillInfo.id` | `npcDefBase.id` | مساحة مستقلة (70001+) |

## 3) أعمدة فاضية تمامًا (مش مفاتيح ولا بيانات)

| الجدول | أعمدة فاضية |
|---|---|
| `equipmentData` | `fightPoint` · `privateAdmiralId` · `admiralEffectPer` |
| `skillInfo` | `bookIcon` · `addNum` |
| `heroData` | `description` |
| `heroSkillInfo` | `heroId` (العمود اللي كان المفروض يربط البطل بمهارته — فاضي!) |

**تصحيح لمعلومة سابقة:** كنت كتبت في `pve-structure.md` إن `pveArmyPosition.id` = معرّف المهمة. **ده غلط** — الاحتواء 0.5% بس، فالـ`id` ده مساحة تانية. اتصلح في الملف.

## 4) تسويات لأسئلة كانت مفتوحة

### أ) `npcGroupCustom.npcID` — مساحة أرقام رابعة (سيرفر)

| القياس | القيمة |
|---|---|
| صفوف | **30** |
| `npcID` فريدة | **27**، كلها في المدى **4009–4081** |
| `groupID` | **3 قيم بس: 7 · 8 · 9** |
| تطابق مع أي جدول في الـSWF | **صفر** (`heroData` · `armyData` · `skillInfo` · `equipmentData` · `bookData` · `emblemData` · `MilitarySoulSkillData`) |
| أعمدة | `id · groupID · npcID · description · level · battleValue · customOrder · addAttack · addHP · addRange · addMoveSpeed · addTurnSpeed · addPlaneHarm · addTankHarm · addRankerHarm · metal · oil · awardID · experience · npcIcon` |
| مدى البيانات | `level` 10–30 · `battleValue` 50,000–220,000 · الوصف: **军团散兵** (مشاة الفيلق) · **军团精英** (نخبة الفيلق) |

**الخلاصة:** دي **مجموعات NPC مخصصة لحرب الفيلق/الجيلد** (`军团` = فيلق) ببفات جاهزة. الـ`npcID` بيشاور على تعريف NPC في **جدول سيرفر** (مدى 4000) **مش موجود في العميل**. دليل من نصوص الـABC: `NPCGroupCustomData` · `NPCGroupActiveData` · `NPCGroupSetData` · `NPCGroupPanel` · `getNpcGroupActive` · `getNpcCustomDataById`.

### ب) إزاي البطل بيتربط بمهارته — `heroData.skillId` (مش `heroSkillInfo.heroId`)

| الربط | النتيجة |
|---|---|
| `heroData.skillId → skillInfo.id` | **42/42 = 100%** |
| `heroData.skillId1 → skillInfo.id` | **11/11 = 100%** |
| `heroData.skillId2 → skillInfo.id` | **3/3 = 100%** |
| `heroSkillInfo.heroId` | **فاضي في 57/57 صف** — عمود ميت |

**الخلاصة:** الربط بيتم **من ناحية البطل** (`heroData.skillId*`)، و`heroSkillInfo` جدول مهارات بلا مفتاح بطل. أي كود بيربط من `heroSkillInfo.heroId` هيلاقي فاضي.
