# الأصل مقابل اللي مننا — كل ميزة وكل رقم في اللعبة

**«كل ميزة وكل رقم في اللعبة لازم يكون له مصدر. اللي مالهوش مصدر باج مش ميزة.»**

**العدد: 87 أصلي · 13 مش متأكدين · 16 من محمد · 10 مش في إيدينا · 36 مننا** (المجموع 187 صف).


> **`ORIGINAL`** = مقروء من ملف/كود اللعبة بسطر محدد · **`ORIGINAL-UNCONFIRMED`** = أصلي بس محتاج تأكيد · **`FROM_USER`** = من صاحب اللعبة نفسه بمصدره · **`NOT_AVAILABLE`** = **موجودة في اللعبة بس مش في إيدينا (سيرفر أو ٤٠٣) — مش «مش موجودة»** · **`UNKNOWN`** = **سؤال مفتوح مالوش إجابة في أي مصدر — مش هنخمّن** · **`CORRECTION`** = **رقم اتقال غلط واتفحص واتغيّر — بيفضل في الجدول كسجل، مش بيتشال** · **`NOT_IN_SOURCE`** = **الحاجة مش موجودة في اللعبة الأصلية من أساسها** · **`WITHDRAWN`** = **كان مسجّل واتلغى — بيفضل في الجدول عشان يبان إنه اتشال مش إنه اتنسى** · **`MOBILE-SOURCED`** = **مصدره نسخة موبايل، خارج نطاق الأصل بقرار محمد — بيفضل في الجدول لحد ما يتحقق من الأصل، وممنوع يستخدم في البناء** · **`LOCKED`** = **معرّف في داتانا ومقفول (locked) — مش مبني** · **`OPEN`** = **بند مفتوح محتاج شغل — مش مجهول ومش مقفول** · **`OUR_ASSUMPTION`** = **رقم شغّال من عندنا (تقريب/قياس) — مش قيمة أصلية** · **`OUR_ADDITION`** = إحنا ضفناه والسبب مكتوب.


> 🔒 **المرجع الوحيد للـledger: الملف ده.** الباني بيبعت صفوفه وأنا بضيفها. `origin-ledger.build.csv` نسخة داخلية عنده للـsync، مش مرجع. **الصفوف اللي فيها اسمين (`أ / ب`) = ميزة واحدة اتسمّت باسمين عندنا وعنده.**


> 📊 **الرقم الرسمي: 187 صف = 194 اسم ميزة = 194 ميزة.** الصفوف اللي فيها اسمين هي **ميزة واحدة اتسمّت مرتين، مش ميزتين** — فأي حد يعدّ 194 ميزة يبقى بيعدّ صح، وأي حد يقول «194 صف» يبقى غلط.


> 🔄 **المزامنة: كل الصفوف مختومة `synced_commit = 274ca95` · `synced_at = 2026-12-17T16:04:25Z`.** الكوميت ده هو **الأب** — يعني «الملف متزامن مع الكوميت اللي قبله». **الختم بيتولّد بالسكربت `scripts/stamp-ledger.py` قبل الكوميت، مش بيتكتب بالإيد** · `synced_at` دائمًا **UTC** بصيغة `Z`.


## ✅ أصلي — من اللعبة (87)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `ai_retarget_rate` | باحثة الهدف بتشتغل ١٠ هرتز لكل وحدة (_frame % 4) — وبدايتها عشوائية ٠→٣٩ | ?_-6XM?:7451 · 689–697 |
| `air_unit_cap` | حد الوحدات الجوية: 250 · 320 · 510 · 820 · 1300 · 1650 (يختلف عند مستوى 3: 510 بدل 640) — مش مستخدم في وضع الهجوم | data/swf-tables/RedWar_buildingData_zh_CN.tsv · الصف 14 (0-based) / 15 (1-based) · **العمود 26 (0-based) / 27 (1-based) = 空中单位上限(storageAir)** = الحد الأقصى للوحدات الجوية — حد عدد وحدات مش عدّاد إنزال · مش مستخدم في وضع الهجوم |
| `arena_army_table` | pvpNpcArenaArmy: ١٢٣٥ صف · ٥٥٥ id · نفس الـ١٨ عمود تعزيز | data/swf-tables-utf8/RedWar_pvpNpcArenaArmy_zh_CN.tsv |
| `armor_multiplier_qoq` | مضاعف الضرر حسب أرمر الهدف — دالة qoq(armorType) في Midic.as:17074: armor 1 → ×1 · armor 2 → ×2.5 · armor 3 → ×2.5 · أي نوع تاني (4 وأعلى، ومنها 5) → ×0.1 · بتتطبق كـ finalDamage * qoq(target.armorType) في ٧ مواضع · **الأنواع الموجودة فعلاً في armyData**: 1 (١٣ وحدة) · 2 (٢١) · 3 (١١٢) · 5 (٤٢) — النوع 4 مش مستخدم · **gotywa: مقفولة رسميًا كـ«موجودة ومش مقروءة»** — qoq هي المعتمدة، ومفيش أرقام مسجّلة من gotywa | client.swf · jadyzem/Midic.as:17074 (qoq) و١٣١٤٠/١٣١٥٤/١٣٢٠٨/١٣٥٨٣/١٣٥٩٤/١٣٧١٣ مواضع الاستخدام · توزيع الأنواع من data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv عمود 45 装甲类型(armorType) · **ناقص**: دالة gotywa(param1,param2) في Midic.as:17145 — جدول تاني بفئات 1/2/4 × نوع الأرمر، مش مقروء من الـdecompiler لسه (nested switch متلخبط) — ومش مسجّل هنا لحد ما يتقرأ |
| `armygrade_table` | 15 صف · ٣ أنواع (1/2/3) · ٥ درجات (1→5) · كارت + كمية + تكلفة نقل آمن + نسبة نجاح | data/swf-tables-utf8/RedWar_armyGrade_zh_CN.tsv |
| `attack_deploy_cap` | سقف التنزيل الأرضي: 250 · 320 · 640 · 820 · 1300 · 1650 — 250 عند مستوى 1 | data/swf-tables/RedWar_buildingData_zh_CN.tsv (gb18030) · الصف 14 (0-based) / 15 (1-based) = 指挥中心 · **العمود 25 (0-based) / 26 (1-based) = 地面可部署兵力(deployCap)** · الحجة النص الخام مش رقم العمود · building_data.json مشتق منه (INDEX.md:93) |
| `battle_duration_source` | مدة الهجوم: **مفيش أي رقم ثابت في الكلاينت** (لا 180 ولا غيره). اللي موجود: عدّاد `Mabineqa.vokyjovek` (int) بيتنقص **١ كل ثانية** (Mabineqa.as:261–269)، و`Mabineqa.wurewy` = قيمة البداية اللي منها بيتحسب المنقضي (Hyzup.as:1285 · Pyn.as:15727)، والـHUD بيعرضه بـ`GLOBAL.ToTime(...)` (UI_TOP_subLogicAttack.as:1758/1772). **قيمة البداية مش موجودة في أي كلاس مقروء** — كل اللي اتلقى تنقيص، و١٩٥ كلاس من ٤٤٣٦ مش متصدّرين (`/tmp/missing2.txt`). وفي تقرير المعركة وقت جاي من السيرفر: `param1.time` بالثواني عبر مفتاح `battleTime` (Segaki.as:3114 · language `"battleTime":"#v1#秒"`). ⇒ **١٨٠ ثانية مش من الأصل**؛ مصدرها محمد (رسالة 160775959). لازم تتكتب بمصدرها أو «غير موثّقة». | Mabineqa.as:261–269 · Hyzup.as:1285 · Pyn.as:15727 · UI_TOP_subLogicAttack.as:1750–1776 · Segaki.as:3114 · source/lang/zh_CN_2026102901.txt سطر 4170 ("battleTime") |
| `building_art_scale` | renderScale = tiles x 64 / alpha width | art/buildings/&lt;Folder&gt;/lv1/top.1.png alpha box |
| `building_cost_and_time` | level 1 row per building | data/derived/building_levels.csv; full table in data/building-costs.csv (569 rows, 51 buildings, to level 27) |
| `building_cost_and_time_all_24` | كل الـ٢٤ مبنى عندهم صفوف مستويات | data/building-costs.csv |
| `building_cost_fields` | تكلفة ووقت المبانى: عمود costs (عمود 14) = [{r1 (حديد), r2 (نفط), time (ثانية), re (شرط مبنى [type, count, level])}] لكل مستوى · وأعمدة منفصلة: upgradeCostR1 · upgradeCostR2 · upgradeTime · upgradeAcademyLevel · الوقت بالثواني صريح في عنوان العمود «time升级时间单位秒» | data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv · الصف 1 (0-based) عناوين · العمود 14 = costs · مثال: Building61 (陷阱制造厂) L1 = r1 5,000,000 · r2 5,000,000 · time 69,120 ثانية · re [[14,1,3]] |
| `building_count_caps` | سقوف الأعداد من عمود quantity (آخر قيمة = السقف عند أعلى مستوى للمركز): سور 17 = 40,50,60,70,80,80 (سقفه 80) · لغم خفيف 24 = 18 · فخ 55 = 9 · فخ توقف 62 = 12 · فخ انفجار 63 = 12 · باور بلانت 6 = 3 · مخازن 3,4 = 3 · مصنع حديد 1 ومضخة نفط 2 = 5 · ثكنات 29 = 1 · مصنع حرب 30 = 1 · مطار 13 = 1 · أكاديمية 26 = 1 · مركز القيادة 14 = 1 · دشمة 22 = 2 · ليزر 23 = 2 · تسلا 25 = 2 · ليزر تاور 53 = 4 · هاون 20 = 8 · برج مدفع 21 = 8 | data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv · الصف 1 (0-based) = العناوين · العمود 13 (1-based) = 指挥中心对应数量(quantity) · القيمة سلسلة مفصولة بفواصل، الفهرس = مستوى مركز القيادة · صفّين اسمهم War Room: 11 (6 قيم كلها 1) و42 (7 قيم: 0,0,1,1,1,1,1) — **اتحسم**: 42 = مركز أسلحة (武器中心) مش غرفة الحرب · الاسم الإنجليزي `War Room` متكرر في العمودين والحقيقة في عمود `注释` · غرفة الحرب = 11 (间谍卫星) وليها سبرايت في BuildingRes.dat، و42 مالوش سبرايت خالص · «مدفع فرنسي 1» مش متحقق منه لسه |
| `building_count_limit` | عمود 指挥中心对应数量(quantity) = حد عدد المباني · الفهرس بتاع تقدّم مركز القيادة مش مستوى المبنى | دليل: الحيطة 17 عندها 6 قيم 40·50·60·70·80·80 وmax_level = 4 · Bunker 0·1·1·2·2·2 · LaserTower 0·0·0·2·3·4 |
| `building_description` | shown untranslated | data/lang-buildings.csv building&lt;ID&gt;_description (66 rows) |
| `building_footprint` | round(rect px / 64) | data/building-footprint-code.csv rect (size is not authoritative) |
| `caji_resolved` | `Mec.caji` = **7** — مؤكد بمسح كامل: **كل الـ٤٤٣٦ كلاس ات exporter واتفحصوا، مفيش ولا `Set` ولا إسناد على `caji` في أي مكان**. الوحيد هو `new SecNum(7)` في الجيتر الكسول (`Mec.as:1346-1368`)، و٧ كلاسات بس بتقراه وكلها `Mec.caji.Get()` قراءة بس. **⇒ `Mec.caji.Get()/10 = 0.7` والقسمة حقيقية**: التحميل = int(reloadTime/0.7) فريم · **الـdps الحقيقي = ٠٫٧ × عمود `-dps`** المخبوز (العمود اتحسب بأداة بافتراض 40 فريم صافي، واللعبة بتشتغل بـ٠٫٧) · والحركة = speed × 4 × 0.7 = **speed × 2.8 بيكسل/فريم** | client.swf · مسح كل الـ٤٤٣٦ كلاس بعد تصديرهم (100%): صفر `caji.Set` وصفر إسناد · jadyzem/Mec.as:1346-1368 (new SecNum(7)) · الملفات اللي بتقرا caji (٧): jadyzem/Mec.as · jadyzem/Midic.as · lon/Building22.as · lon/Building53.as · lon/Building60.as · lon/Cif.as · lety/Pyt.as — كلها Get() بس · **ملاحظة**: ده معناه إن أي رقم في العمود المخبوز مش هو اللي اللعبة بتستخدمه — اللعبة أبطأ بـ٠٫٧ |
| `card_dps_formula` | dps = int((damage × clipSize × 40) ÷ (fireRate × clipSize + reloadTime)) — fireRate/reloadTime خام، صفر تحويل | ?-6uc?/?_-57K?.pcode:8341–8455 (clipSize :8352 · fireRate :8368 · reloadTime :8397 · المعادلة :8443–8455) · evidence/dps-formula-card-vs-engine.txt |
| `client_class_coverage` | ٤٤٣٦ كلاس · ٣١٨٣ مفكوك (٧١٫٨٪) · ١٢٥٣ ناقص — مفيش فيه منطق لعب | data/class-coverage.csv — باكدجات اللعب ١٠٠٪ ما عدا ?-6fk? و?-2ID? و?-5bq? |
| `clip_size_meaning` | clipSize = عدد الطلقات قبل إعادة التحميل (حجم المخزن)، مش مدة ولا ضرر | client.swf · jadyzem/Midic.as:1371 (this.zugunoce.Set(GetProperty("clipSize"))) · 12704: if(this._fired &lt; this.zugunoce.Get()) · 12600: this._fired += 1 بعد كل طلقة · 3339: تصفير _fired |
| `cost_ladder_ratio_1_2` | سلسلة تسعير بمعامل 1.2 على الموردين (حديد ونفط) عبر 3 مبانٍ متتالية: ثكنات 29 = 2100/840 → مصنع حرب 30 = 2520/1008 (×1.2) → مطار 13 = 3024/1210 (×1.2 تاني · 1008×1.2 = 1209.6 ≈ 1210) · المطار = الثكنات × 1.44 · والنسبة بتفضل شغالة على المستويات التانية كمان: L2 = 5800/2320 → 6960/2784 → 8352/3341 (2784×1.2 = 3340.8 ≈ 3341) · L3 = 16000/6400 → 19200/7680 → 23040/9216 (×1.2 بالظبط) · الوقت مش بيمشي على 1.2 | data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv · صفوف 29 و30 و13 · العمود 14 (1-based) = 升级相关:r1金属,r2石油,r3其他物品,time升级时间单位秒,re(costs) · **سلسلة على التلات مبانٍ دول بس، مش قانون عام**: Tech Center وArms Center الاتنين 20000/8000 بالظبط، وAcademy 12000/4800 — مفيش 1.2 بينهم |
| `defense_mode_rules / defence_control_lock` | لا تحريك وحدات · لا ترقية مبانى · لا إنتاج وحدات أثناء الدفاع · المعركة تخلص لو مركز القيادة اتدمّر | نص اللعبة: «ممنوع تحرّك وحدات، أو تطوّر مباني، أو تنتج وحدات» أثناء الدفاع — npcDefAdWindowDescContent (بند ٢) · alias عند الباني: defence_control_lock |
| `dps_formula_baked` | الـdps من الكود: damage × clipSize × 40 / (clipSize × fireRate + reloadTime) · الدورة = clipSize×fireRate + reloadTime فريم · مع clipSize=1 الطلقة نفسها بتاخد fireRate فريم فالدورة = reloadTime + fireRate · الضرر لكل مخزن = damage × clipSize · **الجدول المخبوز = armyData مفرود لكل مستوى**: قارنت ٢٣٢ زوج (id,lvl) على ٨ حقول — clipSize ٢٣٢/٢٣٢ · fireRate ٢٣٢/٢٣٢ · والباقي متطابق ما عدا وحدة واحدة (id 17) · فالمخبوز snapshot قديم من نفس المولّد مش مصدر مستقل | client.swf · jadyzem/Sokavimi.as — جدول DATA المخبوز فيه عمود `-dps` محسوب · تحقق: ٢٠٨ صف، ٢٠٨ مطابقة، صفر اختلاف · أمثلة: لواء النار 55×1×40/(1+2)=733.3→733 · الرشاش 10×40×40/(120+20)=114.3→114 · RPG 432×40/121=142.8→143 · مقارنة ٢٣٢ صف: clipSize وfireRate مطابقين ١٠٠٪ · الاستثناء الوحيد id=17: المخبوز UNIT_VEHICLE_LASERTANK (dmg 8 · hp 750 · rt 1) مقابل armyData 17 = 光棱坦克 Infernal Machine (dmg 800 · hp 9500 · rt 10) — توازن قديم |
| `drone_building_assignment / drone_targeting` | الطائرات بتختار أقرب مبنى: sortOn(dist) → [0] · ٤ هرتز | ?_-3Oi?:20587 · 20751–20945 · 22853–22863 · alias: drone_targeting |
| `dropzone_circle_modes` | دايرة الأرضية (`DROPZONE_CLIP` / كلاس `Livaki`) **مش عنصر مشهد ثابت ومش منطقة حماية** — هي **مؤشر بيتبع الماوس** بوضعين: (1) `pihyryfan = cahuheri = 1` = **وضع الإنزال**: نصف القطر = القيمة/4 بحد أقصى **200 بكسل** (`Mabineqa.doselun(_loc3_,1)` في Mabineqa.as:2978 بعد `int(_loc3_/4)` و`&lt; 200`)، ولو المكان ممنوع → `gotoAndStop(2)` + نص `can_not_place_units` = «该区域不能投放» (لا يمكن الإنزال في هذه المنطقة). (2) `pihyryfan = lalodaqu = 2` = **مدى الضربة بعيدة المدى**: `Mabineqa.doselun(LONGRANGESTRIKE.dyw[zuvapeq].attackRange, Livaki.lalodaqu)` (UI_TOP_subLogicAttack.as:1973 · Qoqevizil.as:287) و`_size = attackRange × 1.2` (`Livaki.giquw = 1.2`) ⇒ 180/270/360 بكسل للقيم 150/225/300. **الرسم إهليلج أيزومتري**: `lakitabu.width = _size; lakitabu.height = _size * 0.5` (Livaki.Update). **بيتبع الماوس كل فريم**: `x = MAP._GROUND.mouseX; y = MAP._GROUND.mouseY` (Livaki.lebohonel). **نسخة واحدة استاتيك** (`Mabineqa.vizapyv`) بتتعمل مرة واحدة وبتتحدّث بـ`Update`، و**`LONGRANGESTRIKE.Hide()` فاضية** ⇒ مفيش إخفاء صريح. **تصحيح**: `attackRange` اللي حجم دايرة الضربة منه **مش مدى دفاعات العدو** — هو مدى ذخيرة الضربة بعيدة المدى (`LONGRANGESTRIKE.dyw`: ١٠ ذخائر، damage 2500/5000…، attackRange 150/225/300). | Livaki.as (nonyqatup) السطور 16,43,58,88–113,200–235 · Mabineqa.as:895–915 (doselun) و2978 · LONGRANGESTRIKE.as:23,48–137 (dyw) · UI_TOP_subLogicAttack.as:1973 · Qoqevizil.as:287 · source/lang/zh_CN_2026102901.txt سطر 1557 (can_not_place_units) |
| `dropzone_single_static_object` | الحد واحد والسعة مختلفة: DROPZONE كائن استاتيك واحد للنظام كله — الأرضي والجوي والضربة البعيدة على نفس الكائن · الجوي مش بيتخطى الحد، الفرق في العدّاد | §_-1mW§ في ?_-3mG?/?_-00T?.pcode:61 · إنشاء ?-00T?:1242 · setproperty :1244 · Update :1253 ⇒ protection.ts (١٫٦ × صندوق السور) مش محتاج تغيير |
| `economy_columns_units` | أعمدة الاقتصاد: productionCostR1 = حديد (r1金属) · productionCostR2 = نفط (r2石油) — من عنوان عمود costs نفسه · **viewRange وattackRange وsplash = بيكسل** (بتتقارن بمسافة Jozed.jekek(x1,y1,x2,y2) على إحداثيات الخريطة المتصلة، والخريطة 4000×2320 بيكسل مفيهاش خلايا) · **productionTime = ثواني** — القيم 3600 (ساعة) · 1800 · 300، وبنفس عائلة وقت المبانى اللي عنوانه بيقول «单位秒» صريح | data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv: عنوان العمود 14 في buildingData = «升级相关:r1金属,r2石油,...time升级时间单位秒» (وحدة الوقت ثانية صريحة) · client.swf · jadyzem/Midic.as:1143 viewRange = SecNum(GetProperty(...)) · 8801 _loc2_ = Jozed.jekek(x,y,x2,y2) وبتقارن بـsplash مباشرة · **تحفظ**: productionTime للوحدات مش لاقي الكود اللي بيستهلكه (طابور الإنتاج مش في الكلاسات اللي صدّرتها) — الوحدة ثواني بالحجم وبعائلة المبانى، مش بإثبات من كود الوحدات |
| `enemy_army_composition` | pveArmyPosition = تشكيلة جيش العدو (٢٣٥٨ صف · ١٠٨١ id · ٧٢ نوع · level ١–١٠) — مفيش عمود إحداثيات | data/swf-tables-utf8/RedWar_pveArmyPosition_zh_CN.tsv |
| `enemy_stat_bonuses / wave_difficulty_columns` | ١٨ عمود تعزيز (pecatk … pecdmgdel) في pveArmyPosition وpvpNpcArenaArmy — صعوبة الموجات من هنا · ومولّد الموجات لسه مش بيقراها | الأعمدة ٧–٢٤ · alias: wave_difficulty_columns |
| `enemy_units_source` | وحدات العدو بتتبني من armyData (188 صف · 59 عمود) مش من sArmy — تغطية enemyId في sArmy ٢٧/٤٤ | تقاطع sArmy.type مع npcDefArmy.enemyId · الـ١٧ الناقصين: 39,40,41,63–72,74,76,77,78 |
| `engine_fire_rate_conversion` | إيقاع النار _frame % int(fireRate ÷ (7÷10)) == 0 · إعادة التلقيم int(reloadTime × 10÷7) | ?-2ID?/?_-6XM?.pcode:21487–21502 · :21358–21372 · :26099–26121 · evidence/dps-formula-card-vs-engine.txt |
| `engine_periodic_check` | الفحص الدوري للمحرك ٤ هرتز (_frame % 10) | ?_-3Oi?:22870–22874 |
| `fire_rate_meaning` | fireRate = الفاصل بالفريمات بين الطلقات جوّه المخزن (مش مضاعف ضرر) · نفس معامل 10/7: int(fireRate/0.7) فريم · fireRate = 1 ⇒ int(1/0.7) = 1 ⇒ _frame % 1 == 0 دايمًا ⇒ بتضرب كل فريم (أسرع معدل ممكن) | client.swf · jadyzem/Midic.as:12687: this._frame.Get() % int(this.locyq.Get() / (Mec.caji.Get() / 10)) · 1180/2310: this.locyq.Set(GetProperty("fireRate")) · الحلقة: طلقة → _fired++ → لو أقل من clipSize تفضل، ولما تخلص wofal بيتظبط بـreloadTime |
| `footprint_units_pixels` | `_footprint` = مستطيلات **بيكسل**، بتتضاف على إحداثيات المبنى البكسلية قبل تسجيلها: `Pededo.rygijoq(new Rectangle(fp.x + _mc.x, fp.y + _mc.y, fp.width, fp.height), ...)` — Pyn.as:7045 · وشبكة الإشغال **إيزومترية ووحدة الخانة = ١ بيكسل**: `Jozed.qukom(x,y) = Point(int(x*0.5 + y), int(y - x*0.5))` — riwe/Jozed.as:1618 | client.swf · jadyzem/Pyn.as:7045 · vyny/Pededo.as:193 (rygijoq) و951 (vajy → Jozed.qukom) · riwe/Jozed.as:1618 · **مفيش قسمة على 5 ولا 64 في المسار** |
| `group_camp_deploy_cap` | Group camp 46: deploy_cap 3000·4000·5000 وstorage_air 1500·2000·2800 · مركز القيادة 14 storage_air 250·320·510 | RedWar_buildingData_zh_CN.tsv الأعمدة 25 و26 لصفوف 46 و14 |
| `horizontal_flip` | none | 110 scaleX writes in 3122 pcode files, none negative |
| `isometric_k` | k = 0.55 (أيزومترك ٢:١) | تحقق مستقل: ميل خطوط شبكة البلاطات في zA_cGaxirAU @104s = 0.515 · 0.536 · 0.588 |
| `localization_source` | التعريب مصدره السيرفر مش الكلاينت: الكلاينت فيه **لغة واحدة بس** (`zh_CN`) — الـ٤٣ جدول في data/swf-tables-utf8 كلهم `_zh_CN`، وملف اللغة الوحيد source/lang/zh_CN_2026102901.txt · **الـSWF مفيهوش أي نص عربي حقيقي**: فحص الـ٢١ ميجا المفكوكة طلّع ١٥٤ «سلسلة» UTF-8 و٥١ UTF-16 كلها ضوضاء بايتات (زي ٺۯ · ڤٴ · گڗ) مش كلام · `Locales` بيحمّل ملف اللغة من الشبكة: URLLoader.load(new URLRequest(lang)) — Locales.as:267 · **الأسماء العربية في الريبو هي ترجمتنا**: data/unit-names.csv (١٣٧ صف) وdata/building-names.csv (٤٦) وعمودهم اسمه translation_ar_ours | client.swf (فحص بايتات UTF-8 وUTF-16 لكامل الملف المفكوك) · com/sincetimes/redwar/game/utils/Locales.as:267 · data/swf-tables-utf8 (٤٣ ملف، كلهم _zh_CN) · source/lang (ملف واحد zh_CN) · **النتيجة العملية**: نسخة ٢٠١٣ مش هتجيب أسماء عربية — المصدر إما باك لغة السيرفر أو صور اللعبة |
| `loot_mechanism` | الغنيمة **موجودة** لكن مفيش «نسبة غنيمة» ولا عمود loot/reward في أي جدول. الآلية: عمود 43 في buildingData اسمه `isResourceBuilding` (是否是可掠夺资源建筑 = مبنى موارد قابل للنهب) = 1 في ٦ مباني بس: 1 Metal Factory · 2 Oil Pump · 3 Metal Storage · 4 Oil Storage · 14 Command Center · 45 SlaveRoom. المبلغ المأخوذ = **الموارد المخزّنة في المبنى نفسه** (`_stored:SecNum` في Pyn.as:420/671) مش نسبة من مخزون الخصم الكلي ولا رقم ثابت لكل مبنى. فيه مُعدّلين في الكلاينت: (أ) `Pyn.as:11508` المبلغ × (1 − `GLOBAL.zetomega`/100) — وzetomega = SecNum مبدئيًا 0 (GLOBAL.as:667/1103، يحدده السيرفر) · (ب) `Pyn.as:11484` المبلغ المقيّد × `Fejyz.hozyko(BASE.bys)` — ودالة hozyko بترجع **1 دايمًا** (Fejyz.as:29، stub). الجمع **مش تلقائي عند التدمير**: وحدة بتمشي للأنقاض وتاخدها (`PickWorker` → بروتوكول `Quwybi.mekycybe` بـ X/Y، Pyn.as:11605 `Nizar.Increment("lootpicked",1)`). كمان `Building45` (SlaveRoom) بيضرب `bosimi`/`vapymopy` في (1 − zetomega/100) — Building45.as:775/782. | data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv (العمود 43، 1-based) · Pyn.as:420,444,594,596,671,11484,11508,11539,11553,11605 · GLOBAL.as:667,1103 · Fejyz.as:29 · Building45.as:775,782 |
| `map_dimensions` | مساحة اللعب ٤٠٠٠ × ٢٣٢٠ بكسل · متصلة · مركزها صفر (x −٢٠٠٠→+٢٠٠٠ · y −١١٦٠→+١١٦٠) | ?_-3pZ?/MAP.pcode:11497–11573 · pvebattlemap.jpg ٤٠٠٠×٢٠٠٠ · PVEBattleMap.swf scale 1.0 |
| `map_pixel_bounds_original` | حدود الخريطة في الأصل: صورة الخريطة ٤٠٠٠ × ٢٠٠٠ بكسل (new BitmapData(4000,2000) · MAP.as:918) ومتمركزة على ٠ (g.x = -4000*0.5 · g.y = -2000*0.5) · حدود اللعب من onMap2: نصف العرض = _GROUND.width*0.5 = 2000 · نصف الارتفاع = _GROUND.height*0.5 + 160 = 1160 · ⇒ x ∈ [−2000,+2000] وy ∈ [−1160,+1160] · **الـ2320 = مدى y (2000 + 320 إزاحة) مش مقاس صورة** | client.swf · vyny/MAP.as (نسخة بأسماء مُعاد تسميتها) سطر 918 و763 · onMap2 في MAP · **مقابل**: our_map_size = 2048×1024 بكسل = 32×32 خانة × (64×32) — ده تصميمنا إحنا مش الأصل · «3000×3000» مش موجودة في الكلاينت (لا MAP.as ولا config.xml ولا جداول الداتا) |
| `map_tiles` | مفيش تايلات ولا شبكة — الإحداثيات بكسل متصل | grep tile\|grid\|cellSize على MAP.pcode = صفر |
| `metal_factory_L1_rate` | from produce and cycle_time | data/building_data.json produce + cycle_time (x60x60 proven in the client) |
| `minedata_table` | ٦ مستويات · شروط ترقية + تكلفة صنع | data/swf-tables-utf8/RedWar_mineData_zh_CN.tsv |
| `mission_table_exists` | ١٣ جدول مهمات خارجي في config.xml — ولا واحد في الـ٤٣ المضمّنة | RedWar.pcode:5110–5114 TaskData.processData(config.taskData) · config.xml |
| `mordor_reinforcement_system` | تعزيزات مودور: كارت من متجر الأوسمة · ١٠٠٠ معنوية و٦٠ دقيقة للكارت · سقف ٩٩٬٠٠٠ · أقصى ٩٩ كارت · معسكر مودور مينفعش يتحتل · الدعم مش باين غير لصاحبه | countryNPC_desc (٧ بنود) · countryNPC_* = ١٥ مفتاح · q2_hint بيشاور على قاعدة فيلق مودور |
| `names_reference_order` | **ترتيب المرجع للأسماء: ملف التعريف (assets/config/language.txt · عمود ar) هو الأصل، والصورة/الفيديو بديل فقط لو الاسم مش موجود في الملف** · قاعدة من محمد عبر Main: «سيبك من السكرين شوت في المسميات. لو فيه حاجة في ملف التعريف مش موجودة وقتها ممكن ترجع للسكرين شوت، لكن الأصل هو ملف التعريف» · **الأسماء المقروءة من الفيديوهات متبقى ملاحظة إصدار بس، مش الاسم المعتمد** — «قاذف اللهب» هو الاسم مش «لواء النار» | assets/config/language.txt (٤٬٤٨٤ سطر · ١٧ لغة · عمود ar) · جدول الأسماء: data/official-names-ar.csv (١٥٨ اسم: ١٠٧ وحدة + ٥١ مبنى) · مقروء من الملف المرفق battle-alert-unit-building-names-c41d9eb3.csv |
| `names_source_rule` | قاعدة مصدر الأسماء: الاسم العربي يُعتمد **فقط** لو مقروء من صورة/فيديو للعبة الأصلية، ويتسجّل مع الفريم + الفيديو + التوقيت · **الترجمة من عندنا مرفوضة** · أي وحدة مالها اسم مقروء بتفضل **باسمها الخام** (زي UNIT_VEHICLE_ANTIAIR) مع علامة UNCONFIRMED · **اسم إنجليزي خام أصدق من عربي مختلق** · المصدر المعتمد للسجل: ui/confirmed-names.md (الاسم + الفريم + التوقيت + درجة التأكيد) و ground-names-2026-12-17.md | قاعدة من محمد عبر Main · 2026-12-17 · «اعمل اللي هي عاملاه بالظبط. لو انت مخالف فاحتكم للاصل» · المطبّق: ui/confirmed-names.md و data/unit-names.csv (عمود translation_ar_ours اتعلّم كترجمة منّا مش مصدر) · **الترجمة العربية في data/unit-names.csv (١٣٧ صف) مش مصدر معتمد** |
| `names_version_drift` | **ملاحظة إصدار فقط — الأسماء المعتمدة من ملف التعريف مش من هنا** · الأسماء المقروءة من فريمات الفيديو تختلف عن ملف التعريف في نسخة اللعبة: unit2 حامل بندقية (فيديو: مفيش) · unit3 مشاة البحرية (فيديو: «لواء الرشاشات») · unit6 قناص (فيديو: «قنص» — أقرب تطابق) · unit5 قاذف اللهب (فيديو: «لواء النار» ٢٠١٣ و«لاشع» ٢٠١٢) · unit9 طبيب (فيديو: «الدليل الحربي») · unit12 مركبة الدفاع الجوي (فيديو: «الهمر») · unit11 مركبة الصاروخ (فيديو: مفيش) · unit7 إرهابي (فيديو: مفيش) · unit10 مركبة مجنزرة خفيفة (فيديو: «جنزير خفيف» — نفس المعنى) · unit15 دبابة وحيد القرن (فيديو: «البلادن» = Paladin الاسم الإنجليزي) · **الاسم المعتمد في كل الحالات هو عمود ar في ملف التعريف** | ملف التعريب الرسمي: assets/config/language.txt · ٤٬٤٨٤ سطر · عمود ar · وصل عبر Main من تاسك تاني — **أنا مفتحتش الملفين بنفسي** (battle-alert-language-strings-ad39fe1.csv و battle-alert-unit-building-names-c41d9eb3.csv مش في الـdownloads بتاعي) · قراءات الفيديو: ui/confirmed-names.md و ground-names-2026-12-17.md (QMEvVDQvKE8 · S1H_wRb2pZU · 2ipgS69ms18) · **الخلاصة**: الملف الرسمي هو المرجع للأسماء؛ نسخة الفيديو أقدم/أحدث بتسمية مختلفة |
| `no_tile_grid_original` | الأصل مفيهوش خانات بلاط: صفر نتائج لـ`grid`/`tile`/`cellSize`/`cellW`/`cellH` في MAP.as، وصفر لـ180/90/108 في Pededo.as · الإحداثيات بيكسل متصل متمركز على ٠ · **الـ64×32 والـ«٥ وحدات» و«3000×3000» مش من الكلاينت** — الـ64×32 من تصميمنا (our_map_size) · الـ5 مرجّح إنها خطوة عيّنات في دالة تصادم عند البناء، مش مقاس خانة — **غير مؤكدة** | client.swf · vyny/MAP.as (grep grid\|tile\|cellSize → صفر) · vyny/Pededo.as (grep 180\|108\|90 → صفر) · **مفتوح**: دالة التصادم بتاعة البناء نفسها (اللي فيها 180×90 · 90×180 · 108×108 حسب تحليل البناء) مش لاقيها في الكلاسات المصدّرة |
| `npc_defense_req_level` | مستوى ١٢ مطلوب لفتح أي قاعدة دفاع — شرط البدء | data/swf-tables-utf8/RedWar_npcDefBase_zh_CN.tsv → عمود 最低等级(reqLevel) — ١٢ في ٨٣٥/٨٣٥ |
| `npc_faction_names` | ٦ أسماء: npc0 地狱犬 · npc1 铁血部落 · npc2 魔多军团 · npc3 黑寡妇 · npc4 游牧民族 · npc5 神圣十字军 | data/lang/zh_CN_2026102901.txt:530–535 (npc0_name…npc5_name) — متجاورة في بلوك واحد |
| `oil_pump_L1_rate` | from produce and cycle_time | data/building_data.json produce + cycle_time |
| `production_by_level` | scales with the level row | data/derived/building_levels.csv |
| `protection_circle` | ordercircle: مركز (Point) + قطر (DIAMETER) · بيرفض الوحدة لو dist &lt;= القطر÷٢ | ?-3Oi?:499 · :501 · :527 · :7280 setter · :7356–7362 · :25320–25347 |
| `protection_circle_diameter` | القطر = ١٫٦٠ × عرض مساحة اللعب — نسبة مش قيمة مطلقة | مقاس: ٤ نقاط على القوس البرتقالي MlUPZrKSN9E @100s · حل ٣ معادلات لـ٣ مجاهيل لكل k · k=0.55 (باقي +0.009) · المركز cx=195 cy=408 على فريم 885×502 |
| `protection_circle_radius_computed` | نصف القطر 486.4 = 1.6 × 608 ÷ 2 · عرض الصندوق 608 = (18−9 + 17−7) × 32 · صندوق الحافة 10×11 خلية · الحلقة 38 خلية والحيطان 38 | attack.ts:30–32 (608) · attack.ts:57 + protection.ts:18 (486.4) · RINGBOX 9..18 × 7..17 · تشغيل فعلي من الكود بعد الرجوع لـMath.round · الأرقام القديمة 576/460.8/36 مسجّلة كتاريخ |
| `region_city_data` | RegionCityData: ١٦ مدينة · ١١ عمود · ٣ دول (٧ سوفيت · ٧ حلفاء · ٢ حصون) | data/swf-tables-utf8/RedWar_RegionCityData_zh_CN.tsv — عدّيت countryId: 1→٧ · 2→٧ · 3→٢ |
| `reloadtime_unit` | وحدة reloadTime = فريمات · الصيغة اللي الكلاينت نفسه بيحسبها: dps = damage × clipSize × 40 / (clipSize × fireRate + reloadTime) — مطابقة ٢٠٨/٢٠٨ صف في عمود `-dps` المخبوز في الكود · ساعة اللعبة 40 فريم/ثانية من هيدر الـSWF · **اتحسم: caji = 7 مؤكد بمسح كل الـ4436 كلاس (مفيش Set) ⇒ القسمة على 0.7 حقيقية؛ العمود المخبوز محسوب على 40 فريم صافي فمش هو اللي اللعبة بتستخدمه** · تعارض قديم: كود الضرب بيقسم على (Mec.caji.Get()/10) وcaji افتراضيًا SecNum(7) ⇒ لو ده ساري يبقى زمن التحميل 1.43× والـdps 0.7× من العمود · الـSet بتاع caji مش موجود في jadyzem، وأرجّح إنه بيتحط 10 وقت التشغيل (القسمة على 1) | client.swf · jadyzem/Sokavimi.as: جدول DATA مخبوز جوّه الكود بعمود `-dps` · dpscheck على ٢٠٨ صف: صفر اختلاف · هيدر SWF: body offset 9 = 00 28 (8.8 fixed = 40.0 fps) وframe_count عند 11 · jadyzem/Midic.as:12601 (ومكرر 16894) = this.wofal = int(this.reloadTime() / (Mec.caji.Get() / 10)) * this.fyneju · jadyzem/Mec.as:1346-1368 = new SecNum(7) جيتر كسول من غير Set في الـ11 كلاس · jadyzem/Midic.as:157 fyneju = 1 افتراضيًا وبيترجع 1 بعد الاستخدام (12602) · 14270 فرع بيحطّه 2 مرة واحدة |
| `retreat_button` | زر انسحاب لكل نوع وحدة أثناء المعركة · يبعت رسالة سيرفر type=4 | ?_-5bB?.pcode:439 · 2864–2881 · ?-6XM?:35386 |
| `roster_unit_stats` | أرقام مستوى ٨ مطابقة لـarmyData — ١٧ من ١٧ | مقارنة أرشيفية — الفرق الوحيد حساب الـDPS (صف card_dps_formula) |
| `row_name_collision` | حادثة تسمية: خلط أسماء صفوف (Rifleman مقابل Heavy Gunner) أدى لظهور أرقام «متعارضة» في مراجعة الـdps · الأرقام كانت صح من الأول والتعارض كان في الاسم مش في الرقم · **القاعدة**: أي رقم بيتنشر لازم ياخد معاه اسم الصف الخام (زي UNIT_FOOT_SAW أو id=3) مش الاسم العربي — لأن الاسم العربي بيتكرر والترجمة بتخلط | حادثة 2026-12-17 · مقارنة jadyzem/Sokavimi.as مع RedWar_armyData_zh_CN.tsv: UNIT_FOOT_SAW = id 3 = 机枪兵/Ripper (clip 40 · fireRate 3 · reload 20 · damage 10 · dps 114) · الاتنين متطابقين — التعارض كان في تسمية الصف مش في القيمة |
| `sarmy_table` | 127 صف · 127 نوع (0→145) · 15 عمود · canEnterBarracks ٩٩=١ و٢٨=٠ · أعمدة علاج بترول/معدن | data/swf-tables-utf8/RedWar_sArmy_zh_CN.tsv — عدّيت الصفوف والأنواع والعمود الرابع |
| `screen_projection` | إسقاط الرسم الحقيقي: `Jozed.recubuwe(Point(X,Y), offset)` → **screenX = X − Y** · **screenY = (X + Y) × 0.5 − offset** · و`Jozed.vajy` و`Jozed.qukom` هما **العكس** (شاشة → عالم): X = sx×0.5 + sy · Y = sy − sx×0.5 · تحقق ٢:١: عالم x ∈ [−2000,2000] و y ∈ [−1000,1000] ⇒ screenX ∈ [−3000,3000] (٦٠٠٠) و screenY ∈ [−1500,1500] (٣٠٠٠) · **`qukom` مش إسقاط رسم** — بتتنادى في التصويب/الإشغال (Pededo.vajy · Building60:196 · Cif:3245 جوه FindTargets · Building22:2318) · الرسم بيتحط في `Pyn.as:3573–3574`: `_mc.x/_mc.y = recubuwe(new Point(X,Y), 0)` | client.swf · riwe/Jozed.as:1597 (recubuwe) · 1611 (vajy) · 1618 (qukom) · jadyzem/Pyn.as:3573-3574 · jadyzem/Pyn.as:1218 (_middle = _footprint[0].height * 0.5) · vyny/Pededo.as:951-953 · **offset** = إزاحة رأسية بالبيكسل (0 في نداء الرسم، _middle في مسار التصويب) |
| `second_to_frame_rule` | ثانية → فريم = int(v × 10÷7) — قاعدة عامة على المحرك كله | الثابت ٧: ?-3Oi?:1806 · :1859–1863 · الحقل :427 · نفس التحويل على _animSkip :9028–9038 · :9457–9467 |
| `speed_display_scale` | maxSpeed اللي بيتعرض = maxSpeed الخام ÷ 100 · أمثلة من الجدول المخبوز: 240→2.4 · 150→1.5 · 100→1.0 · 90→0.9 · 80→0.8 · يعني «دبابة ميجا 0.8» = 80 خام (الفرضية القديمة اتأكدت) | client.swf · jadyzem/Sokavimi.as (عمود maxSpeed) مقابل data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv عمود 12 最大速度(maxSpeed) · 36 زوج مطابق على النسبة ÷100 · صفر استثناء |
| `speed_units_per_tick` | حركة الوحدة = **بيكسل في الفريم**: الخطوة في الفريم = speed × 4 × (Mec.caji.Get()/10) = **speed × 2.8** (caji = 7) · وبالثانية = speed × 2.8 × 40 = **speed × 112 بيكسل/ثانية** · أمثلة: 0.9 → 2.52 px/frame → 100.8 px/s (يقطع 4000 بكسل في ~40ث) · **القيمة المستخدمة هي الصورة ÷١٠٠ (0.9) مش الخام (90)** — لأن 90 كانت تدّي 252 px/frame = 10080 px/s وتقطع الخريطة في 0.4ث وده مستحيل · **caji لو طلع 10 بدل 7**: السرعة تبقى speed × 160 px/s — النسبة بين الوحدات ثابتة في الحالتين | client.swf · jadyzem/Midic.as:2604 (cipyzuno · ونفس الصيغة في 6874 و6882) · 27457 (_speed = gejisuniw = GetProperty("maxSpeed")) · tick = 1 frame = 1/40s (هيدر SWF frame_rate = 40.0) · **مفتوح**: مكان القسمة على 100 مش ملاقيه (مش في Obj_unitData ولا في مسار GetProperty) — الترجيح إن الكلاينت بيقرا كونفيج جاهز فيه القيمة مقسومة |
| `start_layout` | 26 objects: 6 buildings + 20 walls | TUTORIAL.pcode:665 (coordinates) |
| `storage_cap_source` | سقف الأفراد بيحمله مبنيان بس: Command Center (٣١ قيمة ٢٥٠→٢٢٠٠) وGroup camp (١٥ قيمة ٣٠٠٠→٢٢٠٠٠) — Academy وBarracks عمودهما فاضي | buildingData عمود 25 (0-based) deployCap + not_enough_storage_msg1 وmarsBarracks_update_des |
| `strengths_category_order` | ترتيب فئات strengths (٤ قيم) — مؤكد من ثوابت مسمّاة في الكود: [0] = مشاة (HeroSkillInfoData.SKILL_TO_ARMY) · [1] = مركبات (SKILL_TO_TANK) · [2] = جو (SKILL_TO_AIR، بييجي من case 2/3 fall-through) · [3] = مبانى (SKILL_TO_BUILDING) · **و strengths بتخص مسار الانفجار بس، مش مسار الضرر العادي**: بتتقرا مرة واحدة في Midic.as:9300 جوه dozeg()، اللي بتتنادى من zohig() (نداءها في 23494 جوه فرع `if(unitData.suicide)`) تحت شرط `d &lt;= splash` · **صيغة ضرر الانفجار**: _loc5_ = int(Math.max(1, sqrt(score² × (1 − d/splash)))) ثم `_loc1_.Damage(_loc5_,true,this)` (8819–8822) · يعني strengths بتدخل في الانفجار كوزن للفئة، **ومش مضروبة في qoq** (qoq كلها جوه cesuqetu في ٧ مواضع) | client.swf · jadyzem/Midic.as:9048-9215 (سويتش تعيين _loc4_ بثوابت HeroSkillInfoData) · 9300 (this._unitData.strengths[_loc4_]) · 9308 (Zomu.zeb باف فوقها) · 8809 (نداء dozeg) · 8819-8822 (صيغة الانحدار + Damage) · 23483-23494 (فرع suicide → zohig) · **تنبيه**: strengths مش مصفوفة ضرر عامة — اللي بيستخدمها ضرر الانفجار بس |
| `target_choice` | first match in list order inside range x 1.2 | FindUintTargets, client ?_-2ID?/?_-3Oi?; locked by tests/target-order.test.ts |
| `tower_max_levels` | 7 MINE 1 · 20 Mortar 45 · 21 Gun Turret 45 · 22 Bunker 5 · 23 Laser Cannon 10 · 25 Tesla Coil 10 · 41 Yellow_Gnu 20 · 43 Mortar 1 · 44 Gun Turret 1 · 53 LaserTower 12 · 54 Mortar 20 · 60 French Cannon 12 · special: 28 Radio Tower 1 · 47 Tower of Pisa 12 | data/building_data.json عمود max_level (مفكوك من RedWar_buildingData_zh_CN.tsv) · كل صف نوعه tower + الاثنين special · سقف ٥ موجود فعلًا (Bunker 22) فملاحظة «مفيش برج سقفه ٥» كانت غلط |
| `tower_range_by_level` | مدى كل برج لكل مستوى — ١٨١ صف · ١١ مبنى بيضرب (Mortar Tower 20: ٣٥٠→٥٢٣ · Gun Turret 21: ٣٠٠→٣٩٠) | data/building-stats.csv (181 صف × 8 أعمدة) |
| `tower_range_is_radius` | مدى البرج نصف قطر من مركز المبنى مش من حرفه | ?_-1il?:5154–5200 — width = range×2 · height = range÷0.707 |
| `trap_factory_cost_ladder` | Trap Factory 61 (陷阱制造厂) — سلّم الترقية كامل: r1/r2 = 5,000,000 / 10,000,000 / 15,000,000 / 22,000,000 / 30,000,000 / 40,000,000 (الاتنين بنفس القيمة) · الوقت = 69,120 / 124,416 / 223,949 / 403,108 / 725,594 / 1,306,069 ثانية · يطلب مركز قيادة 3 ثم 4 ثم 5 ثم 6 · أعلى تكلفة مستوى أول في الجدول بفارق 16.7× عن التالي (45 SlaveRoom = 300,000) · السلّم متسق (~×1.8 كل مستوى) فمش خلية مزحوتة | data/swf-tables-utf8/RedWar_buildingData_zh_CN.tsv · صف id=61 · العمود 14 (1-based) = 升级相关:r1金属,r2石油,r3其他物品,time升级时间单位秒,re(costs) · مفيش 300,000 في أي عمود تاني في الصف ده — الـ300,000 بتاعة الصف 45 |
| `unit_cost_time_hp_damage` | per level | data/derived/units_levels.csv (1484 rows) |
| `unit_direction_count` | the measured count per sheet (24 of 26 sheets): AAGun/Interceptor 7, Sniper 9, the rest their cols | src/data/spec/unit-directions.json from the analyst's measured CSV (FFT per column); rows are frames and columns are directions (?_-7WD?:2404-2447) |
| `unit_facing_angle` | plain screen angle, no second 1.414214 / -45 | dyw already carries the 0.5 iso factor; double correction collapsed two directions (measured [7,1,2,3,3,5,6,7]) |
| `unit_facing_source` | the intended step, not a rendered delta | ?_-6XM?:5553-5582 (straight-line move toward the order) |
| `unit_fire_rate` | 40 Hz frame counters with overshoot carried | the client's own fire cycle |
| `unit_id_class_name_map` | خريطة الوحدات (id · اسم الكلاس في الكود · صيني armyData عمود 名字 · إنجليزي عمود 注释 · عربي رسمي): 2 UNIT_FOOT_RIFLE 步枪兵 Grunt = حامل بندقية · 3 UNIT_FOOT_SAW 机枪兵 Ripper = مشاة البحرية · 5 UNIT_FOOT_FLAME 喷火兵 Torch = قاذف اللهب · 6 UNIT_FOOT_SNIPER 狙击手 Ghost = قناص · 7 UNIT_FOOT_BOMBER 爆破兵 Boomer = إرهابي (language.txt صينيها 恐怖分子) · 9 UNIT_FOOT_MEDIC 医生 Doc = طبيب · 10 UNIT_VEHICLE_TANKDRONE 轻型履带车 Little Dog = مركبة مجنزرة خفيفة · 11 UNIT_VEHICLE_BUGGY 火箭越野车 Jack Rabbit = مركبة الصاروخ · 12 UNIT_VEHICLE_HUMVEE 防空车 Badger = مركبة الدفاع الجوي · 14 UNIT_VEHICLE_TANK1 灰熊坦克 Loki = دبابات الدب · 15 UNIT_VEHICLE_TANK2 犀牛坦克 Grendel = دبابة وحيد القرن · 16 UNIT_VEHICLE_TANK3 坦克杀手 Armadillo = قاتل الدبابة · **تصحيحات مهمة**: rhino = TANK2 (id 15) مش TANK3 · `UNIT_VEHICLE_ANTIAIR` = id 18 وصينيها «无效» وunit18_name فاضي ⇒ وحدة ملغية · `UNIT_VEHICLE_ROCKETBUGGY` مش في الجدول المخبوز، والوحدة المقابلة اسمها UNIT_VEHICLE_BUGGY (id 11) · **المطابقة بالرقم شغالة من 2 لـ29 بس** — فوق كده ٥١ من ٧٠ صف مش متطابقين (unit30 في language.txt = 精英步枪兵 مقابل armyData 30 = 基洛夫飞艇) | data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv (عمودا 名字 و注释) · data/official-names-ar.csv (language.txt عمود ar) · jadyzem/Sokavimi.as (اسم الكلاس ← id) · تحقق آلي: ٩ من ١٠ مطابقة بالصيني في النطاق 2..29 |
| `unit_move` | straight line to the target | ?_-6XM?:5553-5582 |
| `unit_range_speed` | per level | armyData columns 14 and 12 |
| `unit_targeting / unit_targeting_precision` | FindUintTargets مبتعملش ترتيب — أول تطابق بيفوز (توجيه خشن) | ?_-17q?:1521 · وطبقنا نفس التقسيم في sim/units.ts firstEnemyInRange · alias: unit_targeting_precision |
| `wall_segment_width` | سُمك البلوكة ١٨٪ من المبنى · والبلوكة بتاخد الـ٦٤ بكسل بتوع الخانة بالطول | مقاس من الفريم الأصلي _base2_half: الحيطة ~١٢ بكسل والمبنى اللي جنبها ~٦٧ بكسل (١٢÷٦٧ = ١٨٪) |
| `wave_count` | 80 | npcDefArmy_zh_CN.tsv: 291 rows, 80 distinct NPCs; maxWave = npcList.length in the client. Data in src/data/spec/npc-waves.json |
| `wave_defense_mode` | وضع الدفاع من الموجات مبني: state.wave + SPEC_WAVES 80 موجة + startBattle/endBattle + أبراج + عدّاد 0/80 — الناقص داتا مش بناء | الكود · الناقص: موجات 3 و4 و10 مفيش تكوين و5 و7 و8 أعدادهم مجهولة — docs/unknowns.md U-027 |
| `wave_schedule` | each NPC's groups appear at its own time column (10/15/20/24/28/30/32 s) | npcDefArmy_zh_CN.tsv time column |

## ⚠️ أصلي بس محتاج تأكيد (13)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `attack_mode_control` | الأوامر والبناء والتدريب مسموحين بره المعركة | وضع الهجوم حقيقي بس قواعده لسه متقرأتش |
| `barracks_rally` | [187,193] | TUTORIAL.pcode:665; read but not yet wired to spawn placement |
| `building_stats_table` | غير موثّق | data/building-stats.csv (181 rows) not yet compared against our figures |
| `camera_edge_scroll` | غير موثّق | no line in the client cited yet |
| `dropzone_shape_conflict` | الكود: مستطيلات (_size×1.5 بنسب 0.25/0.125/0.5 و0.15/0.15/0.3 · hit-test على Point) مقابل إهليلج واضح في ٥ فيديوهات | ?-3xl?:~640 · **مفتوح** — النموذج المستخدم هو الإهليلج |
| `npc_wave_data` | غير موثّق | npcDefArmy (291 rows, 80 NPCs) not yet used; armyType column missing from our TSV |
| `player_unit_capacity` | «سعة وحدات اللاعب 2334/2600» — الـ2600 هي القيمة الخامسة في سلسلة storage عندنا (500 · 640 · 1025 · 1640 · 2600 · 3200) | RedWar_buildingData_zh_CN.tsv صف 14 مركز القيادة عمود 地面人口上限(storage) · **مستوى اللاعب في السكرين شوت 36 وده مستوى حساب مش مستوى مركز القيادة — محتاج تأكيد مستوى المركز** |
| `protection_circle_scaling` | هل الدايرة ثابتة أم تكبر مع مستوى القاعدة | مفتوح — محمد يجيب |
| `target_filters` | alive, not self, opposing side | canTargetAir/canTargetLand columns are missing from our data |
| `unit_direction_count_unconfirmed` | Razorback 24, Tanya 52 | the measured signal is not clean for these two; cols used and marked unconfirmed |
| `unit_frame_index` | frame * cols + direction | ?_-7WD?:2404-2447 gives the formula, but frame names carry no order in the shipped PNGs (?_-7WD?:1252-1298), so the spatial index is the best available mapping |
| `wall_spacing` | 6 west / 4 corner / 7 south / 3 east | TUTORIAL.pcode:665 gives the line and the count, not each wall's position; spacing along each line is invented |
| `wave_unit_mapping` | enemyId → صف armyData · الأسماء من ملف اللغة | ١١ من ١٧ اسم إنجليزي في armyData مش مطابق لملف اللغة |

## 🗣️ من محمد نفسه — مش من ملف (16)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `attack_deploy_after_start` | الإنزال بيفضل شغال بعد «ابدأ الهجوم» · والدوسة جوّه الدايرة بعد الإخفاء بتنزّل على أقرب نقطة على الحافة | قرار محمد — نفس قاعدة الصفين deploy_during_battle وclamp_to_circle_edge (msg 160775959) · src/sim/attack.ts |
| `attack_protection_circle` | دائرة كبيرة حوالين قاعدة المدافع — ممنوع تحط أي وحدة مهاجمة جواها · إهليلج مقفول بدون تعبئة · خط 2px برتقالي · نصف القطر الرأسي = نص الأفقي (سحق أيزومتري) · بيختفي عند «ابدأ الهجوم» والحد بيفضل شغال | msg 160775959 · src/sim/protection.ts · docs/data-map-pending.md (مرفق 2026-12-17) |
| `auto_start_on_timeout` | لو اللاعب ما دوسش «ابدأ»، الهجوم بيبدأ لوحده أول ما العدّاد يخلص | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `base_protection_radius` | دائرة حماية للقاعدة — مفيش وحدة تتحط جواها | محمد · صوتية 13:41 (تليجرام 160597018) — مش متنفذة |
| `base_repair_timer / repair_starts_on_login` | الإصلاح بيبدأ أول ما أفتح اللعبة مش عند نهاية الهجوم · قاعدة سايبها ٣-٤ أيام مش بتتصين · الأثر: سقف الأفراد بيقل مش إنتاج متوقف | محمد · صوتية 13:35 · جروب 4294969794 · alias: repair_starts_on_login |
| `battle_duration` | مدة المعركة ٣٠٠ ثانية (٥ دقايق) | محمد · رسالة نصية 2026-12-17 13:35 · خاص `160530670` |
| `circle_hidden_after_start` | الدائرة بتختفي أول ما الهجوم يبدأ | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `clamp_to_circle_edge` | لو دوست جوه الدائرة بعد ما بقت مخفية، الوحدة بتتحط على أقرب نقطة على حافتها وبتضرب لوحدها | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `deploy_during_battle` | الوحدات اللي ما اتحطتش قبل البداية تقدر تنزّلها وسط المعركة | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `deployment_choice` | تشكيلة جاهزة أو اللاعب يختار ويحط لحد deployCap | محمد · صوتية 13:40 — مش متنفذة |
| `destroyed_base_effect` | سقف الأفراد بيقل أثناء الإصلاح — والثكنة مقفولة مفيش تدريب | كلام محمد (صوتية 13:34–13:36) + اتأكد من الداتا: السقف على Command Center (14) وGroup camp (46) بس |
| `drag_select_and_type_select` | تحديد بسحب مربع، أو دوس أيقونة نوع وحدة لتحديد كل وحدات النوع ده، وبعدين إسناد هدف | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `placement_phase_180s` | مرحلة تحطيم الوحدات ١٨٠ ثانية (٣ دقايق) قبل بداية الهجوم | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 |
| `primary_mode_attack` | الوضع الأساسي هجوم على قاعدة عدو (MATERIALPLUNDERING=16) مش دفاع من موجات | محمد · رسالة 2026-12-17 13:58 · تليجرام 160775959 (٨ خطوات للهجوم + «مش فاكر إن كان في موجات خالص») |
| `pvp_offline_rule / attack_while_offline` | وأنا فاتح اللعبة مفيش حد يقدر يهجم عليّ · لما أقفل ممكن حد يهجم | محمد · صوتية 13:35 · جروب 4294969794 · alias: attack_while_offline |
| `wall_entity_requirement` | السور كيان حقيقي: شكله بيتغير مع قوته · درعه بيتغير · قوته تابعة لدرعه ومستواه · قابل للتحريك والإزالة والتدمير | محمد — مسجل بس مش مبني · رسالة المنسّق 2026-12-17 14:44 (ملخص البناء: وضع الهجوم — مرحلة أولى) |

## 🚫 مش في إيدينا — مش في اللعبة (10)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `building_count_index_map` | الخريطة بين فهرس quantity ومستوى مركز القيادة | مسجّلة كده مش مخترعة |
| `bunker_combat_stats` | إحصائيات ضرب البنكر (22) مش موجودة في الداتا: صف المصدر فيه range وhp بس — مفيش damage ولا rate | RedWar_buildingData_zh_CN.tsv عمود 28 لصف البنكر · src/data/spec/tower-stats.json v2 |
| `enemy_base_layout` | تخطيط قاعدة العدو سيرفر — مفيش عمود إحداثيات في pveArmyPosition · وnpcDefArmy كله نقطة واحدة (−900,600) | pveArmyPosition ٢٤ عمود مفيش إحداثيات · npcDefArmy ٢٩١ صف بنفس النقطة |
| `mission_content` | محتوى المهمات مش في إيدينا — ١٣ ملف Task_*.dat كلهم ٤٠٣ من الـCDN · Wayback صفر صفوف | CDN 403 ×١٣ · Wayback CDX صفر — «مش في إيدينا» ≠ «مش في اللعبة» |
| `npc_faction_army_mapping` | مفيش ربط عددي بين الفصائل والجيوش | npcDefArmy ٧ أعمدة (id · npc · enemyId · count · x · y · time) مفيش نوع/فصيل · npc ids متواصلة ٢٠٠١→٢٠٨٠ (٨٠ قيمة) |
| `protection_circle_absolute_units` | مفيش تحويل لوحدات مطلقة — النسبة هي اللي بتنتقل | جدول المقاسات متناقض (size ضد rect لنفس المبنى) ⇒ التحويل يدخّل خطأ غير مقيس · مطابقة دايرة كاملة فشلت بانحراف ٨٣ بكسل على نصف قطر ٢٨٨ (فرق طريقة) |
| `protection_circle_value` | قيمة نصف قطر دائرة الحماية — مفحوصة على مستوى بايت الـABC مش تخمين | string _-0fB فهرسه ٤١٤٩ · ١٤ multiname · callprop* ب٣ باراميتر = صفر نتيجة · مصدرها السيرفر |
| `start_resources` | رصيد البداية مش في داتا العميل — بحثنا الـ٤٣ جدول كلهم عن أي عمود رصيد بداية: صفر · الرصيد كان على السيرفر | الـ٤٣ جدول اتفتشوا على 初始资源/startingResource/initResource — مفيش رصيد بداية · economy.json: حديد ١٠٠٠٠ · نفط ١٠٠٠٠ · ذهب ٥٠٠ موسومين DESIGNED · الطعام ١٢٠٠ هو القيمة الحالية ولسه مش موسوم DESIGNED ومحتاج قرار: تفضل ولا لأ · الـ1500 و800 كانوا قيمنا القديمة (docs/unknowns.md U-028) — حاجة تانية خالص |
| `uncovered_classes_1253` | ١٢٥٣ كلاس غير مفكوك من ٣١٢٢ ملف pcode — الجزء غير المتاح من client_class_coverage | data/class-coverage.csv (4436 كلاس · 3183 مفكوك) |
| `wall_level4_sprite` | السور: ٤ مستويات في الداتا و٣ سبرايتات عندنا — lv4 مش عندنا | data/derived/building_levels.csv مقابل assets |

## ❓ مش معروف — مش هنخمّن (5)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `air_deploy_cap` | سقف إنزال جوي — المصدر في إيدينا، والنقطة إن فيه احتمال لسه بيتجرّب: عدّادين GLOBAL._-4rG جوي وGLOBAL._-4KF أرضي · لو العدّاد الجوي بيتقارن بـstorage_air يبقى ده سقف الإنزال الجوي فعليًا | NOT_AVAILABLE مش صح هنا: معناها المصدر موجود بس مش عندنا — والمصدر عندنا وبنشوفه · العمود 26 = 空中单位上限(storageAir) · 24 = 地面人口上限(storage) (pop) · مفيش عمود 空中可部署兵力 · مستني رد البناء على العدّادين |
| `air_units_in_video` | الوحدات الجوية في الفيديو مش واضحة | ملخص الإقفال |
| `attack_start_moment` | لحظة «ابدأ الهجوم» — مالتقطتش في FYxAQQljiu8 | FYxAQQljiu8 |
| `hud_1300_1000_meaning` | معنى «1,300 / 1,000» في الهود | ملخص الإقفال |
| `param1_param2_unknown` | param1/param2 (٣٢ و١) في _-3xl — مش هنخمّن | ?-3xl? · ملخص الإقفال |

## 🔁 تصحيح — رقم اتفحص واتغير (15)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `correction_067_conversion` | معامل ٠٫٦٧ للتحويل ملغي — كان مبني على إن البرج = ١٠٠ والحقيقة ٦٤ | ملخص إقفال المحلل 2026-12-17 |
| `correction_4hg_145_mouse` | 4HgNPxPprqU عند ١٤٥٫٨١ ث — نتفي مش خطأ، بس توقيت الموس مش معروف | ملخص إقفال المحلل 2026-12-17 |
| `correction_green_frame_marker` | «الإطار الأخضر المخطط = تحديد وحدة» — غلط، علامة إنزال | ملخص إقفال المحلل 2026-12-17 |
| `correction_guff_frames_seek` | فريمات guFFwZYZ-Wc عند ١٠٠/١٤٠/١٨٠/٢٢٠ — خطأ قفز، الفيديو ٦٩٫٥٦١ ث بس | ملخص إقفال المحلل 2026-12-17 |
| `correction_protection_radius_1400` | القطر ١٤٠٠ → نصف القطر ٤٦٠٫٨ = 1.6 × 576 ÷ 2 · والـ576 = 18 × 32 مش ٩ خلايا × ٦٤ | protection.ts:14,18 · src/sim/attack.ts:51–57 · الـ١٤٠٠ كان رقم مؤقت مش مقاس · الـ٩ هي maxX−minX وعدد الخلايا 10 · رسالة المنسّق 2026-12-17 14:44 |
| `correction_resource_bar_500` | الـ٥٠٠ في شريط الموارد ذهب مش حديد — كنت كتبتها غلط | تصحيح من المنسّق 2026-12-17 · src/data/economy.json gold 500 |
| `correction_white_grid_112x52` | «الشبكة البيضا = عرض الخانة ١١٢×٥٢» — الرقم صح ومعناه غلط: مش شبكة بناء | ملخص إقفال المحلل 2026-12-17 |
| `correction_za_video_overlay` | zA_cGaxirAU عند ١٠٤ و١٢٠ ث «دايرة مدى» — غلط، ده overlay إنزال/بناء | ملخص إقفال المحلل 2026-12-17 |
| `correction_zw9_cheat_engine` | zw9vrULTQNI «كارت مدى» — غلط، ده فيديو Cheat Engine 6.2 | ملخص إقفال المحلل 2026-12-17 |
| `deploy_cap_two_columns` | اتقفل: 25 (0-based)/26 (1-based) = deployCap سقف تنزيل أرضي · 26 (0-based)/27 (1-based) = storageAir حد وحدات جوية · 24 (0-based)/25 (1-based) = storage سكان الأرض (pop) | صف العناوين في RedWar_buildingData_zh_CN.tsv — **الصف 1 (0-based) = 2 (1-based) هو صف العناوين، والصف 0 فيه أنواع الأعمدة مش الأسماء** · الحجة النص الخام · مفيش عمود اسمه 空中可部署兵力 |
| `flamer_350_480_resolved` | الـ350 والـ480 مش إحصائيات لواء النار — دول ضرر برج الهاون: damage مستوى 1 = 350 ومستوى 3 = 480 · يعني كان بيقارن ضرر برج بوحدة | data/building-stats.csv (Mortar Tower 20) · لواء النار atk 1266 · rng 140 من armyData · تصحيح المنسّق 2026-12-17 |
| `footprint_rounding` | محاولة انحراف اتشالت ورجعنا لقاعدة الأصل: Math.round عادي · الثكنات هي المبنى الوحيد اللي عنده footprintPx (١٦٠×١٦٠) ⇒ 160÷64 = 2٫5 → 3×3 · صفر انحراف | المصفاة كانت 3×3 رقم مكتوب بالإيد في economy.json مش من قاعدة التقريب؛ التصادم مع المصنع الحديدي نتيجة الرقم الغلط واتصلح بـ2×2 من الـart ١٠٠×١٢٨ · الست مبانى على مواضعها من TUTORIAL.pcode:665 · الحلقة بقت ٣٨ حيطة لأنها مشتقة · قرار المنسّق 2026-12-17 · src/data/config.ts:89–99 · الحلقة 38 خلية · عرض 608 · نصف قطر 486.4 · الست مواضع ما اتغيرتش |
| `oil_pump_3x3_was_ours` | الـ3×3 بتاع المصفاة كان رقم مكتوب بالإيد في economy.json مش ناتج تقريب · الـart 100×128 px ⇒ 2×2 · التصادم مع مصنع الحديد كان بسبب رقمنا الغلط | docs/data-map-pending.md · قياس على ملف الـart · المنسّق 14:45 |
| `tower_stats_coverage` | اتقفل: المنحنى الكامل لكل الـ11 برج مفكوك — 20:45 · 21:45 · 22:5 · 23:10 · 25:10 · 41:20 · 43:1 · 44:1 · 53:12 · 54:20 · 60:12 — عدد المستويات = max_level للكل · مقفول بتست tests/tower-stats.test.ts (68 تست ناجح) | src/data/spec/tower-stats.json v2 · العمود 28 (战斗相关(stats)_二期) للـdamage/rate/range/splash/speed + العمود 8 (hp) من RedWar_buildingData_zh_CN.tsv · كان 3 مستويات للبرجين 20 و21 بس |
| `wall_bbox_width_conflict` | الاستنتاج القديم 8×8 خلية → نصف قطر 409.6 غلط · الصح: صندوق الحافة 10×10 خلية وعرض الصندوق 576 = 18 × 32 | src/data/baseRing.ts:54–57 · :61–62 · src/sim/attack.ts:30–32 · الـ٩ هي maxX−minX مش عدد خلايا — عدد الخلايا 10 |

## 🆕 مش في الأصل من أساسه (0)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|

## 🗑️ اتشال — كان موجود واتلغى (1)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `sandbag_barricades` | أكياس الرمل اتشالت (17 Dec 14:37) — صف أكياس جوّه القاعدة بيتقري كسور تاني أضعف، والأصل مفيش حيطان جوّه قاعدة · buildYardDressing اتشالت · props المانيفست لسه متحمّلة ومش مستخدمة | محمد (صوتية) · المنسّق 14:37 · docs/data-map-pending.md (مرفق 2026-12-17) |

## 📵 مصدره نسخة موبايل — خارج النطاق (1)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `mobile_sourced_unit_identity` | هوية ٦ وحدات مصدرها لقطات متجر موبايل: مقاتلة الطير الجارح F-22 · مقاتلة النور F/A-18 · مقاتلة الصاعقة A-10 · مدفعية الجلعود · مدفعية الشيح · مدفعية العاصفة | docs/nidaa-units-tree-v7.csv:165-170 · docs/nidaa-units-tree-v7.json:1660-1710 · لقطات متجر com.babil.androidpanzer · ملف اللغة الأصلي 136 مفتاح unitN_name وفيه صفر ذكر لـF-22/F/A-18/A-10 ⇒ الأسماء دي مش من الأصل · سبرايتات الأصل موجودة (sheet_Raptor.png) · مش مستخدمة في داتا البناء: data/air-units.json مبني على units.csv من الـSWF |

## 🔒 معرّف ومقفول عندنا — مش مبني (1)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `bunker_state` | البنكر (22) معرّف في economy.json باسم دشمة رشاشات وله أرت · locked true · cost 0 · footprint 2×2 · maxLevel null ⇒ مقفول عندنا مش مبني | src/data/economy.json · سقف الأصل ٥ مستويات (tower_max_levels) ومش مسجّل عندنا · المنسّق 2026-12-17 |

## 🧮 رقم شغّال من عندنا — مش قيمة أصلية (1)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `protection_circle_ratio` | النسبة 1.6 مش من الكود — رقم شغّال مش قيمة أصلية · ordercircle فيه مركز وقطر Number والقطر من السيرفر | فريم واحد FYxAQQljiu8 @2s: قاعدة بالسور 775 px وقطر 1218 px → 1.57 → اتقرّب 1.6 |

## 🔓 بند مفتوح محتاج شغل (1)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `displayed_stats_multiplier` | أرقام الشاشة مش أرقام الداتا الخام: كارت دبابة ميجا حياة 17158 وضرر 4185 وأعلى رقم في الداتا لأقرب وحدة (Challenger مستوى 10) 6015 حياة و2578 ضرر ⇒ فيه مضاعف ترقية/رتبة فوق الداتا | سكرين شوت wf1.png (المصنع الحربي) · data/swf-tables-utf8/RedWar_armyData_zh_CN.tsv · **السرعة بس بتنطابق حرفيًا (0.8 على الشاشة = maxSpeed 80) فالمطابقة بالحياة أو الضرر هتغلط** |

## 🔧 مننا — إضافة (36)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `base_paving_box` | صندوق الرصف = حلقة الحيطة الأصلية (START_LAYOUT · ٢٨ خلية) مش صندوق المبانى · المضلع بيمشي في مراكز خلايا الحلقة | المنسّق 14:23 · src/render/scene.ts buildBasePaving · docs/data-map-pending.md (مرفق 2026-12-17) |
| `base_ring_margin_cells` | BASE_RING_MARGIN_CELLS = 2 · صندوق المباني 11..16 × 9..14 = 6×6 · RINGBOX 9..18 × 7..17 = 10×11 خلية · 38 خلية حافة = 38 حيطة (مطابق) | src/data/baseRing.ts:18 · :38 · tests/base-ring.test.ts · المحيط 2×10 + 2×11 − 4 = 38 · الـ36 كان على صندوق 10×10 قبل رجوع الثكنات 3×3 |
| `bottom_bar_height` | شريط أوامر ٦٨ بكسل · كروت البناء في بانل منفصل فوقه | شريط الأصل رفيع؛ إحنا فتحنا الكروت عند الطلب |
| `building_names_ar` | ١٣٤ اسم مبنى عربي | نفس السبب: مفيش ملف عربي في الأصل · الصيني محفوظ جنبه في نفس الـCSV |
| `defense_mode_unit_movement` | أي حركة وحدات داخل وضع الدفاع = OUR_ADDITION — اللعبة بتمنع الحركة أصلًا | نفس المفتاح — نص اللعبة: ممنوع تحريك الوحدات أثناء الدفاع |
| `deploy_inside_circle_rejected` | الدوس جوّه الدايرة = صفر وحدات + رسالة رفض · برّاها = وحدة واحدة والعدّاد 1/250 | تنفيذ لقاعدة attack_protection_circle (FROM_USER) · رسالة المنسّق 2026-12-17 14:44 (ملخص البناء: وضع الهجوم — مرحلة أولى) |
| `drones` | الطائرات مش متنفذة في البناء ده | ممر الطائرات وأصواته والوحدات نفسها مش موجودة |
| `enemy_base_layout_generated` | تخطيط قاعدة العدو اللي هنعمله — بديل عن تخطيط السيرفر غير المتاح | مفيش مصدر أصلي (enemy_base_layout = NOT_AVAILABLE) فالتخطيط ده اختيارنا |
| `faction_army_mapping_generated` | الربط بين الفصائل والجيوش بيتولّد عندنا | مفيش مصدر أصلي (npc_faction_army_mapping = NOT_AVAILABLE) |
| `food_from_warehouse` | 36/min | no food production row exists in the data |
| `hud_click_guard` | HUD clicks never reach the map | the bug was ours; the original has no HTML HUD |
| `offline_attack_simulation` | محاكاة الهجوم أثناء الغياب مش متنفذة | الأصل بيشغّلها على السيرفر فمش في أي ملف عميل |
| `oil_refinery_footprint` | مصفاة البترول 2×2 من الـart (OilPump/lv1/top.1.png ١٠٠×١٢٨ px ÷ 64 = 1٫56×2) — الـ3×3 كان رقم مكتوب بالإيد مش من قاعدة التقريب | src/data/economy.json footprintNote · المنسّق 14:31 · docs/data-map-pending.md (مرفق 2026-12-17) |
| `our_map_size` | خريطتنا ٢٠٤٨ × ١٠٢٤ بكسل = ٣٢×٣٢ خانة × (٦٤ عرض · ٣٢ ارتفاع) — ١٠٢٤ خانة | src/sim/constants.ts:7–12 (MAP_W=32 · MAP_H=32 · TILE_W=64 · TILE_H=32) — تصحيح: كان ١٥٣٦ (٢٤×٦٤) · المقارنة بالأصل ٤٠٠٠×٢٣٢٠: العرض ٥١٫٢٪ · الارتفاع ٤٤٫١٪ (أرقام بلا استنتاج) |
| `our_map_size_correction` | تصحيح our_map_size: ١٥٣٦ → ٢٠٤٨ عرضًا (و١٠٢٤ ارتفاعًا) | src/sim/constants.ts:7 MAP_W = 32 · :8 MAP_H = 32 · :11 TILE_W = 64 · :12 TILE_H = 32 ⇒ 32×64 = ٢٠٤٨ عرضًا و32×32 = ١٠٢٤ ارتفاعًا · الـ١٥٣٦ كان ٢٤×٦٤ ومحدش رجّعه بعد ما MAP_W اتظبط |
| `outside_base_buildings` | المبنى المعلّم outsideBase (برج الدفاع) بيتجاهل في قياس صندوق القاعدة فمش بيشد الحلقة ولا الرصف | المنسّق 14:37 · src/data/baseRing.ts · docs/data-map-pending.md (مرفق 2026-12-17) |
| `pathfinding` | A* on a 32x32 grid, only when the straight line is blocked | the original has no pathfinding; its collision behaviour is unreadable from the code |
| `placement_countdown_ui` | ١٨٠ ثانية تنزيل · الهجوم بيبدأ لوحده عند الصفر · الدوس جوّه الدايرة بيترفض برسالة | msg 160775959 · src/sim/attack.ts · docs/data-map-pending.md (مرفق 2026-12-17) |
| `protection_circle_render` | إهليلج مقفول بدون تعبئة · إطار 2px لونه #F08A1E | protection.ts · رسالة المنسّق 2026-12-17 14:44 (ملخص البناء: وضع الهجوم — مرحلة أولى) · مدمج في attack_protection_circle — سايبه عشان مفيش معلومة تختفي |
| `protection_circle_value_ours` | نصف القطر ٤٦٠٫٨ world px = 1.6 × 576 ÷ 2 — بيتحسب من عرض صندوق السور، مش رقم ثابت | البناء (وضع الهجوم مرحلة أولى) · protection.ts · النسبة ١٫٦ مقاسة (صف protection_circle_diameter) · عرض صندوق سورنا ٥٧٦ · كان ١٤٠٠ مؤقتًا واتغيّر |
| `start_balance` | 10,000 iron / 10,000 oil | the server held the opening balance |
| `start_layout_offset` | +13 cells on both axes | so every source coordinate lands positive on a 24x24 map |
| `storage_start` | 12,000 | the server held it |
| `team_hue` | TEAM_HUE_PLAYER = 215 · TEAM_HUE_ENEMY = 0 · دالة واحدة applyTeamHue · مطابقة المدى 262–320 بنفسجي و340–20 أحمر | رسالة المنسّق 2026-12-17 14:44 (ملخص البناء: وضع الهجوم — مرحلة أولى) |
| `temp_enemy_base` | TEMP_ENEMY_BASE مؤقت: نفس الستة مباني ونفس قاعدة الحلقة · مزاح ١١ خلية على X · مصفاة البترول ومصنع الصلب متبدلين · مرسوم بس مش محاكى · TODO يتشال لما مولّد قاعدة العدو الحقيقي ييجي | src/data/tempEnemyBase.ts · المنسّق 14:35 · docs/data-map-pending.md (مرفق 2026-12-17) |
| `ui_strings_ar` | ٢٠٦٤ نص واجهة عربي — المرجع data/lang-ui.csv (البناء بيقول ٢٠٦٥: فرق صف واحد مش محسوم) | ٤٣ جدول لغة كلهم zh_CN ومفيش ملف عربي · data/lang-ui.csv: ٢٠٦٤ صف × عمودين (key, zh) و**صفر خلية فيها حرف عربي** · الاسم الصيني الأصلي محفوظ جنب كل اسم |
| `unit_names_ar` | ٢٢٨ اسم وحدة عربي | نفس السبب: مفيش ملف عربي في الأصل · الصيني محفوظ جنبه في نفس الـCSV |
| `unit_scale` | ٠٫٧٥ بكسل شاشة لكل بكسل سبرايت · مفيش توحيد مقاس لكل وحدة | كل وحدة بترسم بمقاس سبرايتها؛ الكود القديم كان بيجبر كل السبرايتات على ٣٣ بكسل طول |
| `unit_speed_interpretation / unit_speed_scale` | maxSpeed بكسل/ثانية (÷64 لتايل/ث) — الكود بيضرب في ١ كل فريم على ٤٠ فريم فالرقم الخام ٤٠٠٠ بكسل/ث بيعدّي الخريطة في ثانية | evidence/move-call-sites-and-target-finder.txt · SecNum تشويش · _-33h كود ميت · الخريطة scale 1.0 · alias: unit_speed_scale |
| `wall_relocation` | الحيطة اللي خليتها الأصلية محجوزة بتتشال مش بتتنقل لأقرب خلية فاضية — ٣ حيطان كانوا بيقعوا على خلية واحدة بره القاعدة | المنسّق 14:23 · src/sim/state.ts · docs/data-map-pending.md (مرفق 2026-12-17) |
| `wall_render_scale` | ٠٫٦ من تايل واحد (~٣٨×٣٤ بكسل) | محمد 13:17: الحيطة مش متناسبة مع المبانى وطلب تصغيرها |
| `wall_step_width` | خطوة الحيطة = عرض المحتوى × scale × 0.75 = ١٤٫٧ بكسل | رسالة المنسّق 2026-12-17 14:44 (ملخص البناء: وضع الهجوم — مرحلة أولى) |
| `war_college_gate` | blocks unit level-up until built | the sourced role is a 6-strategy research tree, not a building |
| `wave_defence_deferred` | الدفاع من الموجات مؤجل — WAVE_COUNT=80 وnpc-waves.json مش هيتبني عليهم حاجة دلوقتي | قرار نطاق على أساس primary_mode_attack · §8.22 في DATA-MAP |
| `wave_gold` | 150 per cleared wave | no reward column read yet |
| `waves_demo_running` | اللي بيتلعب فعلًا: ٣ موجات ديمو · baseHp ١٠٠٠ · leakDamage ١٥٠ · hp العدو ١٢٬٠٠٠ · firstWaveDelay ١٠٠ · spawnEvery ٦٠ · betweenWaves ٢٠٠ — والعداد في الواجهة بيقرا ٨٠ من npcDefArmy | assets/main-BXxZx2Fu.js: علَم demoOnly مع حارس dr() بيرمي · شاشة النتيجة بتقول «الأرقام مؤقتة» · §٥١.١ |

---


**المصدر الخام:** `docs/origin-ledger.csv` (187 صف × ٦ أعمدة — آخرهم `synced_at` و`synced_commit`).
