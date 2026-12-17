# ابدأ من هنا

**ده أول ملف يتفتح. الترتيب مقصود — من «فين الرقم» لحد «حالة كل حقيقة».**

> **المرجع الأول للنموذج (إزاي اللعبة شغالة وكل حقيقة من فين): `docs/DATA-MAP.md`.**
> **والمرجع للأرقام (كل رقم ومعاه أمره وتاريخه): `docs/analysis/numbers-ledger.md`.**

**السجل مقسوم لجزئين عشان كل جزء يتحقق منه بالكامل:** **`verification-log.md` = الأساسيات (١→٢٠) · `verification-log-npcdef.md` = الـNPC والنموذج (٢١→٤٤).** **السبب: ملف ٨٤ ألف بايت أكبر من إن أداة التحقق تقراه كله، وملف مش متحقق منه مش ملف.**

**بصمة `DATA-MAP.md` — أي نسخة جاية تتقارن بالأرقام دي:**

| السطور | البايت | sha256 | الكوميت |
|---|---|---|---|
| **405** | **54,206** | `596327221f0f3034530d1ce5aaa811fb7dfe00bf7c719f26a821a619f48855e0` | 405 سطر · §8.1–§8.21 · مالك الملف وكيل الداتا |

**لو السطور قلت أو الـsha256 اتغير من غير ما حد يقول — يبقى فيه حاجة اتشالت.**

**بصمة الملفين اللي نزلوا مع بعض (2026-12-17):**

| الملف | السطور | البايت | sha256 | ملاحظة |
|---|---|---|---|---|
| `docs/verification-log.md` | **311** | **27,475** | `8295cad78fe6d5007718d8ab17eef5fa01ff07c09c0de270014dd3bf4659eee2` | **الجزء ١ — الأقسام ١→٢٠:** الأساسيات والقواعد |
| `docs/verification-log-npcdef.md` | **883** | **89,241** | `c46578bfef0e788075cdbff7cf91ec4ea3875764927da29535378356ba3b075c` | **الجزء ٢ — الأقسام ٢١→٥١** (منها §٥١ تناقضات الجدول مع البناء) |
| `evidence/model-evidence.txt` | **305** | **22,199** | `2ba2abd9a9305cf8b3be099fde9861e0f77597cfff55d53ddbf6f2db510b3c5e` | ٥ مقاطع pcode خام — اتفحصوا واحد واحد في `verification-log.md` §٣٥ |
| `evidence/model-4b-count-tf.txt` | **105** | **2,797** | `38f1bdd33f235b2c90c81b9174762e0c00886d5c77f8c5ae016b483bbed58bc5` | سطور ١٤٤٠–١٥٣٠ كاملة — `count_tf`/`leftTime_tf` بـ`htmlText` + الـ`min` في `setlocal 6` |
| `evidence/model-constants.txt` | **154** | **9,090** | `784d04cbc6102b3239c13730a8e5228772e5de7686af82b7ab1988be95721efb` | ٨ أقسام ثوابت مسماة + سطر تعريف كل واحد — ٦٠/٦٠ ثابت وحدة متطابق مع `data/unit-type-ids-named.csv` |
| `evidence/model-4c-enclosing-method.txt` | **110** | **3,152** | `426d626ccab49da05bce0ee902913ce56ea36d6699f4d0b5bd784f4c5a75c968` | توقيع `_-4VJ` (local2=param2) + مسار الـ`min` لـ`best_tf` + `NPC_TOTAL_AMOUNT` |
| `evidence/model-6-panel-args-and-timer.txt` | **71** | **2,930** | `47f984cf3d1cf3f1bf557cf71e15164b8df63fd3369fa75e3b4fb24614f5b019` | `timer:int` · `count_tf = maxCount − _-3eG` · `leftTime_tf` = `param1:String` · `activityData` = `_-0gI` |
| `evidence/model-7-maxcount-and-locale.txt` | **53** | **2,343** | `e0509b93457ef0214436748da734718143ff722d82e67248add589d4e89a25a1` | `maxCount=3`/`reqLevel=12` ×٨٣٥ · مفيش تكلفة · 403 على ملف اللغة |
| `evidence/model-8-speed-and-damage.txt` | **140** | **3,727** | `946ef645e196747c2637317f1e72821e6206e06522fc4b03780e5e9189b9ab81` | معادلات السرعة والضرر والطلق + حساب DPS لوحدتين |
| `docs/analysis/combat-formula.md` | **204** | **12,864** | `6810adf6091b3aec701b02c916e1489388e7139dc3ac5f07ac8eca0b0e6698ce` | **معادلة الضرر + معادلتا الـDPS:** الكارت بلا تحويل · المحرك `int(x×10/7)` |
| `evidence/dps-formula-card-vs-engine.txt` | **188** | **6,038** | `76a116a26757158bca43fdfd99cb6e5267134fa5b6458fe64ba17a57684791b9` | **معادلتا الـDPS بالسطر:** الكارت بلا تحويل · المحرك `int(x×10/7)` · الفرق +٤٢٫٩٪ أصلي |
| `evidence/secnum-and-speed-factor.txt` | **520** | **14,177** | `ee1b3e7a4b743a95f839e114d88c57cf071da6cf486fd989094ffea82de13884` | نفي معامل السرعة: SecNum تشويش · `_-33h` كود ميت · الخريطة scale 1.0 |
| `evidence/move-call-sites-and-target-finder.txt` | **200** | **5,958** | `3b33ba0efb78530291ebfff3f23afed192dc4d8ebcf9b3104450f9738e6ddc45` | `Move()` مكان واحد · `_-4V0()` باحثة الهدف ١٠ هرتز · الحركة = maxSpeed×40 |
| `evidence/tick-driver-and-frame-rate.txt` | **258** | **8,351** | `7713983df7f9a1b33252c7a66b553ebeef35d23c2a1da70788adcd34439fe81d` | ١٢ مقطع: Tick · Move · TickFast · ENTER_FRAME · هيدر ٤٠ fps · stage ٩٥٠×٧٣٠ |
| `docs/analysis/map-dimensions.md` | **42** | **2,075** | `e48e2520e123717ffd1d26d8e90126b3d3ac60d44d8b2276d8b3b11133575b6b` | الخريطة: مفيش تايلات · ٤٠٠٠×٢٣٢٠ · ١٠٠ بكسل = مبنى |
| `docs/analysis/retreat-button.md` | **41** | **2,381** | `0dad3bd878328c3b65d57a633acf82b652d2b4323540cfec2afb98e4ec21722d` | `btn_retreat` (نوع وحدة · type=4) ≠ `npcDefActivePanelEndBtn` (إنهاء الوضع) |
| `evidence/map-dimensions-and-retreat-button.txt` | **265** | **8,177** | `d9562d2e820632ec3954397d0e74a9c9aabf6a631024bb5c3482d5cc2b525085` | مفيش تايلات · ٤٠٠٠×٢٣٢٠ · زر الانسحاب type=4 |
| `docs/analysis/missions-and-army-tables.md` | **90** | **5,209** | `24c59152d5825764bc14ba8a0bbfd4283bd0ea4d3a16c7b4e4aa5f70f1fd2f23` | المهمات (غير متاحة) + جداول جيش العدو |
| `evidence/drone-pass-4tp.txt` | **228** | **7,370** | `db9a31b51f3e8aedee57ecaed005f89729833e2017777dba4c706fe9bda9fc91` | `_-4TP()` توزيع الطائرات — أقرب مبنى · ٤ هرتز |
| `docs/analysis/protection-circle.md` | **79** | **4,432** | `a5330d19f1d8441954c07a73eaa80f95bcd728a6200e339066c0a10e7b7e67e8` | دائرة الحماية ordercircle + فحص بايت ABC |
| `evidence/protection-circle-and-tower-range.txt` | **142** | **5,300** | `9bc9f9f86931ab90290ff132fd9987c430592937646e4f1289b9a4ee7c364f0c` | ordercircle · مدى نصف قطر · مستويات |
| `evidence/activitydata-6ga-11z.txt` | **127** | **4,091** | `c3e669bd0e40b6060607a84d20e587730066c2c3c57d6ad174241df331255885` | `_-6Ga` أفضل نتيجة · `_-11Z` محاولات متبقية |
| `evidence/class-coverage-and-enemy-base.txt` | **61** | **4,674** | `7b9a7294eea1da95ea30e7e49e44790e618487473852d5c2bde1f02ded081182` | ٣١٨٣/٤٤٣٦ · قاعدة العدو نقطة واحدة |
| `data/lang/zh_CN_2026102901.txt` | **١٠٬١٣٤ مفتاح** | **1,113,051** | `078bfe85c84d6abdcd34aa9dbebd4abe204d9503d69f21f02382d23bc047f78f` | ملف اللغة الكامل من `redwar-cdn.sincetimes.com` — هو اللي حسم النموذج (§٤٤) |
| `docs/analysis/tick-and-time-scale.md` | **160** | **11,264** | `058e8a9fcc3ec0d82ea258fa1259371d08f21f71bd545e740c03c6085ab1683a` | محرّك الزمن: ٤٠ fps · Tick ٢٥ms · معدلات ٤٠/١٠/٤ |

| # | الملف | ليه |
|---|---|---|
| ١ | `docs/DATA-INDEX.md` | **فين أي رقم** — جدول واحد بيوصّلك للملف والعمود |
| ٢ | `docs/analysis/numbers-ledger.md` | **كل رقم اتقال وأمره** اللي طلّعه |
| ٣ | `docs/verification-log.md` | **حالة كل حقيقة:** متحقق · مستنتج · مفتوح · قرار |
| ٤ | **`docs/DATA-MAP.md`** | **المرجع الأول للنموذج** — خريطة الداتا كاملة + §8.13 تصحيح النموذج (٢٧١ سطر) |
| ٥ | `docs/analysis/tables-schema.md` | الـ٤٣ جدول الخام وأعمدتها كاملة |
| ٦ | `docs/analysis/combat-formula.md` | صيغة الضرر من كود اللعبة |
| ٧ | `docs/analysis/building-footprint.md` | مقاسات أرض المباني |
| ٨ | `docs/analysis/name-conflicts.md` | التعارضات وحكم كل واحد |
| ٩ | `docs/file-index.csv` | فهرس كل ملف في الريبو بحجمه ومصدره |
| ١٠ | `data/data-index.csv` | الفهرس الآلي (٥١٥ مدخل) + عمود `role` لدور كل نسخة |
| ١١ | `research/gameplay/units-star-curves.md` | كروت اللعبة من الشاشة — **مفيش بديل في الداتا** |
| ١٢ | `docs/analysis/language-search.md` | البحث عن النسخة العربية اتقفل (١٬٧٦٣ مسار · صفر نتيجة) |

**وكمان:** `data/battle-engine-api.csv` (٦٠ دالة محرك المعركة بأرقام سطورها) · `docs/analysis/tutorial-and-starting-base.md` (**القاعدة الابتدائية ٢٦ عنصر + أعلام `blockattackingbuildings` و`nurfenemy`**) · `docs/analysis/building-combat.md` (تسلسل الطلق · مؤشر المدى بيضاوي · Tesla بالصوت) · `docs/analysis/ai-and-waves.md` (الذكاء الاصطناعي + الحركة خط مستقيم · صفر A*) · `docs/analysis/game-states.md` · `data/class-coverage.csv` (٥٨٣ صف · تغطية الكلاسات).

**بعدهم:** `docs/analysis/md-audit.md` — إيه حالي وإيه مرجعي وإيه متجاوَز في الـ٣١٨ ملف.
---

## `evidence/` — أدلة من الكود (مقاطع pcode حرفية)

| الملف | إيه اللي فيه | الأسطر |
|---|---|---|
| `evidence/target-selection-FindUintTargets.txt` | اختيار الهدف في الوحدة: التوقيع والمتغيرات + اللف على `_units` | `?_-17q?` **١٥٢١–١٥٦٠** و**١٦٤٥–١٦٦٥** |
| `evidence/units-list-fill-and-remove.txt` | `_units` — التعريف · التهيئة · `push` عند التوليد · `splice` عند الموت | `?_-3Oi?` **٤٥٥ · ١٥٢٥–١٥٤٠ · ١٦٦٤٠–١٦٦٦٠ · ٢٢٠١٠–٢٢٠٢٢ · ١٦٤٩٢** |
| `evidence/sprite-frame-index-from-names.txt` | إزاي رقم الفريم بيتحسب من الاسم | `?_-7WD?` **٣٦٥–٤٠٠ · ١٣٥٠–١٣٦٠ · ١٤٤٠–١٤٦٠ · ٢٤٨٠–٢٥١٠** |
| `evidence/sprite-sheets.md` | بنية شيتات الوحدات: **الصفوف مش اتجاهات** | ملخّص |
| `evidence/sprite-direction-and-flip.txt` | معادلة الاتجاه + البحث + مفاتيح المانيفست + `loopLength ← cols` + `scaleX` | `?_-7WD?` **٢٤٠٠–٢٤٥٠ · ٢٤٨٦–٢٥٠٠ · ٣١٥–٣٣٥** · `?_-00C?` **٦٣٦–٦٤٦** · `?_-6XM?` **٢٢٨٥–٢٣٢٠** |
| `evidence/sprite-direction-summary.md` | الخلاصة: **١٩ وحدة** (`cols` = اتجاهات · `rows` = فريمات) — **للنشر مش للتحقق** | — |

---

## للعرض لمحمد

| الملف | إيه اللي فيه |
|---|---|
| `docs/origin-ledger.md` | **الأصل مقابل اللي مننا** — **٩٣ صف = ١٠٠ اسم ميزة**: ٤٦ أصلي · ١٠ مش متأكدين · ١٣ من محمد · ٤ مش في إيدينا · ٢٠ مننا · كل واحد بمصدره أو سببه · **مختوم `synced_at`/`synced_commit` بـ`scripts/stamp-ledger.py`** |
| `docs/unit-directions-report.md` | اتجاهات الشيتات — طريقة القياس (FFT على مركز ثقل البكسل) + الاستثناءات |
| `docs/unit-sheets-direction-count.csv` | ٢٦ شيت × ٧ أعمدة: `cols · rows · frames · frame px · دورات · اتجاهات · حكم` |
