# تحليل شجرة اللعبة من كود client.swf

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `source/client.swf` (12,120,873 بايت · CWS/zlib · SWF v11) |
| ملفات مساندة | `source/config.xml` · `source/dll.xml` |
| الجداول المستخرجة | `data/swf-tables/RedWar_<name>_zh_CN.tsv` (43 ملف · نفس بايتات الـSWF: هيدر 4 بايت + GBK + tabs) |
| نسخة UTF-8 | `data/swf-tables-utf8/RedWar_<name>_zh_CN.tsv` (43 ملف · نفس المحتوى بترميز UTF-8) |
| المخرج | `docs/analysis/game-tree.md` |
| الأمر/السكربت | `docs/analysis/scripts/README.md` (FFDec: `-dumpAS3` و`-export binaryData` + Python لتحليل الـABC والجداول) |
| ملفات اتولدت من التحليل ده | `docs/analysis/classes-tree.txt` · `tables-schema.md` · `building-deps.txt` · `resource-list.txt` · `docs/column-mapping.md` · `docs/diff-vs-swf.md` · `docs/spare-rows.md` · `docs/defenses-sources.md` · `docs/server-tables.md` |

**المصدر:** `client.swf` (12,120,873 بايت · CWS/zlib · SWF v11 · 21,120,610 بايت بعد فك الضغط · 5,659 tag · إطار واحد fps=40).
**الملفات المساندة:** `dll.xml` (385 لوحة UI) · `config.xml` (app name="Thor" platform="[qzoneuu]" version="2.1.8").
**قاعدة العمل:** كل رقم/اسم تحت ده مأخوذ من الملف نفسه، والمسار مكتوب جنبه. أي حاجة مش مثبتة من الكود مكتوب عليها «مش واضح من الكود» وليه.

---

## 0) اللي الملفات بتقوله عن اللعبة نفسها (قبل أي شجرة)

| الحقيقة | الدليل |
|---|---|
| الاسم الداخلي للتطبيق **Thor**، نسخة **2.1.8**، منصّة `[qzoneuu]`، لغة `zh_CN` | `config.xml` → `<app name="Thor" platform="[qzoneuu]" version="2.1.8">` |
| خادم اللعبة/الخريطة `http://war.redalert.com/` | `config.xml` → `<url name="mapURL">` |
| الأصول والتخزين على CDN بمسار يحمل تاريخ 2012: `.../100616028/res/**20120522**/` | `config.xml` → `<url name="storageURL">` |
| الـAPI: `http://app100616028.qzone.qzoneapp.com/api/` | `config.xml` → `baseURL` / `apiURL` |
| الملف مبني بـFlex (mxmlc)، اسم الـABC `frame1`، تاريخ الميتاداتا 2026-10-30 (تاريخ إعادة بناء/تجميع، مش تاريخ اللعبة) | tag 82 `DoABC` → flags=0x1, name=`frame1`; tag 77 `Metadata` |
| الدفع مفعّل داخل اللعبة (`paymentEnabled=true`), و`rbtItemId=40010`, `repaircardId=10127` | `config.xml` → `params` |
| الفريم الرئيسي اسمه `com_sincetimes_redwar_game_RedWar` | tag 43 `FrameLabel` |

> يعني: «نداء الحرب/Red War 2012» = لعبة فلاش صينية على QZone باسم **Thor**، والعميل عندنا هو نسختها الكاملة. الاسم الإنجليزي اللي في الجداول `RedWar_*` هو اسم الحزمة نفسها.

---

## 1) شجرة الوحدات البرمجية (classes / packages)

**الطريقة:** الـABC داخل tag 82 `DoABC` (13,158,056 بايت) اتفكّك بالكامل، وقايمة الـclasses اتطلعت بترتيب تعريفها في الـABC (الفهرس = ترتيب الـscript في الـABC).

- **4,436 class** · **583 package**.
- أكبر الحزم: `com.sincetimes.redwar.game.comnunicate.protocol` = **960 class** (رسائل/بروتوكول الشبكة) · بلا package `(top)` = 548 · `com.sincetimes.redwar.game` = 48 · `com.sincetimes.redwar.game.utils` = 36 · `com.sincetimes.redwar.game.module.country.model` = 20 · `assets_fla` = 65 · `all_fla` = 21 · `as3reflect` = 16.
- **أكبر جزء من الشجرة مبهّم (obfuscated):** 100+ حزمة بأسماء على شكل `?_-n9?` (106 class)، `?_-6fk?` (82)، `?_-1y4?` (54)… ومعناها إن الأسماء الأصلية اتمسحت قبل النشر. أي «شجرة شاشات» مبنية على أسماء كلاسات هتلاقي نصها أسماء مش مفهومة، والاعتماد لازم يبقى على الجداول والـassets (البنود 2 و3).

**الشجرة النصية الكاملة (indented، 5,044 سطر، وفيها فهرس كل class):** `classes_tree.txt`.

**ترتيب التحميل — تصحيح مهم:** اللي عندنا هو **ترتيب التعريف في الـABC** (زي ما هو في `classes_tree.txt` بالأرقام). ترتيب التحميل وقت التشغيل بيدخل فيه `SymbolClass` و`DoABC` واحد بيتنفّذ مرة واحدة، فالفروق بين الاتنين **مش واضحة من الكود** من غير تفكيك bodies الـAS3.

**الشاشات (UI):** الشاشات مش كلاسات، الشاشات معرّفة في `dll.xml`: **385 `<panel>`**، كل لوحة فيها `id` + `view src` (اسم الـclip في الـSWF) + `<data>` (شروط ظهور/أزرار/وقت). أمثلة ids: `giveSend, vipGift, wishSend, activity, luckymoney, uiAchievement, PVERanking, task, activeCenter, wheel, pay, enlist, superVip, luckBox`.
وفي `client.swf` نفسه: tag 76 `SymbolClass` بيربط **700 رمز** بأسماء كلاسات (`ShopPanel_Clip`, `BagPanel_Clip`, `ChatBox_CLIP`, `MapRoomCell_CLIP`, `ACADEMYPOPUP_SELECTED_CLIP`, `BUILDINGBUTTON_CLIP`, …) — دي «شاشات» الـclips.

---

## 2) شجرة المباني/الوحدات/الدفاعات والاعتماد بينها

الاعتماد **مكتوب في الجدول نفسه** مش في الكود: عمود `costs` في `buildingData` عبارة عن JSON لكل ليفل، وفيه `re` = `[[buildingType, count, level], …]` = «عشان تبني ده لازم يبقى عندك المبنى رقم X بعدد N وليفل L». (المصدر: `RedWar_buildingData_zh_CN` · DefineBinaryData id=5193 · 66 صف · 46 عمود.)

**الجذر:** `id=14 Command Center` — أول ليفل تكلفته `r1=0, r2=0, time=10` و`re=[]` → المبنى الوحيد اللي بيتقدم مجانًا في أول اللعبة، وكل حاجة تقريبًا معلّقة عليه.

**شجرة الاعتماد (كل الأسهم من `re` للّيفل الأول):**

```
Command Center (14)  [مجاني، 10 ثانية، 31 ليفل]
├── Metal Factory (1)      r1=0   r2=425  60s   [12 ليفل]   menu order 2 · group 1
├── Oil Pump (2)           r1=425 r2=0    60s   [12 ليفل]   order 3 · group 1
├── Metal Storage (3)      250/250  60s  [37 ليفل]  order 4 · group 1
├── Oil Storage (4)        250/250  60s  [37 ليفل]  order 5 · group 1
├── Power Plant (6)        2000/3000 60s [16 ليفل]  order 1 · group 1
├── War Room (11)          2000/2000 900s  [1 ليفل]  group 2
├── Radio Tower (28)       1000/1000 300s  [1 ليفل]  group 2
├── Wall (17)              1000/800  1s    [4 ليفل]  order 6 · group 3
├── Gun Turret (21)        850/425   60s   [45 ليفل] order 1 · group 3   ← أول دفاع
├── Mortar Tower (20)      1000/800  60s   [45 ليفل] order 2 · group 3
├── Light Mine (24)        0/0       0s    [6 ليفل]  order 5 · group 3
├── Barracks (29)          2100/840  300s  [10 ليفل] order 1 · group 2   ← أول مبنى وحدات
├── Academy (26)           12000/4800 60s  [10 ليفل]
├── Tech Center (31)  ← Command Center lv **2** : 20000/8000 60s [10 ليفل]
├── Mine Factory (5)  ← Command Center lv **3** : 5000/5000 7200s [6 ليفل]
├── Go-Go Bar (19)    ← Command Center lv 3 : 25000/20000 43200s [4 ليفل]
├── War Factory (30)  ← Command Center lv2 **+ Tech Center lv1** : 2520/1008 60s [10 ليفل]
├── Airfield (13)     ← Command Center lv3 **+ Tech Center lv1** : 3024/1210 600s [10 ليفل]
├── Bunker (22)       ← Command Center lv3 **+ Barracks lv2** : 50000/45000 600s [5 ليفل]
├── Junkyard (9)      ← Command Center lv3 + War Factory lv1 : 250000/250000 18000s [1 ليفل]
├── Blueprints (10)   ← Command Center lv3 + War Factory lv2 : 250000/250000 18000s [1 ليفل]
├── Laser Cannon (23) ← Command Center lv **99** : 250000/187500 18000s [10 ليفل]
└── Tesla Coil (25)   ← Command Center lv **99** : 187500/250000 18000s [10 ليفل]
```

ملاحظات مقروءة من نفس الجدول:
- **Laser Cannon وTesla Coil مربوطين بـ`Command Center lv99`** — يعني مش قابلين للبناء في اللعبة العادية (قفل/محتوى مقفول)، مش «آخر مبنى».
- **8 صفوف `SPARE`** (`id` 8, 12, 15, 16, 18, و32–39 فاضية الاسم) — دي خانات محجوزة، مش مباني. أي شجرة بتعرضها = غلط.
- `group` = تاب قايمة البناء: **1** اقتصاد (Metal/Oil/Storage/Power)، **2** عسكري/خاص، **3** دفاع (Wall/Towers/Traps). و`order` = ترتيب الظهور جوه التاب.
- `size` = مساحة القاعدة (`100` للاقتصاد، `190` للـCommand Center، `120` للمصانع، `64` للأبراج، `50` للحيط/الألغام).
- **عدد الليفلات مش موحّد:** Command Center 31 · أبراج 45 · Metal Storage 37 · Metal Factory 12 · Power Plant 16 · حيط 4 · ألغام 6. أي افتراض «10 ليفلات لكل مبنى» غلط.
- `tutstage` (في تعليق الجدول: «مش واضح، شكلها متعلقة بالتوتوريال»): قيم 0/28/50/80/120/140/200 — مش تسلسل، شكلها حد/مرحلة. **مش واضح من الكود** بالظبط إزاي بتُستخدم لأن ده في bodies الـAS3.

**الوحدات** (`RedWar_armyData_zh_CN` · id=5189 · 188 صف · 59 عمود): السلسلة مكتوبة في عمود `requires` = نوع الوحدة اللي لازم تتفتح قبله:

```
Drone (type 0) → Worker (1) → Rifleman (2, group 1, storage 10)
→ Heavy Gunner (3) → Rocket Launcher (4) → Flamethrower (5)
→ Suicide Bomber (7) → Medic (9) → Tech (8) → Sniper (6)
→ Hercules (28) → Jackrabbit (10, group 2) → Rocket Buggy (11) → Humvee (12)
→ Razorback (13) → Rhino (14) → Paladin (15) → Challenger (16) → Mega Tank (21)
→ Wing Drones (22, group 3) → Copter Drones (23) → Cobra (24) → UH-60 Chopper (25) → Raptor (27) → Kirov Airship (30)
```
`group`: **1** مشاة · **2** مدرعات/أرضي · **3** طيران · **4/5** أبطال أرضي/جوي (حسب تعليق العمود نفسه).
**مش واضح من الكود:** علاقة الوحدة بالمبنى اللي بينتجها (Barracks/War Factory/Airfield) **مش** في `armyData` — الجدول فيه سلسلة الوحدات بس. ربط الوحدة بمبناها جوه الكود أو السيرفر.

**الدفاعات** موزّعة على 4 جداول مش جدول واحد:
| المبنى | الجدول | صفوف | ملاحظة |
|---|---|---|---|
| Gun Turret / Mortar Tower / Bunker / Laser Cannon / Tesla Coil / Wall | `buildingData` (type=`tower`/`wall`) | 45 ليفل للأبراج | ليفلاتها في نفس صف المبنى |
| Light Mine / Trap | `buildingData` (type=`trap`) + `mineData` | 6 ليفل | `mineData` = «简易地雷 … 反坦克雷» (6 ليفلات) |
| Standstill Trap | `ConstTrapData` | 6 ليفل | «简易静止陷阱 … 特级静止陷阱» |
| Blast Trap | `ExplodeTrapData` | 6 ليفل | «简易爆炸陷阱 … 特级爆炸陷阱» |

---

## 3) جداول البيانات

### 3-أ) الجداول المضمّنة في الـSWF نفسه (43 جدول) — **دي اللي كانت مفقودة**

كلها tags من نوع `DefineBinaryData` (id 5168–5212)، ومربوطة بالاسم عن طريق tag 76 `SymbolClass` بصيغة `com.sincetimes.redwar.game.RedWar_<name>_zh_CN`.
**الصيغة:** أول 4 بايت = `00 00 00 00`، بعدها سطر أنواع (`INT\tSTRING…`)، بعدها سطر أسماء الأعمدة بالصيني + المفتاح الإنجليزي بين قوسين `名字(name)`، بعدها البيانات. **الترميز GBK** وفواصل tabs.

| id | الجدول | صفوف | أعمدة |
|---|---|---|---|
| 5168 | `RedWar_equipmentData_zh_CN` | 144 | 29 |
| 5169 | `RedWar_weaponComponentGroup_zh_CN` | 24 | 11 |
| 5170 | `RedWar_admiralTrainUpgrade_zh_CN` | 51 | 6 |
| 5171 | `RedWar_buildingEnhance_zh_CN` | 9 | 10 |
| 5172 | `RedWar_pveArmyPosition_zh_CN` | 2358 | 24 |
| 5173 | `RedWar_npcDefBase_zh_CN` | 835 | 88 |
| 5174 | `RedWar_MilitarySoulLevelInfoData_zh_CN` | 160 | 11 |
| 5175 | `RedWar_buildingRemould_zh_CN` | 10 | 15 |
| 5176 | `RedWar_weaponComponentData_zh_CN` | 88 | 36 |
| 5177 | `RedWar_sArmy_zh_CN` | 127 | 15 |
| 5178 | `RedWar_fightPoint_zh_CN` | 22 | 3 |
| 5179 | `RedWar_HeroFusion_zh_CN` | 33 | 17 |
| 5180 | `RedWar_WCStrategyData_zh_CN` | 24 | 10 |
| 5181 | `RedWar_WCSkillData_zh_CN` | 18 | 8 |
| 5182 | `RedWar_bookData_zh_CN` | 35 | 16 |
| 5183 | `RedWar_buffData_zh_CN` | 8 | 7 |
| 5184 | `RedWar_officerRight_zh_CN` | 17 | 12 |
| 5185 | `RedWar_MilitarySoulSkillData_zh_CN` | 240 | 16 |
| 5186 | `RedWar_npcDefArmy_zh_CN` | 291 | 7 |
| 5187 | `RedWar_ConstTrapData_zh_CN` | 6 | 5 |
| 5188 | `RedWar_emblemData_zh_CN` | 135 | 29 |
| 5189 | `RedWar_armyData_zh_CN` | 188 | 59 |
| 5190 | `RedWar_heroSkillInfo_zh_CN` | 56 | 25 |
| 5191 | `RedWar_npcGroupCustom_zh_CN` | 30 | 20 |
| 5192 | `RedWar_pvpNpcArenaArmy_zh_CN` | 1235 | 24 |
| 5193 | `RedWar_buildingData_zh_CN` | 66 | 46 |
| 5194 | `RedWar_WeaponJammerData_zh_CN` | 105 | 17 |
| 5195 | `RedWar_MilitarySoulBaseData_zh_CN` | 2 | 15 |
| 5196 | `RedWar_ExplodeTrapData_zh_CN` | 6 | 5 |
| 5197 | `RedWar_mineData_zh_CN` | 6 | 5 |
| 5198 | `RedWar_armyGrade_zh_CN` | 15 | 13 |
| 5199 | `RedWar_heroData_zh_CN` | 42 | 42 |
| 5200 | `RedWar_guildTech_zh_CN` | 10 | 9 |
| 5201 | `RedWar_HeroBeyong_zh_CN` | 14 | 12 |
| 5202 | `RedWar_propertyUpgrade_zh_CN` | 20 | 15 |
| 5203 | `RedWar_skillInfo_zh_CN` | 217 | 21 |
| 5204 | `RedWar_GveBuffData_zh_CN` | 2 | 6 |
| 5205 | `RedWar_admiralBuffData_zh_CN` | 20 | 7 |
| 5206 | `RedWar_admiralData_zh_CN` | 133 | 29 |
| 5207 | `RedWar_RegionCityData_zh_CN` | 16 | 11 |
| 5209 | `RedWar_techData_zh_CN` | 940 | 18 |
| 5211 | `RedWar_MilitarySoulSkillLevleData_zh_CN` | 40 | 5 |
| 5212 | `RedWar_equipmentStrength_zh_CN` | 3 | 6 |

(5208 و5210 مش جداول بيانات: دول كود AS2 جوه `DefineBinaryData` باسمين مبهّمين.)

**أسماء الأعمدة الكاملة لكل جدول (43 جدول) في:** `tables_schema.md`.

**أهم الأعمدة اللي بتفرق في الشغل:**
- `buildingData`: `id, name, type, size, hp, costs, baseLv, quantity, capacity, cycleTime, produce, repairTime, tutstage, order, group, deployCap, storage, storageAir, damage, canRepair, canDisappear, isVipBuilding, goldlv`.
  - `hp` و`costs` و`quantity` **سلاسل مفصولة بفواصل، عنصر لكل ليفل** — مش صف لكل ليفل.
  - `costs` = JSON متداخل: `[{"r1":0,"r2":425,"time":60,"re":[[14,1,1]]}, …]` (`r1`=معدن، `r2`=بترول، `r3`=أيتم `[id,count]`، `time`=ثانية).
- `armyData`: `type, group, name, storage(سعة/سكان), requires, maxHealth, attackRange, damage, productionCostR1/R2, productionTime, upgradeCostR1/R2, upgradeAcademyLevel, canTargetAir, canTargetLand, armorType, splash, suicide, ai`.
- `armyGrade`: `type, grade, itemid, itemcount, successpercent, droppercent, addpercent, costCredit` (نظام «تطوير/تجاوز» الوحدات).
- `npcDefBase` (835×88) + `npcDefArmy` (291×7) + `pveArmyPosition` (2358×24) + `pvpNpcArenaArmy` (1235×24) = كل بيانات القواعد اللي بتحاربها (PvE/PvP NPC): تصميم القاعدة + جيشها + إحداثيات البداية + التوقيت.

### 3-ب) جداول/موديولات بتُطلب من السيرفر (مش في الـSWF)

`config.xml` → `<url name="resource">` فيه **165 مدخل** بصيغة `name:version`، وده سجل الموديولات/الجداول اللي العميل بيطلبها من `storageURL`.
**تصحيح:** فحص الأسماء واحد واحد لقى **صفر تقاطع** بين الـ165 والـ43 جدول المضمّنين — المجموعتين منفصلتين (43 محلي + 165 من الشبكة = 208 اسم). مفيش أي جدول من الـ165 جوه الـSWF.
قايمة الـ165 كاملة: **`resource_list.txt`**.

أمثلة (كلها من الشبكة، مش عندنا): `activeList:2026080401, admiral:2014090201, boss:2013040101, BossStage:2023033001, blackMarket:2024031201, bigRebate:2022120601, vip:2016112201, vipAward:2022102101, words:2013062501, xiangou:2016040502, youli:2013121703, …` (**165 مدخل**).
**مش واضح من الكود** شكل أي واحد منهم (XML؟ TSV؟) — العميل بيقراه وقت التشغيل من الشبكة، ومفيش نسخة منه في الـSWF.

**دليل من الـABC إن الكود بيستخدم الجداول بالاسم ده:** في constant pool الـABC (75,765 نص) موجودة النصوص `buildingData` · `_buildingData` · `armyData` · `_armyData` · `armyDataList` · `techData` · `skillInfo` · `buildingData_zh_CN` · `armyData_zh_CN` · `npcDefBase` · `npcDefArmy` · وأسماء الـ43 جدول بصيغة `RedWar_<name>_zh_CN`، ومعاها `getDefinitionByName` — يعني التحميل بيتم بالاسم من الـSymbolClass مش بمسار ملف.

---

## 4) تسلسل اللعب (من الجداول، مش تخمين)

| الخطوة | الدليل الرقمي |
|---|---|
| 1. **Command Center** هو أول مبنى وبيتقدّم مجانًا | `buildingData` id=14: `costs[0] = {r1:0, r2:0, time:10, re:[]}` — الوحيد بـ`re` فاضي وتكلفة صفر |
| 2. أول مبنيين بعد كده: **Metal Factory** و**Oil Pump** | id=1 و2، الاتنين `re=[[14,1,1]]`، 60 ثانية، `order` 2 و3 في group 1 |
| 3. بعدهم التخزين: **Metal Storage** و**Oil Storage** | id=3 و4، `re=[[14,1,1]]`، `order` 4 و5 |
| 4. **Barracks** = أول مبنى إنتاج وحدات | id=29 `production-land`، `re=[[14,1,1]]`، 2100 معدن/840 بترول، 300 ثانية، `order=1` في group 2 |
| 5. أول وحدة = **Rifleman** (type 2, group 1 مشاة, `storage`=10) — وقبلها Drone/Worker | `armyData`: `Drone(0)`, `Worker(1)`, `Rifleman(2, requires=0)` |
| 6. أول دفاع = **Gun Turret** | id=21 `tower`, `re=[[14,1,1]]`, 850/425, 60 ثانية, `order=1` في group 3, `tutstage=28` (أقل قيمة بين الدفاعات) |
| 7. بعده **Mortar Tower** (order 2, tutstage 200) ثم **Wall** (order 6) و**Light Mine** (order 5) | نفس الجدول |
| 8. أول مبنى بيتطلب Command Center ليفل 2 = **Tech Center**، وأول اللي بيتطلب ليفل 3 = **Mine Factory / Go-Go Bar** | `re=[[14,1,2]]` و`[[14,1,3]]` |

**اللي مش واضح من الكود:** إزاي اللعبة بتختار «أول مبنى يتحط في القاعدة» برمجيًا (الكود بيدّي Command Center مجانًا — ده واضح من `costs`؛ لكن ترتيب الظهور في التوتوريال نفسه جوه الـAS3 مش اتفكّك).

---

## 5) حاجات الكود بيقولها وتخالف اللي إحنا بنعمله (أهم بند)

1. **الجداول مش CSV ولا UTF-8.** الصيغة: 4 بايت صفر + سطر أنواع + **سطر أسماء أعمدة** + بيانات، بترميز **GBK** وفواصل **tabs**. لو استخرجنا الـCSV بافتراض إن أول سطر هو الهيدر، هنفقد سطر الأسماء الحقيقي (اللي فيه المفتاح الإنجليزي بين قوسين) وكل الأعمدة هتزح.
2. **الليفلات مش صفوف، الليفلات سلاسل جوه خلية.** `hp`, `costs`, `quantity` في `buildingData` = نص مفصول بفواصل/JSON متداخل لكل ليفل. جدول `building_levels.csv` بصيغة «صف لكل ليفل» هو **إعادة تمثيل من عندنا**، مش شكل اللعبة. لازم نتأكد إن التحويل بيحافظ على: عدد الليفلات الحقيقي (Command Center 31، الأبراج 45، الحيط 4)، و`re` بتاع كل ليفل مش أول ليفل بس.
3. **`defenses.csv` لازم يتجمّع من 4 جداول مش جدول.** `buildingData` (tower/wall/trap) + `mineData` + `ConstTrapData` + `ExplodeTrapData`. أي دفاع في الريميك مبني على جدول واحد = ناقص.
4. **الاعتماد بين المباني = ثلاثي `[type, count, level]` بأرقام أنواع، مش أسماء.** لو حولناها لأسماء في الـCSV، لازم نرجّعها لأرقام عند التنفيذ، وإلا `re` هتتكسر.
5. **8 صفوف `SPARE` وفاضية لازم تتشال** من أي شجرة أو قايمة بناء (ids 8, 12, 15, 16, 18, 32–39).
6. **Laser Cannon وTesla Coil مقفولين بـ`Command Center lv99`** — دول مش «مباني عادية»، ولو حطناهم في شجرة التقدّم الطبيعي هنغلط في التوازن.
7. **مفيش أي نص عربي في العميل.** كل الأسماء إنجليزي/صيني (`Metal Factory`, `Rifleman`, `简易地雷`). أي تعريب = شغل من عندنا، ولازم يتحسب كـ«مش من ملفات اللعبة» بالمبدأ الحاكم.
8. **الوحدات مش مربوطة بمبانيها في البيانات.** `armyData` فيه سلسلة وحدات بس (`requires` = نوع وحدة). لو الريميك بيفترض «Barracks = كل المشاة» من الجدول، ده افتراض من عندنا مش من الملف.
9. **سقف الليفلات والتكلفة بالبترول/المعدن بس في الليفل الأول.** `r3` (أيتم `[id,count]`) بيظهر في مباني متقدمة (مثال id=43 نسخة Mortar Tower: `r3:[10001,5]`، وid=41 `Yellow_Gnu` فيها `r5:300`) — لو الريميك بيحسب معدن+بترول بس، المباني دي هتبقى مجانية.
10. **العميل مربوط بمنصّة QZone والدفع** (`paymentEnabled=true`, `rbtItemId`, `repaircardId`, `mapURL=war.redalert.com`). أي «نسخة 2012 أمينة» لازم تحدد: بنعمل محاكاة للعميل بس، ولا للـAPI كمان؟ القرار ده مش في الكود.

---

## 6) حدود التحليل (بصراحة)

- **مثبت:** قايمة الـ4,436 class وترتيبها · 583 package · 43 جدول مضمّن بمحتواه وأعمدته · 385 لوحة UI في `dll.xml` · 165 جدول في `config.xml` · 700 رمز في `SymbolClass` · نصوص الـABC (75,765).
- **مش مثبت (ومحتاج دور تاني):** تفكيك bodies الـAS3 (كلاس بيقرأ أنهي جدول، ومنطق التوتوريال/البناء). محاولة التصدير الكاملة فشلت بـ`OutOfMemoryError` على بيئة 1GB، فاتصدّر 4 كلاسات بس ومحتوهم فاضي. الحل: تصدير على دفعات بحزم محددة (`-selectclass`) على جهاز برام أكتر، أو استخدام `-format script:pcode`.
- **مفيش مقارنة فعلية** بين الجداول دي والـCSVs اللي عندنا (`building_levels.csv` · `units.csv` · `units_levels.csv` · `defenses.csv`): الملفات دي مش موجودة في مساحة الشغل بتاعتي. الربط فوق **بالوظيفة** (`buildingData`↔`building_levels`, `armyData`↔`units`, `armyData` سلاسل الليفلات↔`units_levels`, `buildingData`+`mineData`+`ConstTrapData`+`ExplodeTrapData`↔`defenses`) — مطابقة الأعمدة الفعلية محتاجة الملفات.
