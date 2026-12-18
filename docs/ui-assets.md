# أصول واجهة «نداء الحرب» — مستخرجة من ملفات اللعبة نفسها

**تاريخ:** 2026-12-18 · **المصدر:** `source/client.swf` (+ `source/dll.xml` و`source/config.xml`) · **الحالة:** مستخرج ومفهرس ومتحقَّق منه.

الأصول دي **مش رسومات من عندنا**. كل ملف هنا اتشال من جوّه ملف اللعبة الأصلي بمعرّفه
وباسمه الأصلي كما هو مكتوب في الملف (`SymbolClass`)، والفهرس بيقول كل ملف خرج من أي
حاوية في الأصل.

## الخلاصة

| البند | الرقم |
|---|---|
| ملفات صور مستخرجة | **1096** |
| إجمالي الحجم | **16.4 ميجا** |
| منها باسم أصلي مباشر من `SymbolClass` | **68** |
| منها بلا اسم مباشر (اتسمّى باسم حاويته + رقم حرفه) | **1028** |
| حاويات (شاشات/لوحات/كليبات) اتحددت من الشجرة | **228** |
| بانل تخطيط في `dll.xml` | **385** |
| عناصر واجهة موصوفة بمكان ومقاس بالبكسل | **739** |
| ملفات فشلت في التحقق | **0** |

## ١) المصادر اللي افحصت

| الملف | الحجم | إيه ده | SHA-256 |
|---|---|---|---|
| `source/client.swf` | 12,120,873 | اللعبة الرئيسية (CWS/zlib · SWF v11 · 21,120,610 بعد الفك · 950×730 · 40fps) — **كل أصول الواجهة جوه** | `9b88ec28…2ec3` |
| `source/cdn/flash/RedWar_2026103001.swf` | 12,120,873 | **نفس الملف بالبايت** (نفس البصمة) — مش مصدر تاني | `9b88ec28…2ec3` |
| `source/dll.xml` | 398,598 | تعريف **385 بانل** واجهة: مكان ومقاس كل عنصر بالبكسل + نصه | `3572cc1c…c315` |
| `source/config.xml` | 38,938 | إعدادات التطبيق + **382 موديول أصول** (لغة/خطوط/جداول) | `abe97a13…f425` |
| `source/maps/PVEBattleMap.swf` | 64,019 | خريطة PVE — صورة واحدة، مفيش أصول واجهة | — |
| `source/maps/GuildBattleMap.swf` | 531,914 | خريطة حرب التحالفات — ٢٣ صورة أرضية/خريطة، مفيش واجهة | — |
| `source/cdn/flash/Fonts_zh_CN_2026102701.swf` | 1,046,284 | خطوط صينية (٢ خط) — **مفيش خط عربي** | — |

## ٢) طريقة الاستخراج (قابلة للتكرار)

1. فك ضغط SWF (CWS → zlib) وقراءة الـtags بالتسلسل.
2. استخراج الصور من تاجات `DefineBitsJPEG2` (19) · `DefineBitsJPEG3` (523) · `DefineBitsLossless2` (542) · `DefineBitsLossless` (12) = **1096** صورة.
3. الأسماء الأصلية من `SymbolClass` (700 رمز).
4. شجرة الحاويات: قراءة `DefineSprite` + `PlaceObject2/3`، وربط كل صورة بالشكل (`DefineShape`) اللي بيستخدمها كتعبئة (`FILLSTYLE` نوع 0x40–0x43)، ومن الشكل لأبوه لحد الجذر ⇒ مسار مثل `ShopPanel_Clip > … > shape`.
5. التخطيط: `dll.xml` → JSON/CSV بمكان ومقاس كل عنصر.
6. تحقق: كل ملف PNG اتفتح تاني واتقاس مقاسه (0 أخطاء).

السكربتات في `assets/ui/_tools/` (swflib.py · extract.py · spritemap.py · shapes.py · build.py).

## ٣) توزيع الأصول

| المجلد | عدد | حجم |
|---|---|---|
| `misc/` | 362 | 3.1 ميجا |
| `panels/` | 270 | 4.1 ميجا |
| `hud-top/` | 73 | 0.5 ميجا |
| `popups/` | 66 | 0.9 ميجا |
| `unassigned/` | 64 | 0.5 ميجا |
| `buttons/` | 61 | 1.3 ميجا |
| `ranks/` | 42 | 0.1 ميجا |
| `cards/` | 38 | 0.1 ميجا |
| `fx/` | 28 | 0.4 ميجا |
| `icons/` | 20 | 0.1 ميجا |
| `indicators/` | 16 | 0.0 ميجا |
| `window-frame/` | 16 | 0.3 ميجا |
| `hud-bottom/` | 13 | 0.1 ميجا |
| `event-art/` | 13 | 4.3 ميجا |
| `screens/` | 8 | 0.6 ميجا |
| `bars/` | 6 | 0.0 ميجا |

## ٣-ب) الحاويات اللي اتغطّت (الشاشات/اللوحات اللي منها أصول)

| الحاوية في الأصل | عدد الأصول |
|---|---|
| `WeaponCenterPanel_CLIP` | 74 |
| `UI_TOP_CLIP` | 73 |
| `SnowmanBuff_CLICK` | 48 |
| `tipOnHero` | 46 |
| `assets_fla.Timeline_186` | 43 |
| `mcScore` | 34 |
| `_-31l` | 32 |
| `MINEFACTORYPOPUP_CLIP` | 31 |
| `ShopPanel_Clip` | 25 |
| `MapRoomCell_CLIP` | 22 |
| `Beyong_Title` | 20 |
| `SelfAdviserSkill_2` | 19 |
| `PRODUCTIONPOPUP_CLIP` | 18 |
| `AdmiralToolTip_CLIP` | 18 |
| `all_fla.cost_resources_415` | 15 |
| `WTFuck` | 15 |
| `MilitarySoulAmi_ch2` | 14 |
| `HERO_IMG_SMALL` | 14 |
| `UI_BOTTOM_CLIP` | 13 |
| `CAKEMC` | 13 |
| `OldItem` | 13 |
| `ShowVipPanel` | 12 |
| `BATTLEVALUE_CLIP` | 12 |
| `GradeLv_z` | 12 |
| `ScrollSet_CLIP` | 11 |
| `com.cc.ui.ResourceCost` | 10 |
| `UnionBattlePerson_CLIP` | 10 |
| `Grade_Star_MC` | 10 |
| `HERO_SKILL_CLIP` | 10 |
| `AIATTACKPOPUP_CLIP` | 10 |
| `Chat_panel` | 10 |
| `assets1_fla.Timeline_134` | 10 |
| `popup_attackerB` | 9 |
| `Context_Menu_MC` | 9 |
| `JammerItem` | 8 |
| `city_buff_title` | 8 |
| `assets1_fla.Timeline_84` | 7 |
| `NPCICON_CLIP` | 7 |
| `ChatBox_CLIP` | 7 |
| `assets_fla.AdmiralTrainBack_511` | 7 |
| `StrategyToolTip_Clip` | 7 |
| `GVEBuffPanelClip` | 6 |
| `assets_fla.countryFlag_890` | 6 |
| `assets_fla.Timeline_1010` | 6 |
| `assets_fla.Timeline_77` | 6 |

## ٣-ج) الشاشات/العناصر المطلوبة: موجود ولا لأ

| المطلوب | الحاوية/الدليل في الملف | الحالة | عدد |
|---|---|---|---|
| شريط الموارد (HUD علوي) | `UI_TOP_CLIP` | **موجود** | 73 |
| الشريط السفلي | `UI_BOTTOM_CLIP` | **موجود** | 13 |
| إطارات اللوحات | `frame_*` | **موجود** | 16 |
| أزرار | `Button` · `*Buttom_CLIP` · `button*_CLIP` | **موجود** | 61 |
| أيقونات | `icon*` · `*ICON_CLIP` · `iconCredits` | **موجود** | 20 |
| كروت بناء/وحدات | `building_button_back` · `BUILDINGBUTTON_CLIP` · `UnitIcon*` · `ResourceCost` | **موجود** | 38 |
| مؤشرات وعلامات تحديد | `*mark*` · `*arrow*` · `*select*` | **موجود** | 16 |
| بارات (صحة/تقدم/موارد) | `bmp_healthbar*` · `bmp_progressbar*` · `resourcebarPercent` | **موجود** | 6 |
| نهاية معركة | `popup_attackend_CLIP` · `BATTLEFILED_REPORT` · `BATTLEREWARDITEM_CLIP` | **موجود** | 19 |
| لوحات (متجر/بنك أسلحة/حقيبة/دردشة…) | `ShopPanel_Clip` · `WeaponCenterPanel_CLIP` · `BagPanel_Clip` · `Chat_panel` … | **موجود** | 270 |
| بوب-أب (تأكيد/خطأ/مكافأة/ترقية…) | `popup_*` · `*POPUP_CLIP` | **موجود** | 66 |
| خلفيات | `frame_bg_green` · `frame_bg_red` · فن الأحداث | **موجود جزئيًا** (مفيش خلفية شاشة كاملة) | 15 |
| شعار (Logo) | — | **مش موجود** | 0 |
| خط عربي | — | **مش موجود** | 0 |
| شاشة تحميل كصورة | سبريتات `mcLoading` بس | **مش موجود** | 0 |

## ٤) الإطارات — قالب اللوحة الموحّد (16 أصل)

دي **نفس** قالب النافذة اللي كان مقاس في الفيديوهات، بس هنا من الملف مباشرة بالأسماء الأصلية:

| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `frame_bg_green.png` | frame_bg_green | 604×396 | — | 118327 بايت |
| 2 | `frame_bg_red.png` | frame_bg_red | 603×396 | — | 85974 بايت |
| 3 | `frame_bottom.png` | frame_bottom | 349×9 | — | 653 بايت |
| 4 | `frame_bottomleft.png` | frame_bottomleft | 47×47 | — | 1681 بايت |
| 5 | `frame_bottomright.png` | frame_bottomright | 47×47 | — | 1605 بايت |
| 6 | `frame_button_close.png` | frame_button_close | 30×31 | — | 2512 بايت |
| 7 | `frame_button_fullscreen.png` | frame_button_fullscreen | 27×27 | — | 2012 بايت |
| 8 | `frame_button_help.png` | frame_button_help | 31×31 | — | 2363 بايت |
| 9 | `frame_tab_left.png` | frame_tab_left | 31×71 | — | 3912 بايت |
| 10 | `frame_tab_right.png` | frame_tab_right | 31×71 | — | 3792 بايت |
| 11 | `frame_top.png` | frame_top | 388×23 | — | 4929 بايت |
| 12 | `frame_topleft.png` | frame_topleft | 118×158 | — | 12274 بايت |
| 13 | `frame_topleft_b.png` | frame_topleft_b | 118×82 | — | 8691 بايت |
| 14 | `frame_topright.png` | frame_topright | 118×158 | — | 11933 بايت |
| 15 | `frame_topright_b.png` | frame_topright_b | 118×82 | — | 8586 بايت |
| 16 | `shape954__c953_78x27.png` | — | 78×27 | frame_pagenumber > shape954 | 1405 بايت |

مقاسات مهمة: الإطار العريض `frame_top` 388×23 · الجانبي 118×158 · أزرار علوية 30×31 ·
`frame_bg_green` 604×396 و`frame_bg_red` 603×396 = **أرضية اللوحة الداخلية**.

## ٥) شريط الموارد (HUD علوي) — 73 أصل

| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `shape754__c753_153x31.png` | — | 153×31 | UI_TOP_CLIP > sprite2649 > sprite761 > shape754 | 6728 بايت |
| 2 | `shape756__c755_46x24.png` | — | 46×24 | UI_TOP_CLIP > sprite2649 > sprite761 > sprite757 > shape756 | 1380 بايت |
| 3 | `shape2304__c2303_103x29.png` | — | 103×29 | UI_TOP_CLIP > sprite2941 > sprite2888 > sprite2868 > sprite2867 > shape2304 | 2739 بايت |
| 4 | `shape2602__c2601_799x114.png` | — | 799×114 | UI_TOP_CLIP > sprite2649 > shape2602 | 58364 بايت |
| 5 | `shape2606__c2605_144x27.png` | — | 144×27 | UI_TOP_CLIP > sprite2649 > assets_fla.GoldTicketPanel_22 > shape2606 | 2577 بايت |
| 6 | `shape2610__c2609_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2649 > sprite2613 > shape2610 | 1252 بايت |
| 7 | `shape2612__c2611_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2649 > sprite2613 > shape2612 | 1251 بايت |
| 8 | `shape2652__c2651_111x34.png` | — | 111×34 | UI_TOP_CLIP > sprite2656 > sprite2653 > shape2652 | 2999 بايت |
| 9 | `shape2655__c2654_26x26.png` | — | 26×26 | UI_TOP_CLIP > sprite2656 > shape2655 | 1519 بايت |
| 10 | `shape2658__c2657_30x25.png` | — | 30×25 | UI_TOP_CLIP > sprite2659 > shape2658 | 1747 بايت |
| 11 | `shape2701__c2677_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2702 > shape2701 | 1363 بايت |
| 12 | `shape2681__c2680_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > assets_fla.sprite331_48 > shape2681 | 1016 بايت |
| 13 | `shape2683__c2682_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > assets_fla.sprite331_48 > shape2683 | 1027 بايت |
| 14 | `shape2689__c2688_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2690 > shape2689 | 1093 بايت |
| 15 | `shape2692__c2691_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > assets_fla.Photo_51 > shape2692 | 1184 بايت |
| 16 | `shape2695__c2694_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2696 > shape2695 | 1390 بايت |
| 17 | `shape2698__c2697_28x27.png` | — | 28×27 | UI_TOP_CLIP > sprite2718 > sprite2699 > shape2698 | 2152 بايت |
| 18 | `shape2704__c2703_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2705 > shape2704 | 1067 بايت |
| 19 | `shape2707__c2706_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2708 > shape2707 | 1486 بايت |
| 20 | `shape2710__c2709_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2711 > shape2710 | 1230 بايت |
| 21 | `shape2713__c2712_28x28.png` | — | 28×28 | UI_TOP_CLIP > sprite2718 > sprite2714 > shape2713 | 996 بايت |
| 22 | `shape2716__c2715_32x33.png` | — | 32×33 | UI_TOP_CLIP > sprite2718 > sprite2717 > shape2716 | 1362 بايت |
| 23 | `shape2720__c2719_232x32.png` | — | 232×32 | UI_TOP_CLIP > sprite2745 > sprite2721 > shape2720 | 1056 بايت |
| 24 | `shape2723__c2722_339x83.png` | — | 339×83 | UI_TOP_CLIP > sprite2745 > shape2723 | 22831 بايت |
| 25 | `shape2725__c2724_194x33.png` | — | 194×33 | UI_TOP_CLIP > sprite2745 > shape2725 | 2198 بايت |
| 26 | `shape2732__c2731_83x23.png` | — | 83×23 | UI_TOP_CLIP > sprite2745 > assets_fla.sprite360_63 > shape2732 | 561 بايت |
| 27 | `shape2735__c2734_83x23.png` | — | 83×23 | UI_TOP_CLIP > sprite2745 > assets_fla.sprite360_63 > shape2735 | 552 بايت |
| 28 | `shape2740__c2739_38x38.png` | — | 38×38 | UI_TOP_CLIP > sprite2745 > sprite2741 > shape2740 | 3993 بايت |
| 29 | `shape2743__c2742_38x38.png` | — | 38×38 | UI_TOP_CLIP > sprite2745 > sprite2744 > shape2743 | 4053 بايت |
| 30 | `shape2747__c2746_201x84.png` | — | 201×84 | UI_TOP_CLIP > sprite2751 > shape2747 | 15302 بايت |

> الباقي (43) في `assets/ui/hud-top/`. من اللي اتشاف: قطع شريط الموارد،
> أزرار الزاوية (توسيع/سهم/مساعدة/إعدادات)، حبوب الخبرة، أيقونات الباف، شرائح `+100%`/`+200%`،
> شريط `+` (زر شراء)، و`VS` و`决战` (شاشة بدء المعركة).

## ٦) الشريط السفلي — 13 أصل

| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `BottomBG.png` | BottomBG | 33×35 | UI_BOTTOM_CLIP | 1646 بايت |
| 2 | `shape37__c36_62x51.png` | — | 62×51 | UI_BOTTOM_CLIP > shape37 | 7545 بايت |
| 3 | `shape39__c38_111x40.png` | — | 111×40 | UI_BOTTOM_CLIP > sprite42 > shape39 | 3146 بايت |
| 4 | `shape41__c40_111x40.png` | — | 111×40 | UI_BOTTOM_CLIP > sprite42 > shape41 | 3126 بايت |
| 5 | `shape47__c46_62x55.png` | — | 62×55 | UI_BOTTOM_CLIP > shape47 | 8249 بايت |
| 6 | `shape53__c52_62x52.png` | — | 62×52 | UI_BOTTOM_CLIP > shape53 | 5016 بايت |
| 7 | `shape57__c56_62x52.png` | — | 62×52 | UI_BOTTOM_CLIP > shape57 | 5584 بايت |
| 8 | `shape61__c60_32x35.png` | — | 32×35 | UI_BOTTOM_CLIP > sprite63 > sprite62 > shape61 | 3498 بايت |
| 9 | `shape65__c64_18x27.png` | — | 18×27 | UI_BOTTOM_CLIP > sprite66 > shape65 | 1211 بايت |
| 10 | `shape69__c68_62x56.png` | — | 62×56 | UI_BOTTOM_CLIP > shape69 | 8139 بايت |
| 11 | `shape71__c70_62x55.png` | — | 62×55 | UI_BOTTOM_CLIP > sprite73 > sprite72 > shape71 | 9440 بايت |
| 12 | `shape84__c83_48x36.png` | — | 48×36 | UI_BOTTOM_CLIP > sprite85 > shape84 | 4554 بايت |
| 13 | `shape87__c86_72x51.png` | — | 72×51 | UI_BOTTOM_CLIP > sprite88 > shape87 | 8808 بايت |

## ٧) البارات — 6 · الأيقونات — 20 · الأزرار — 61

### البارات
| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `bmp_healthbarlarge.png` | bmp_healthbarlarge | 51×120 | — | 2981 بايت |
| 2 | `bmp_healthbarsmall.png` | bmp_healthbarsmall | 17×60 | — | 640 بايت |
| 3 | `bmp_progressbarlarge.png` | bmp_progressbarlarge | 51×300 | — | 1098 بايت |
| 4 | `shape2616__c2615_72x20.png` | — | 72×20 | all_fla.resourcebarPercent_7 > shape2616 | 806 بايت |
| 5 | `shape2618__c2617_72x20.png` | — | 72×20 | all_fla.resourcebarPercent_7 > shape2618 | 791 بايت |
| 6 | `shape2620__c2619_72x20.png` | — | 72×20 | all_fla.resourcebarPercent_7 > shape2620 | 653 بايت |

### الأيقونات
| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `full_icon.png` | full_icon | 10×27 | — | 404 بايت |
| 2 | `icon_halt.png` | icon_halt | 46×46 | — | 1987 بايت |
| 3 | `icon_powerlow_small.png` | icon_powerlow_small | 19×26 | — | 620 بايت |
| 4 | `icon_powerlow_small1.png` | icon_powerlow_small1 | 19×26 | — | 592 بايت |
| 5 | `shape746__c745_30x31.png` | — | 30×31 | ShopPanel_Clip > sprite752 > assets_fla.iconCredits_393 > shape746 | 2719 بايت |
| 6 | `shape748__c747_25x27.png` | — | 25×27 | ShopPanel_Clip > sprite752 > assets_fla.iconCredits_393 > shape748 | 1520 بايت |
| 7 | `shape750__c749_30x30.png` | — | 30×30 | ShopPanel_Clip > sprite752 > assets_fla.iconCredits_393 > shape750 | 2826 بايت |
| 8 | `shape1467__c1466_358x210.png` | — | 358×210 | NPCICON_CLIP > sprite1468 > shape1467 | 56450 بايت |
| 9 | `shape1471__c1470_30x54.png` | — | 30×54 | NPCICON_CLIP > sprite1474 > shape1471 | 1405 بايت |
| 10 | `shape1473__c1472_30x54.png` | — | 30×54 | NPCICON_CLIP > sprite1474 > shape1473 | 1411 بايت |
| 11 | `shape1476__c1475_276x146.png` | — | 276×146 | NPCICON_CLIP > shape1476 | 21705 بايت |
| 12 | `shape1479__c1478_20x21.png` | — | 20×21 | NPCICON_CLIP > shape1479 | 287 بايت |
| 13 | `shape1485__c1484_26x29.png` | — | 26×29 | NPCICON_CLIP > sprite1487 > shape1485 | 1171 بايت |
| 14 | `shape1489__c1488_105x55.png` | — | 105×55 | NPCICON_CLIP > sprite1493 > shape1489 | 840 بايت |
| 15 | `shape3286__c3285_60x55.png` | — | 60×55 | MINEFACTORYPOPUP_CLIP > sprite3306 > all_fla.MineFactoryMineIcon_556 > shape3286 | 7201 بايت |
| 16 | `shape3288__c3287_60x55.png` | — | 60×55 | MINEFACTORYPOPUP_CLIP > sprite3306 > all_fla.MineFactoryMineIcon_556 > shape3288 | 7625 بايت |
| 17 | `shape3290__c3289_60x55.png` | — | 60×55 | MINEFACTORYPOPUP_CLIP > sprite3306 > all_fla.MineFactoryMineIcon_556 > shape3290 | 7896 بايت |
| 18 | `shape3292__c3291_60x55.png` | — | 60×55 | MINEFACTORYPOPUP_CLIP > sprite3306 > all_fla.MineFactoryMineIcon_556 > shape3292 | 8704 بايت |
| 19 | `shape3294__c3293_60x55.png` | — | 60×55 | MINEFACTORYPOPUP_CLIP > sprite3306 > all_fla.MineFactoryMineIcon_556 > shape3294 | 8731 بايت |
| 20 | `shape3457__c3456_60x61.png` | — | 60×61 | CLIP_PVE_AdviserIcon > shape3457 | 5195 بايت |

### الأزرار (أول ٢٥ من 61)
| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `shape445__c247_62x53.png` | — | 62×53 | PVEBattleButtom_CLIP > sprite447 > sprite446 > shape445 | 8314 بايت |
| 2 | `shape443__c248_62x56.png` | — | 62×56 | PVEBattleButtom_CLIP > sprite447 > sprite444 > shape443 | 8686 بايت |
| 3 | `shape426__c425_72x56.png` | — | 72×56 | CountryButtom_CLIP > sprite427 > shape426 | 10015 بايت |
| 4 | `shape429__c428_62x55.png` | — | 62×55 | CountryButtom_CLIP > shape429 | 8272 بايت |
| 5 | `shape432__c431_171x61.png` | — | 171×61 | PVEBattleButtom_CLIP > assets_fla.Timeline_164 > sprite433 > shape432 | 16208 بايت |
| 6 | `shape435__c434_182x73.png` | — | 182×73 | PVEBattleButtom_CLIP > assets_fla.Timeline_164 > sprite436 > shape435 | 14805 بايت |
| 7 | `shape1971__c1970_15x15.png` | — | 15×15 | WeaponCenterPanel_CLIP > sprite2087 > sprite1975 > assets_fla.RadioButton_871 > shape1971 | 526 بايت |
| 8 | `shape2662__c2661_25x29.png` | — | 25×29 | buttonProtection_CLIP > shape2662 | 1685 بايت |
| 9 | `shape3043__c3042_148x55.png` | — | 148×55 | CREATUREBUTTON_CLIP > sprite3053 > shape3043 | 1150 بايت |
| 10 | `shape3047__c3046_80x55.png` | — | 80×55 | CREATUREBUTTON_CLIP > sprite3053 > sprite3052 > shape3047 | 1088 بايت |
| 11 | `shape3870__c3869_20x20.png` | — | 20×20 | ChatBox_CLIP > sprite3874 > ChatUI_fla.ChatBox_disableBtn_9 > shape3870 | 848 بايت |
| 12 | `shape3872__c3871_19x19.png` | — | 19×19 | ChatBox_CLIP > sprite3874 > ChatUI_fla.ChatBox_disableBtn_9 > shape3872 | 920 بايت |
| 13 | `shape3989__c3988_63x24.png` | — | 63×24 | Chat_panel > Btn_show > shape3989 | 1336 بايت |
| 14 | `shape4023__c4022_99x133.png` | — | 99×133 | SnowmanBuff_CLICK > sprite4032 > shape4023 | 9857 بايت |
| 15 | `shape4025__c4024_99x133.png` | — | 99×133 | SnowmanBuff_CLICK > sprite4032 > shape4025 | 10976 بايت |
| 16 | `shape4027__c4026_99x133.png` | — | 99×133 | SnowmanBuff_CLICK > sprite4032 > shape4027 | 13153 بايت |
| 17 | `shape4029__c4028_99x133.png` | — | 99×133 | SnowmanBuff_CLICK > sprite4032 > shape4029 | 15073 بايت |
| 18 | `shape4031__c4030_99x133.png` | — | 99×133 | SnowmanBuff_CLICK > sprite4032 > shape4031 | 23923 بايت |
| 19 | `shape4034__c4033_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4034 | 3549 بايت |
| 20 | `shape4036__c4035_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4036 | 18177 بايت |
| 21 | `shape4038__c4037_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4038 | 23821 بايت |
| 22 | `shape4040__c4039_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4040 | 26861 بايت |
| 23 | `shape4042__c4041_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4042 | 18992 بايت |
| 24 | `shape4044__c4043_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4044 | 17658 بايت |
| 25 | `shape4046__c4045_147x151.png` | — | 147×151 | SnowmanBuff_CLICK > assets_fla.Timeline_186 > sprite4126 > sprite4098 > sprite4051 > shape4046 | 16380 بايت |

## ٨) كروت البناء/الوحدات والتكاليف — 38

| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `Hero_Die.png` | Hero_Die | 19×19 | HERO_IMG_CLIP > sprite3890 | 658 بايت |
| 2 | `shape2__c1_103x29.png` | — | 103×29 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > cost_credits_CLIP > Button > shape2 | 1830 بايت |
| 3 | `shape5__c4_103x29.png` | — | 103×29 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > cost_credits_CLIP > Button > shape5 | 1578 بايت |
| 4 | `shape7__c6_103x29.png` | — | 103×29 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > cost_credits_CLIP > Button > shape7 | 1739 بايت |
| 5 | `shape9__c8_103x29.png` | — | 103×29 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > cost_credits_CLIP > Button > shape9 | 1887 بايت |
| 6 | `shape11__c10_103x29.png` | — | 103×29 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > cost_credits_CLIP > Button > shape11 | 1780 بايت |
| 7 | `shape191__c190_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape191 | 5096 بايت |
| 8 | `shape195__c194_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape195 | 4692 بايت |
| 9 | `shape198__c197_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape198 | 5126 بايت |
| 10 | `shape200__c199_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape200 | 5162 بايت |
| 11 | `shape202__c201_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape202 | 5287 بايت |
| 12 | `shape204__c203_24x24.png` | — | 24×24 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > all_fla.currencyIcon_5 > shape204 | 1492 بايت |
| 13 | `shape207__c206_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape207 | 5205 بايت |
| 14 | `shape209__c208_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape209 | 6328 بايت |
| 15 | `shape212__c211_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape212 | 4840 بايت |
| 16 | `shape214__c213_115x36.png` | — | 115×36 | MINEFACTORYPOPUP_CLIP > sprite3341 > all_fla.cost_resources_415 > com.cc.ui.ResourceCost > shape214 | 5135 بايت |
| 17 | `shape1540__c1539_103x103.png` | — | 103×103 | building_button_back > shape1540 | 570 بايت |
| 18 | `shape1553__c1552_99x99.png` | — | 99×99 | BUILDINGBUTTON_CLIP > sprite1554 > shape1553 | 3129 بايت |
| 19 | `shape1563__c1562_26x20.png` | — | 26×20 | BUILDINGBUTTON_CLIP > sprite1564 > shape1563 | 1145 بايت |
| 20 | `shape3685__c3684_132x132.png` | — | 132×132 | PRODUCTIONPOPUP_CLIP > sprite3732 > com.cc.ui.UnitIcon150 > shape3685 | 809 بايت |
| 21 | `shape3877__c3876_59x59.png` | — | 59×59 | HERO_IMG_CLIP > shape3877 | 1171 بايت |
| 22 | `shape4455__c4454_25x25.png` | — | 25×25 | HERO_IMG_SMALL > assets1_fla.Timeline_134 > shape4455 | 1642 بايت |
| 23 | `shape4457__c4456_25x25.png` | — | 25×25 | HERO_IMG_SMALL > assets1_fla.Timeline_134 > shape4457 | 1731 بايت |
| 24 | `shape4459__c4458_25x25.png` | — | 25×25 | HERO_IMG_SMALL > assets1_fla.Timeline_134 > shape4459 | 1642 بايت |
| 25 | `shape4461__c4460_25x25.png` | — | 25×25 | HERO_IMG_SMALL > assets1_fla.Timeline_134 > shape4461 | 1664 بايت |

## ٩) البوب-أب — 66 · اللوحات — 270

### البوب-أب (أول ٢٥)
| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `shape182__c181_318x37.png` | — | 318×37 | PRODUCTIONPOPUP_CLIP > sprite3757 > shape182 | 10652 بايت |
| 2 | `shape622__c603_165x240.png` | — | 165×240 | popup_cc > sprite623 > shape622 | 53169 بايت |
| 3 | `shape625__c624_191x40.png` | — | 191×40 | popup_cc > sprite626 > shape625 | 3541 بايت |
| 4 | `shape684__c683_545x369.png` | — | 545×369 | GiftPopup > sprite723 > shape684 | 42251 بايت |
| 5 | `shape3737__c1545_99x99.png` | — | 99×99 | PRODUCTIONPOPUP_CLIP > sprite3745 > assets_fla.S_232 > shape3737 | 3587 بايت |
| 6 | `shape3740__c1549_99x99.png` | — | 99×99 | PRODUCTIONPOPUP_CLIP > sprite3745 > assets_fla.S_232 > shape3740 | 4408 بايت |
| 7 | `shape1557__c1556_21x26.png` | — | 21×26 | MINEFACTORYPOPUP_CLIP > sprite3306 > sprite1558 > shape1557 | 833 بايت |
| 8 | `shape1723__c1722_60x60.png` | — | 60×60 | popup_attackerB > sprite1724 > shape1723 | 3127 بايت |
| 9 | `shape1726__c1725_60x60.png` | — | 60×60 | popup_attackerB > sprite1727 > shape1726 | 4228 بايت |
| 10 | `shape1729__c1728_55x55.png` | — | 55×55 | popup_attackerB > sprite1738 > shape1729 | 6111 بايت |
| 11 | `shape1731__c1730_55x55.png` | — | 55×55 | popup_attackerB > sprite1738 > shape1731 | 6575 بايت |
| 12 | `shape1733__c1732_55x55.png` | — | 55×55 | popup_attackerB > sprite1738 > shape1733 | 7627 بايت |
| 13 | `shape1735__c1734_61x50.png` | — | 61×50 | popup_attackerB > sprite1738 > shape1735 | 6909 بايت |
| 14 | `shape1737__c1736_60x60.png` | — | 60×60 | popup_attackerB > sprite1738 > shape1737 | 5196 بايت |
| 15 | `shape1741__c1740_27x27.png` | — | 27×27 | popup_attackerB > assets_fla.Photo_371 > shape1741 | 1382 بايت |
| 16 | `shape1744__c1743_27x27.png` | — | 27×27 | popup_attackerB > assets_fla.Photo_371 > shape1744 | 1315 بايت |
| 17 | `shape1754__c1753_45x45.png` | — | 45×45 | popup_attackend_CLIP > sprite1759 > shape1754 | 153 بايت |
| 18 | `shape1757__c1756_32x14.png` | — | 32×14 | popup_attackend_CLIP > sprite1759 > sprite1758 > shape1757 | 997 بايت |
| 19 | `shape3170__c3169_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3170 | 42874 بايت |
| 20 | `shape3172__c3171_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3172 | 45405 بايت |
| 21 | `shape3174__c3173_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3174 | 47047 بايت |
| 22 | `shape3176__c3175_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3176 | 45042 بايت |
| 23 | `shape3178__c3177_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3178 | 42618 بايت |
| 24 | `shape3180__c3179_200x200.png` | — | 200×200 | AIATTACKPOPUP_CLIP > sprite3181 > shape3180 | 40257 بايت |
| 25 | `shape3183__c3182_120x60.png` | — | 120×60 | AIATTACKPOPUP_CLIP > sprite3203 > shape3183 | 1286 بايت |

### اللوحات (أول ٢٥ من 270)
| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `SkillActiveM_2.png` | SkillActiveM_2 | 65×65 | HERO_SKILL_CLIP > sprite1927 > sprite1926 > assets1_fla.Timeline_130 | 1214 بايت |
| 2 | `SkillActiveM_3.png` | SkillActiveM_3 | 65×65 | HERO_SKILL_CLIP > sprite1927 > sprite1926 > assets1_fla.Timeline_130 | 1231 بايت |
| 3 | `SkillActiveM_4.png` | SkillActiveM_4 | 65×65 | HERO_SKILL_CLIP > sprite1927 > sprite1926 > assets1_fla.Timeline_130 | 1218 بايت |
| 4 | `SkillActiveM_5.png` | SkillActiveM_5 | 65×65 | HERO_SKILL_CLIP > sprite1927 > sprite1926 > assets1_fla.Timeline_130 | 1172 بايت |
| 5 | `shape108__c107_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape108 | 39382 بايت |
| 6 | `shape115__c114_86x75.png` | — | 86×75 | MapRoomCell_CLIP > sprite177 > sprite154 > shape115 | 9051 بايت |
| 7 | `shape129__c128_86x75.png` | — | 86×75 | MapRoomCell_CLIP > sprite177 > sprite154 > shape129 | 9388 بايت |
| 8 | `shape131__c130_86x75.png` | — | 86×75 | MapRoomCell_CLIP > sprite177 > sprite154 > shape131 | 7049 بايت |
| 9 | `shape133__c132_86x75.png` | — | 86×75 | MapRoomCell_CLIP > sprite177 > sprite154 > shape133 | 8316 بايت |
| 10 | `shape137__c136_71x60.png` | — | 71×60 | MapRoomCell_CLIP > sprite177 > sprite154 > shape137 | 6099 بايت |
| 11 | `shape139__c138_71x60.png` | — | 71×60 | MapRoomCell_CLIP > sprite177 > sprite154 > shape139 | 6356 بايت |
| 12 | `shape141__c140_71x60.png` | — | 71×60 | MapRoomCell_CLIP > sprite177 > sprite154 > shape141 | 4705 بايت |
| 13 | `shape143__c142_71x60.png` | — | 71×60 | MapRoomCell_CLIP > sprite177 > sprite154 > shape143 | 5699 بايت |
| 14 | `shape145__c144_30x30.png` | — | 30×30 | MapRoomCell_CLIP > sprite177 > sprite154 > shape145 | 2609 بايت |
| 15 | `shape149__c148_30x30.png` | — | 30×30 | MapRoomCell_CLIP > sprite177 > sprite154 > shape149 | 2772 بايت |
| 16 | `shape151__c150_30x30.png` | — | 30×30 | MapRoomCell_CLIP > sprite177 > sprite154 > shape151 | 2594 بايت |
| 17 | `shape153__c152_30x30.png` | — | 30×30 | MapRoomCell_CLIP > sprite177 > sprite154 > shape153 | 2926 بايت |
| 18 | `shape156__c155_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape156 | 28752 بايت |
| 19 | `shape160__c159_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape160 | 32492 بايت |
| 20 | `shape162__c161_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape162 | 37495 بايت |
| 21 | `shape164__c163_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape164 | 34010 بايت |
| 22 | `shape166__c165_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape166 | 33953 بايت |
| 23 | `shape168__c167_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape168 | 39871 بايت |
| 24 | `shape170__c169_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape170 | 38037 بايت |
| 25 | `shape172__c171_150x100.png` | — | 150×100 | MapRoomCell_CLIP > sprite177 > shape172 | 39176 بايت |

## ١٠) رتب/ميداليات — 42 · مؤشرات — 16 · مؤثرات — 28

الرتب: 42 شارة 48×40 (المستويات من الأزرق للأحمر) + `Beyong_Title`.

## ١١) الشاشات والخلفيات الكبيرة — 8

| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |
|---|---|---|---|---|---|
| 1 | `HulkShoot.png` | HulkShoot | 2520×106 | — | 200358 بايت |
| 2 | `screenshot_border1.png` | screenshot_border1 | 700×460 | — | 2297 بايت |
| 3 | `screenshot_border2.png` | screenshot_border2 | 700×460 | — | 59376 بايت |
| 4 | `screenshot_border3.png` | screenshot_border3 | 700×460 | — | 111326 بايت |
| 5 | `smoke1.png` | smoke1 | 3000×30 | — | 10279 بايت |
| 6 | `shape1863__c1862_662x284.png` | — | 662×284 | Light_3 > sprite1864 > shape1863 | 207175 بايت |
| 7 | `shape3893__c3892_764x135.png` | — | 764×135 | FriendsBackground > shape3893 | 26153 بايت |
| 8 | `shape4604__c4603_586x40.png` | — | 586×40 | city_lose_tf > shape4604 | 1794 بايت |

> **مهم:** أكبر الصور في الملف مش خلفيات شاشات، دي **فن أحداث** (كيك أعياد ميلاد اللعبة، 13 صورة)
> وخلفيات صناديق رسائل. **مفيش خلفية شاشة رئيسية ولا شعار ولا شاشة تحميل كصورة في `client.swf`.**

## ١٢) أصول بلا اسم ولا حاوية — 64

أصول مستخرجة سليمة بس مفيش في الملف أي ربط بيقول بتتستخدم فين (مش مربوطة بشكل ولا سبريت).
مسجّلة كده ومش مخمّنة: `c33_62x57.png`, `c34_33x27.png`, `c35_62x55.png`, `c43_62x55.png`, `c44_66x69.png`, `c45_62x56.png`, `c51_58x54.png`, `c54_62x53.png`, `c55_62x56.png`, `c67_62x48.png` …

## ١٣) التخطيط من `dll.xml` — 385 بانل · 739 عنصر

| البند | الرقم |
|---|---|
| بانلات | 385 |
| بانلات فيها عناصر | 93 |
| عناصر | 739 |
| أسماء ملفات SWF خارجية مستخدمة كأصول للعناصر | 153 |

المخرج: `assets/ui/layout/dll-panels.json` (كامل) و`dll-panels.csv` (صف لكل عنصر:
`panel_id, panel_w, panel_h, elem_tag, elem_x, elem_y, elem_w, elem_h, elem_src, elem_text…`).

مثال حقيقي (`giveSend`): بانل 400×200 على (15,20) · زر `b_send` على (139.5,90) · عنوان `t_title` على (21,−30.9) مقاس 333.95×33.9.

## ١٤) اللي **مش موجود** — مسجّل صريح

| المطلوب | الحالة | الدليل |
|---|---|---|
| خطوط عربية | **مش موجود** | `Fonts_zh_CN_2026102701.swf` فيه خطان فقط: `宋体` و`微软雅黑`؛ ومفيش أي خط عربي في `client.swf` (٢٨ DefineFont3 كلها صينية/لاتينية: Arial, Verdana, Impact, Times) |
| شعار اللعبة (Logo) | **مش موجود** | مفيش رمز باسم logo في 700 رمز |
| خلفية الشاشة الرئيسية | **مش موجود** | أكبر الصور فن أحداث؛ مفيش صورة بمقاس الشاشة كخلفية قائمة |
| شاشة تحميل كصورة | **مش موجود** | في سبريتات `mcLoading` و`all_fla.loading_92/228` بس **بدون أي صورة جواها** |
| أصول بنصوص عربية | **مش موجود** | نصوص الأزرار محروقة بالصيني (مثال: `装备` · `征战` · `世界废墟` · `军备研究`) — النسخة العربية مش في الأرشيف |
| ملفات أصول البانلات الـ52 (`b_home.swf`, `p_skin.swf`, `b_send.swf` …) | **مش موجود** | `dll.xml` بينادي عليها من `swfURL` (ActiveResource)؛ الأرشيف فيه ٥ ملفات SWF بس، مفيش ولا واحد منها |
| خريطة المصغّرة (minimap) | **مش موجود** | متوافق مع نتيجة تحليل الفيديوهات |

## ١٥) قواعد العمل على الأصول

1. **أي أصل هنا موجود = ممنوع نرسم بداله.** يُستخدم الملف زي ما هو أو يُعاد تركيبه من قطعه الأصلية.
2. الأسماء الأصلية محفوظة كما هي (`frame_top.png`, `frame_bg_green.png` …) عشان أي حد يلاقيها في الملف.
3. التصنيف بمجلدات (hud-top/popups/…) **اجتهاد تنظيمي** بقواعد اسم — العمود `container_path` في الفهرس هو الحقيقة.
4. أي أصل مش في الفهرس = مش موجود، ومينفعش نخترعه.

## ١٦) الملفات

| المسار | إيه ده |
|---|---|
| `assets/ui/manifest.csv` | فهرس 1096 صف: المسار · الاسم · المقاس · الحاوية · المعرّف · التاج · البصمة · الحجم |
| `assets/ui/manifest.json` | نفس الفهرس JSON (فيه مسار الحاوية كامل) |
| `assets/ui/layout/dll-panels.json` · `.csv` | تخطيط 385 بانل و739 عنصر |
| `assets/ui/_tools/` | سكربتات الاستخراج |
