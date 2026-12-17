# جرد سيرفر اللعبة الأصلية — 2026-12-17

نقطة البدء: `https://redwar-cdn.sincetimes.com/100616028/res/20120522/`
الاستكشاف مسارات عامة فقط، بلا تجاوز حماية وبلا تنفيذ كود من الملفات.
السيرفر Tencent COS؛ سرد الباكت ممنوع (AccessDenied)، لكن الملفات المعروفة المسار تُقرأ علنًا.

## ما وصلت له فعلًا

### 1. خريطة المسارات من config.xml
- `storageURL` هو نفس مسار البدء، ومنه: `sounds/` للأصوات، `handbook/`، `ActiveResource/`، `config/` للبيانات، `flash/`، `imageLoad/`.
- config.xml نسخة Qzone حديثة (Thor / qzoneuu / 2.1.8)؛ قائمتها مرجع بنية فقط، وأي رقم منها يحتاج تدقيق تاريخ قبل الاعتماد لنسخ فيسبوك 2012–2015.
- فحصت HEAD كل المسارات المذكورة في config.xml: **372/372 متاحة علنًا**، مجموعها 20,686,973 بايت. الجرد الكامل بمسار وحجم وتاريخ في `server-samples-2026-12-17/config-head.tsv`.
- أكبرها: `flash/RedWar_2026103001.swf` ‏12,120,873 بايت (هو client.swf نفسه)، `config/NPC_Active_2026052001.dat` ‏2,406,069، `flash/Fonts_zh_CN_2026102701.swf` ‏1,046,284، `config/Item_2026103001.dat` ‏772,008، `config/dll_2026103001.xml` ‏398,598.

### 2. أصوات أصلية (لم يذكرها Instinct)
كلها تحت `sounds/` ومتاحة علنًا:
| الملف | الحجم | Last-Modified |
|---|---|---|
| sounds/sounds_units.v13.swf | 2,552,616 | 2017-06-23 |
| sounds/sounds_music.v13.swf | 1,486,775 | 2017-06-23 |
| sounds/bgm_Map.swf | 1,438,235 | 2017-06-23 |
| sounds/sounds_ui.v13.swf | 612,373 | 2017-06-23 |
| sounds/bgm_PVP.swf | 588,051 | 2017-06-23 |
| sounds/sounds_attack.v13.swf | 101,917 | 2017-06-23 |
| sounds/bgm_GVG.swf / bgm_PVE.swf / sounds_tutorial.v13.swf | منزلة بالتوازي | — |
الاستخراج الموازي وثّق 341 صوتًا داخلها (وحدات 249، واجهة 40، هجوم 34، تعليمي 9، موسيقى 5، و4 مقاطع BGM) بمجموع مدة 784.6 ثانية.

### 3. جداول أرقام التوازن
- `config/Army.dat` ‏17,779 بايت (2017-06-23): جدول وحدات كامل 30 وحدة بأسماء إنجليزية (Drone إلى Comanche، منها Rhino وChallenger وMega Tank وCobra) وأعمدة بمفاتيح إنجليزية: storage, maxSpeed, maxHealth, attackRange, fireRate, reloadTime, damage, productionCostR1/R2, productionTime, upgradeTime, upgradeCostR1/R2, viewRange وغيرها، وقيم لكل مستوى نجمة. عينة منزلة للتحقق.
- `config/BuildingRes.dat` ‏27,888 بايت: تعريف كل مبنى ومستوى ومواضع top/damaged/destroyed.
- `config/BuildingValue_2013081301.dat` ‏143 بايت و`config/ResourceBase_2014102201.dat` ‏267 بايت: متاحان، عينات منزلة.
- `config/ArmyRes_2026101501.dat` ‏108,153 بايت: نسخة حديثة، مرجع بنية فقط.
- داخل client.swf نفسه 232 صف `UNIT_*` بأرقام مضمنة.

### 4. وحدات وواجهة وخرائط من client.swf
- استخرجت 352 مسارًا مذكورًا في ملف اللعبة: units ‏179، buildings ‏119، effects ‏38، imageLoad ‏10، وغيرها. القائمة في `server-samples-2026-12-17/client-paths.txt`.
- عينات متحقق منها 200: `units/sheets/Challenger.dead.png` ‏24,661، `units/portrait/Challenger_90.jpg` ‏15,991، `units/projectiles/projectile_bullet.v2.png` ‏2,779، `buildings/doo/building1v2.png` ‏20,977، `effects/particle_shellcase.v2.png` ‏4,303، `GVGIcons/GVGMap01.swf` ‏505,766، `buildingbuttons/3_1_s.jpg` ‏25,919، `imageLoad/large_ground.jpg` ‏681,847 (أرضية الخريطة، منزلة).
- `buildings/14_90.jpg` أعطى 404؛ صور المباني المرقمة ليست كلها على هذا المسار.

### 5. نصوص عربية
- لا نصوص عربية في client.swf (3 سلاسل مشوشة فقط) ولا في config/dll (صيني/إنجليزي). الأسماء العربية تبقى من شاشات نسخة فيسبوك فقط.

## ما تعذر
- سرد الباكت كله ممنوع؛ الوصول بالمسار المعروف فقط، فلا جرد شامل لكل ملف على السيرفر.
- `client.swf` و`dll.xml` و`config.xml` بأسمائها المجردة 404 على هذا المسار؛ أسماؤها المؤرخة في config/ وflash/.
- تاريخ أغلب الملفات 2017 (نقل للباكت) ونسخ config حديثة حتى 2026؛ إثبات مطابقة أي رقم لفيسبوك 2012–2015 يحتاج مقارنة بالفريمات قبل الاعتماد، والأصوات والمباني تحتاج نفس المطابقة.

## العينات
`server-samples-2026-12-17/`: Army.dat، BuildingRes.dat، BuildingValue، ResourceBase، صورة Challenger وبورتريهها، large_ground.jpg، وقائمتا config-head.tsv وclient-paths.txt.
