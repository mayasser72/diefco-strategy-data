# الأصل مقابل اللي مننا — كل ميزة وكل رقم في اللعبة

**«كل ميزة وكل رقم في اللعبة لازم يكون له مصدر. اللي مالهوش مصدر باج مش ميزة.»**

**العدد: 37 أصلي · 8 مش متأكدين · 3 من محمد · 3 مش في إيدينا · 13 مننا** (المجموع 64).


> **`ORIGINAL`** = مقروء من ملف/كود اللعبة بسطر محدد · **`ORIGINAL-UNCONFIRMED`** = أصلي بس محتاج تأكيد · **`FROM_USER`** = من صاحب اللعبة نفسه بمصدره · **`NOT_AVAILABLE`** = **موجودة في اللعبة بس مش في إيدينا (سيرفر أو ٤٠٣) — مش «مش موجودة»** · **`OUR_ADDITION`** = إحنا ضفناه والسبب مكتوب.


> 🔒 **المرجع الوحيد للـledger: الملف ده.** الباني بيبعت صفوفه وأنا بضيفها. `origin-ledger.build.csv` نسخة داخلية عنده للـsync، مش مرجع.


## ✅ أصلي — من اللعبة (37)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `ai_retarget_rate` | باحثة الهدف بتشتغل ١٠ هرتز لكل وحدة (_frame % 4) — وبدايتها عشوائية ٠→٣٩ | ?_-6XM?:7451 · 689–697 |
| `arena_army_table` | pvpNpcArenaArmy: ١٢٣٥ صف · ٥٥٥ id · نفس الـ١٨ عمود تعزيز | data/swf-tables-utf8/RedWar_pvpNpcArenaArmy_zh_CN.tsv |
| `building_art_scale` | renderScale = tiles x 64 / alpha width | art/buildings/&lt;Folder&gt;/lv1/top.1.png alpha box |
| `building_cost_and_time` | level 1 row per building | data/derived/building_levels.csv; full table in data/building-costs.csv (569 rows, 51 buildings, to level 27) |
| `building_description` | shown untranslated | data/lang-buildings.csv building&lt;ID&gt;_description (66 rows) |
| `building_footprint` | round(rect px / 64) | data/building-footprint-code.csv rect (size is not authoritative) |
| `client_class_coverage` | ٤٤٣٦ كلاس · ٣١٨٣ مفكوك (٧١٫٨٪) · ١٢٥٣ ناقص — مفيش فيه منطق لعب | data/class-coverage.csv — باكدجات اللعب ١٠٠٪ ما عدا ?-6fk? و?-2ID? و?-5bq? |
| `defense_mode_rules` | لا تحريك وحدات · لا ترقية مبانى · لا إنتاج وحدات أثناء الدفاع · المعركة تخلص لو مركز القيادة اتدمّر | data/lang/zh_CN_2026102901.txt → npcDefAdWindowDescContent (بند ٢) |
| `drone_building_assignment` | الطائرات بتختار أقرب مبنى: sortOn(dist) → [0] · ٤ هرتز | ?_-3Oi?:20587 · 20751–20945 · 22853–22863 |
| `enemy_army_composition` | pveArmyPosition = تشكيلة جيش العدو (٢٣٥٨ صف · ١٠٨١ id · ٧٢ نوع · level ١–١٠) — مفيش عمود إحداثيات | data/swf-tables-utf8/RedWar_pveArmyPosition_zh_CN.tsv |
| `enemy_stat_bonuses` | ١٨ عمود تعزيز (pecatk … pecdmgdel) في pveArmyPosition — صعوبة الموجات من هنا | نفس الملف — الأعمدة ٧–٢٤ |
| `engine_periodic_check` | الفحص الدوري للمحرك ٤ هرتز (_frame % 10) | ?_-3Oi?:22870–22874 |
| `horizontal_flip` | none | 110 scaleX writes in 3122 pcode files, none negative |
| `map_dimensions` | مساحة اللعب ٤٠٠٠ × ٢٣٢٠ بكسل · متصلة · مركزها صفر (x −٢٠٠٠→+٢٠٠٠ · y −١١٦٠→+١١٦٠) | ?_-3pZ?/MAP.pcode:11497–11573 · pvebattlemap.jpg ٤٠٠٠×٢٠٠٠ · PVEBattleMap.swf scale 1.0 |
| `map_tiles` | مفيش تايلات ولا شبكة — الإحداثيات بكسل متصل | grep tile\|grid\|cellSize على MAP.pcode = صفر |
| `metal_factory_L1_rate` | from produce and cycle_time | data/building_data.json produce + cycle_time (x60x60 proven in the client) |
| `mission_table_exists` | ١٣ جدول مهمات خارجي في config.xml — ولا واحد في الـ٤٣ المضمّنة | RedWar.pcode:5110–5114 TaskData.processData(config.taskData) · config.xml |
| `npc_defense_req_level` | مستوى ١٢ مطلوب لفتح أي قاعدة دفاع — شرط البدء | data/swf-tables-utf8/RedWar_npcDefBase_zh_CN.tsv → عمود 最低等级(reqLevel) — ١٢ في ٨٣٥/٨٣٥ |
| `oil_pump_L1_rate` | from produce and cycle_time | data/building_data.json produce + cycle_time |
| `production_by_level` | scales with the level row | data/derived/building_levels.csv |
| `protection_circle` | دائرة حماية القاعدة في العميل باسم ordercircle — الفحص والرفض في الكود، والقيمة من السيرفر | ?_-3Oi?:499 · 501 · 527 · 7356–7362 · 25320–25347 — نداءات _-0fB بـ٣ أرچومنت = صفر |
| `retreat_button` | زر انسحاب لكل نوع وحدة أثناء المعركة · يبعت رسالة سيرفر type=4 | ?_-5bB?.pcode:439 · 2864–2881 · ?-6XM?:35386 |
| `start_layout` | 26 objects: 6 buildings + 20 walls | TUTORIAL.pcode:665 (coordinates) |
| `storage_cap_source` | سقف الأفراد بيحمله مبنيان بس: Command Center (٣١ قيمة ٢٥٠→٢٢٠٠) وGroup camp (١٥ قيمة ٣٠٠٠→٢٢٠٠٠) — Academy وBarracks عمودهما فاضي | buildingData عمود 25 (0-based) deployCap + not_enough_storage_msg1 وmarsBarracks_update_des |
| `target_choice` | first match in list order inside range x 1.2 | FindUintTargets, client ?_-2ID?/?_-3Oi?; locked by tests/target-order.test.ts |
| `tower_range_by_level` | مدى كل برج لكل مستوى — ١٨١ صف · ١١ مبنى بيضرب (Mortar Tower 20: ٣٥٠→٥٢٣ · Gun Turret 21: ٣٠٠→٣٩٠) | data/building-stats.csv (181 صف × 8 أعمدة) |
| `tower_range_is_radius` | مدى البرج نصف قطر من مركز المبنى مش من حرفه | ?_-1il?:5154–5200 — width = range×2 · height = range÷0.707 |
| `unit_cost_time_hp_damage` | per level | data/derived/units_levels.csv (1484 rows) |
| `unit_direction_count` | the measured count per sheet (24 of 26 sheets): AAGun/Interceptor 7, Sniper 9, the rest their cols | src/data/spec/unit-directions.json from the analyst's measured CSV (FFT per column); rows are frames and columns are directions (?_-7WD?:2404-2447) |
| `unit_facing_angle` | plain screen angle, no second 1.414214 / -45 | dyw already carries the 0.5 iso factor; double correction collapsed two directions (measured [7,1,2,3,3,5,6,7]) |
| `unit_facing_source` | the intended step, not a rendered delta | ?_-6XM?:5553-5582 (straight-line move toward the order) |
| `unit_fire_rate` | 40 Hz frame counters with overshoot carried | the client's own fire cycle |
| `unit_move` | straight line to the target | ?_-6XM?:5553-5582 |
| `unit_range_speed` | per level | armyData columns 14 and 12 |
| `unit_targeting` | FindUintTargets مبتعملش ترتيب — أول تطابق بيفوز (توجيه خشن) | ?_-17q?:1521 |
| `wave_count` | 80 | npcDefArmy_zh_CN.tsv: 291 rows, 80 distinct NPCs; maxWave = npcList.length in the client. Data in src/data/spec/npc-waves.json |
| `wave_schedule` | each NPC's groups appear at its own time column (10/15/20/24/28/30/32 s) | npcDefArmy_zh_CN.tsv time column |

## ⚠️ أصلي بس مش متأكد (8)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `barracks_rally` | [187,193] | TUTORIAL.pcode:665; read but not yet wired to spawn placement |
| `building_stats_table` |  | data/building-stats.csv (181 rows) not yet compared against our figures |
| `camera_edge_scroll` |  | no line in the client cited yet |
| `npc_wave_data` |  | npcDefArmy (291 rows, 80 NPCs) not yet used; armyType column missing from our TSV |
| `target_filters` | alive, not self, opposing side | canTargetAir/canTargetLand columns are missing from our data |
| `unit_direction_count_unconfirmed` | Razorback 24, Tanya 52 | the measured signal is not clean for these two; cols used and marked unconfirmed |
| `unit_frame_index` | frame * cols + direction | ?_-7WD?:2404-2447 gives the formula, but frame names carry no order in the shipped PNGs (?_-7WD?:1252-1298), so the spatial index is the best available mapping |
| `wall_spacing` | 6 west / 4 corner / 7 south / 3 east | TUTORIAL.pcode:665 gives the line and the count, not each wall's position; spacing along each line is invented |

## 🗣️ من محمد نفسه — مش من ملف (3)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `base_repair_timer` | الإصلاح بيبدأ أول ما أفتح اللعبة مش عند نهاية الهجوم · قاعدة سايبها ٣-٤ أيام مش بتتصين · الأثر: سقف الأفراد بيقل مش إنتاج متوقف | محمد · صوتية 2026-12-17 13:35 · جروب 4294969794 · الأثر على السقف من deployCap (Command Center + Group camp) |
| `battle_duration` | مدة المعركة ٣٠٠ ثانية (٥ دقايق) | محمد · رسالة نصية 2026-12-17 13:35 · خاص `160530670` |
| `pvp_offline_rule` | وأنا فاتح اللعبة مفيش حد يقدر يهجم عليّ · لما أقفل ممكن حد يهجم | محمد · رسالة صوتية 2026-12-17 13:35 · جروب `4294969794` |

## 🚫 مش في إيدينا — مش في اللعبة (3)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `enemy_base_layout` | تخطيط قاعدة العدو سيرفر — مفيش عمود إحداثيات في pveArmyPosition · وnpcDefArmy كله نقطة واحدة (−900,600) | pveArmyPosition ٢٤ عمود مفيش إحداثيات · npcDefArmy ٢٩١ صف بنفس النقطة |
| `mission_content` | محتوى المهمات مش في إيدينا — ١٣ ملف Task_*.dat كلهم ٤٠٣ من الـCDN · Wayback صفر صفوف | CDN 403 ×١٣ · Wayback CDX صفر — «مش في إيدينا» ≠ «مش في اللعبة» |
| `protection_circle_value` | قيمة نصف قطر دائرة الحماية — مفحوصة على مستوى بايت الـABC مش تخمين | string _-0fB فهرسه ٤١٤٩ · ١٤ multiname · callprop* ب٣ باراميتر = صفر نتيجة · مصدرها السيرفر |

## 🔧 مننا — إضافة (13)

| الميزة | القيمة | المصدر / السبب |
|---|---|---|
| `defense_mode_unit_movement` | أي حركة وحدات داخل وضع الدفاع = OUR_ADDITION — اللعبة بتمنع الحركة أصلًا | نفس المفتاح — نص اللعبة: ممنوع تحريك الوحدات أثناء الدفاع |
| `enemy_base_layout_generated` | تخطيط قاعدة العدو اللي هنعمله — بديل عن تخطيط السيرفر غير المتاح | مفيش مصدر أصلي (enemy_base_layout = NOT_AVAILABLE) فالتخطيط ده اختيارنا |
| `food_from_warehouse` | 36/min | no food production row exists in the data |
| `hud_click_guard` | HUD clicks never reach the map | the bug was ours; the original has no HTML HUD |
| `our_map_size` | خريطتنا ٢٤×٢٤ تايل × ٦٤ = ١٥٣٦ بكسل — أصغر ٢٫٦× من الأصل في العرض | المقارنة مع map_dimensions — والسرعة اتصححت بالمعايرة بدل ما الخريطة تتكبّر |
| `pathfinding` | A* on a 32x32 grid, only when the straight line is blocked | the original has no pathfinding; its collision behaviour is unreadable from the code |
| `roster_unit_stats` | DPS الروستر محسوب من معادلة الكارت (بلا تحويل ×10/7) — الأرقام نفس أرقام armyData مستوى ٨ | docs/analysis/roster-vs-engine.md — ١٧/١٧ وحدة: damage/clip/hp متطابقة مع armyData L8 · الفرق في المعادلة |
| `start_balance` | 10,000 iron / 10,000 oil | the server held the opening balance |
| `start_layout_offset` | +13 cells on both axes | so every source coordinate lands positive on a 24x24 map |
| `storage_start` | 12,000 | the server held it |
| `unit_speed_interpretation` | السرعة في الكود = maxSpeed × 40 بكسل/ث (Move كل فريم · حارس ثابت) — وإحنا بنستخدم سرعة معايَرة بصريًا على خريطة ٢٤×٢٤ | evidence/move-call-sites-and-target-finder.txt — Move مكان واحد ?_-6XM?:8936 · الحارس local13 ثابت · ٤٠٠٠ بكسل/ث بتعبر خريطتنا ١٥٣٦ بكسل في ٠.٣٨ث |
| `war_college_gate` | blocks unit level-up until built | the sourced role is a 6-strategy research tree, not a building |
| `wave_gold` | 150 per cleared wave | no reward column read yet |

---

**المصدر الخام:** `docs/origin-ledger.csv` (64 صف × ٤ أعمدة).
