# جداول/موديولات بيطلبها العميل من السيرفر (165 مدخل)

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام اللي اشتغلت عليه | `source/config.xml` → `<url name="resource">` (165 مدخل) |
| المخرج | `docs/server-tables.md` + `docs/server-resource-list.txt` |
| الأمر/السكربت | Python `xml.etree`: `parse('source/config.xml').find('.//url[@name="resource"]').get('value').split(',')` — الخطوات في `docs/analysis/scripts/README.md` |
| ملفات اتولدت من التحليل ده | `docs/server-resource-list.txt` |

**تصحيح لرقم سابق:** في التقرير الأول كتبت إن منهم 122 بس من السيرفر على أساس إن الـ43 جدول المضمّنين جزء من نفس القايمة. ده **غلط**: فحص الأسماء واحد واحد لقى **صفر تقاطع** بين الـ165 اسم والـ43 جدول المضمّن. المجموعتين منفصلتين تمامًا: 43 جدول بيانات محلي داخل الـSWF + 165 موديول/جدول بييجي من التخزين. الإجمالي 208 أسماء مختلفة.

المصدر: `config.xml` → `<url name="resource">` بصيغة `name:version`.

- القاعدة: `storageURL` = `http://100616028cdn-1251006671.file.myqcloud.com/100616028/res/20120522/`
- لاحقة الملف (`.xml`؟ بلا لاحقة؟) **مش واضحة من الكود**: مفيش نص في ABC constant pool بيوري القالب (بحثت عن `.xml`/`.csv`/`%s`/`storageURL` — اللي موجود بس أسماء الخصائص `storageURL`/`swfURL`/`handbookPathURL`)، وتفكيك bodies الـAS3 مش متاح. المؤكد: الاسم + النسخة + القاعدة.

| # | الاسم | النسخة | الطلب (قاعدة + اسم) |
|---|---|---|---|
| 1 | `activeList` | `2026080401` | `{storageURL}activeList` (نسخة `2026080401`) |
| 2 | `ad` | `2015051801` | `{storageURL}ad` (نسخة `2015051801`) |
| 3 | `addQQ` | `2018011901` | `{storageURL}addQQ` (نسخة `2018011901`) |
| 4 | `admiral` | `2014090201` | `{storageURL}admiral` (نسخة `2014090201`) |
| 5 | `adviserReinforce` | `2023040403` | `{storageURL}adviserReinforce` (نسخة `2023040403`) |
| 6 | `adviserVisitUp` | `2023090701` | `{storageURL}adviserVisitUp` (نسخة `2023090701`) |
| 7 | `autoCountryCityBattle` | `2014031001` | `{storageURL}autoCountryCityBattle` (نسخة `2014031001`) |
| 8 | `back` | `2015031201` | `{storageURL}back` (نسخة `2015031201`) |
| 9 | `bigRebate` | `2022120601` | `{storageURL}bigRebate` (نسخة `2022120601`) |
| 10 | `blackMarket` | `2024031201` | `{storageURL}blackMarket` (نسخة `2024031201`) |
| 11 | `boss` | `2013040101` | `{storageURL}boss` (نسخة `2013040101`) |
| 12 | `Boss_jubao` | `—` | `{storageURL}Boss_jubao` (نسخة `بلا نسخة`) |
| 13 | `Boss_rank` | `2023033001` | `{storageURL}Boss_rank` (نسخة `2023033001`) |
| 14 | `Boss_shuoming` | `2023033001` | `{storageURL}Boss_shuoming` (نسخة `2023033001`) |
| 15 | `Boss_xuanyan` | `—` | `{storageURL}Boss_xuanyan` (نسخة `بلا نسخة`) |
| 16 | `Boss_zan` | `—` | `{storageURL}Boss_zan` (نسخة `بلا نسخة`) |
| 17 | `BossStage` | `2023033001` | `{storageURL}BossStage` (نسخة `2023033001`) |
| 18 | `BossWar` | `2023033001` | `{storageURL}BossWar` (نسخة `2023033001`) |
| 19 | `buff` | `2013013001` | `{storageURL}buff` (نسخة `2013013001`) |
| 20 | `button` | `2026102701` | `{storageURL}button` (نسخة `2026102701`) |
| 21 | `card` | `—` | `{storageURL}card` (نسخة `بلا نسخة`) |
| 22 | `cdkey` | `2015031001` | `{storageURL}cdkey` (نسخة `2015031001`) |
| 23 | `christmas` | `—` | `{storageURL}christmas` (نسخة `بلا نسخة`) |
| 24 | `christmas2015` | `2019060301` | `{storageURL}christmas2015` (نسخة `2019060301`) |
| 25 | `christmasSkin` | `2020120701` | `{storageURL}christmasSkin` (نسخة `2020120701`) |
| 26 | `christmasSnowman` | `2020120701` | `{storageURL}christmasSnowman` (نسخة `2020120701`) |
| 27 | `country` | `2014040101` | `{storageURL}country` (نسخة `2014040101`) |
| 28 | `coupon` | `2013121701` | `{storageURL}coupon` (نسخة `2013121701`) |
| 29 | `dailySign` | `2023040401` | `{storageURL}dailySign` (نسخة `2023040401`) |
| 30 | `defend` | `2022102501` | `{storageURL}defend` (نسخة `2022102501`) |
| 31 | `dllAD` | `2023031501` | `{storageURL}dllAD` (نسخة `2023031501`) |
| 32 | `doubleElevenOfficer` | `2025022401` | `{storageURL}doubleElevenOfficer` (نسخة `2025022401`) |
| 33 | `dream` | `2017041001` | `{storageURL}dream` (نسخة `2017041001`) |
| 34 | `drink` | `2024010201` | `{storageURL}drink` (نسخة `2024010201`) |
| 35 | `energyStone` | `2017042401` | `{storageURL}energyStone` (نسخة `2017042401`) |
| 36 | `enlist` | `2023081801` | `{storageURL}enlist` (نسخة `2023081801`) |
| 37 | `equip` | `2023082801` | `{storageURL}equip` (نسخة `2023082801`) |
| 38 | `exchangeOfficer` | `2023040403` | `{storageURL}exchangeOfficer` (نسخة `2023040403`) |
| 39 | `extractionAdmiral` | `—` | `{storageURL}extractionAdmiral` (نسخة `بلا نسخة`) |
| 40 | `farmer` | `2013122601` | `{storageURL}farmer` (نسخة `2013122601`) |
| 41 | `festival` | `2013013001` | `{storageURL}festival` (نسخة `2013013001`) |
| 42 | `fifthAnniversary` | `2021042701` | `{storageURL}fifthAnniversary` (نسخة `2021042701`) |
| 43 | `first` | `2016070501` | `{storageURL}first` (نسخة `2016070501`) |
| 44 | `flipCards` | `2020060101` | `{storageURL}flipCards` (نسخة `2020060101`) |
| 45 | `food` | `2013111201` | `{storageURL}food` (نسخة `2013111201`) |
| 46 | `fool` | `2023022101` | `{storageURL}fool` (نسخة `2023022101`) |
| 47 | `fortune` | `2025112702` | `{storageURL}fortune` (نسخة `2025112702`) |
| 48 | `gift` | `2022092701` | `{storageURL}gift` (نسخة `2022092701`) |
| 49 | `give` | `—` | `{storageURL}give` (نسخة `بلا نسخة`) |
| 50 | `goal` | `2014062701` | `{storageURL}goal` (نسخة `2014062701`) |
| 51 | `guide` | `—` | `{storageURL}guide` (نسخة `بلا نسخة`) |
| 52 | `guild` | `2013110601` | `{storageURL}guild` (نسخة `2013110601`) |
| 53 | `haizhan` | `2015011405` | `{storageURL}haizhan` (نسخة `2015011405`) |
| 54 | `halfyear` | `2025051301` | `{storageURL}halfyear` (نسخة `2025051301`) |
| 55 | `halloween` | `—` | `{storageURL}halloween` (نسخة `بلا نسخة`) |
| 56 | `happyBuy` | `2026092301` | `{storageURL}happyBuy` (نسخة `2026092301`) |
| 57 | `happyLaboratory` | `2024060301` | `{storageURL}happyLaboratory` (نسخة `2024060301`) |
| 58 | `happyNewYear` | `2025081201` | `{storageURL}happyNewYear` (نسخة `2025081201`) |
| 59 | `hassleBox` | `2019042301` | `{storageURL}hassleBox` (نسخة `2019042301`) |
| 60 | `helpFigthing` | `2025090401` | `{storageURL}helpFigthing` (نسخة `2025090401`) |
| 61 | `hero` | `2021091801` | `{storageURL}hero` (نسخة `2021091801`) |
| 62 | `heroFlowers` | `—` | `{storageURL}heroFlowers` (نسخة `بلا نسخة`) |
| 63 | `holiday` | `2016042602` | `{storageURL}holiday` (نسخة `2016042602`) |
| 64 | `holiday1` | `2015092802` | `{storageURL}holiday1` (نسخة `2015092802`) |
| 65 | `hongbao` | `2024011601` | `{storageURL}hongbao` (نسخة `2024011601`) |
| 66 | `hreoRecruitSet` | `—` | `{storageURL}hreoRecruitSet` (نسخة `بلا نسخة`) |
| 67 | `hulk` | `2021091801` | `{storageURL}hulk` (نسخة `2021091801`) |
| 68 | `hunt` | `2026030901` | `{storageURL}hunt` (نسخة `2026030901`) |
| 69 | `invite` | `2025090101` | `{storageURL}invite` (نسخة `2025090101`) |
| 70 | `inviteFriend` | `2013070901` | `{storageURL}inviteFriend` (نسخة `2013070901`) |
| 71 | `jiangxing` | `2019071601` | `{storageURL}jiangxing` (نسخة `2019071601`) |
| 72 | `junhuo` | `2015031001` | `{storageURL}junhuo` (نسخة `2015031001`) |
| 73 | `laboratory` | `2024061701` | `{storageURL}laboratory` (نسخة `2024061701`) |
| 74 | `lantern` | `2014042201` | `{storageURL}lantern` (نسخة `2014042201`) |
| 75 | `lanternFestival` | `2020100601` | `{storageURL}lanternFestival` (نسخة `2020100601`) |
| 76 | `leader` | `2013052202` | `{storageURL}leader` (نسخة `2013052202`) |
| 77 | `levelup` | `2013120901` | `{storageURL}levelup` (نسخة `2013120901`) |
| 78 | `link` | `2013120201` | `{storageURL}link` (نسخة `2013120201`) |
| 79 | `login` | `2015031801` | `{storageURL}login` (نسخة `2015031801`) |
| 80 | `login28` | `—` | `{storageURL}login28` (نسخة `بلا نسخة`) |
| 81 | `long` | `—` | `{storageURL}long` (نسخة `بلا نسخة`) |
| 82 | `lootattack` | `—` | `{storageURL}lootattack` (نسخة `بلا نسخة`) |
| 83 | `lottery` | `2021060701` | `{storageURL}lottery` (نسخة `2021060701`) |
| 84 | `lottery2015` | `2021052401` | `{storageURL}lottery2015` (نسخة `2021052401`) |
| 85 | `lover` | `2013031201` | `{storageURL}lover` (نسخة `2013031201`) |
| 86 | `luck` | `2013040101` | `{storageURL}luck` (نسخة `2013040101`) |
| 87 | `luckCard` | `2018081401` | `{storageURL}luckCard` (نسخة `2018081401`) |
| 88 | `luckNum` | `2013040101` | `{storageURL}luckNum` (نسخة `2013040101`) |
| 89 | `luckWheel` | `2026083101` | `{storageURL}luckWheel` (نسخة `2026083101`) |
| 90 | `Luckymoney` | `—` | `{storageURL}Luckymoney` (نسخة `بلا نسخة`) |
| 91 | `Luckymoney_detail` | `2016012901` | `{storageURL}Luckymoney_detail` (نسخة `2016012901`) |
| 92 | `Luckymoney_got` | `—` | `{storageURL}Luckymoney_got` (نسخة `بلا نسخة`) |
| 93 | `Luckymoney_personal` | `—` | `{storageURL}Luckymoney_personal` (نسخة `بلا نسخة`) |
| 94 | `Luckymoney_rank` | `—` | `{storageURL}Luckymoney_rank` (نسخة `بلا نسخة`) |
| 95 | `Luckymoney_send` | `—` | `{storageURL}Luckymoney_send` (نسخة `بلا نسخة`) |
| 96 | `Luckymoney_sent` | `—` | `{storageURL}Luckymoney_sent` (نسخة `بلا نسخة`) |
| 97 | `lvgift` | `2022110101` | `{storageURL}lvgift` (نسخة `2022110101`) |
| 98 | `magneticRotary` | `2021091801` | `{storageURL}magneticRotary` (نسخة `2021091801`) |
| 99 | `may` | `2017082201` | `{storageURL}may` (نسخة `2017082201`) |
| 100 | `medal` | `2022071201` | `{storageURL}medal` (نسخة `2022071201`) |
| 101 | `month` | `2023101001` | `{storageURL}month` (نسخة `2023101001`) |
| 102 | `moon` | `—` | `{storageURL}moon` (نسخة `بلا نسخة`) |
| 103 | `msg` | `—` | `{storageURL}msg` (نسخة `بلا نسخة`) |
| 104 | `nationalDay` | `2017092601` | `{storageURL}nationalDay` (نسخة `2017092601`) |
| 105 | `newPlayer` | `—` | `{storageURL}newPlayer` (نسخة `بلا نسخة`) |
| 106 | `newyear` | `2020101201` | `{storageURL}newyear` (نسخة `2020101201`) |
| 107 | `novicePacks` | `—` | `{storageURL}novicePacks` (نسخة `بلا نسخة`) |
| 108 | `old` | `2014090201` | `{storageURL}old` (نسخة `2014090201`) |
| 109 | `openbox` | `—` | `{storageURL}openbox` (نسخة `بلا نسخة`) |
| 110 | `openServer` | `2016050601` | `{storageURL}openServer` (نسخة `2016050601`) |
| 111 | `payback` | `—` | `{storageURL}payback` (نسخة `بلا نسخة`) |
| 112 | `paygift` | `2020081001` | `{storageURL}paygift` (نسخة `2020081001`) |
| 113 | `poker` | `2014052901` | `{storageURL}poker` (نسخة `2014052901`) |
| 114 | `popular` | `—` | `{storageURL}popular` (نسخة `بلا نسخة`) |
| 115 | `preview` | `2026102601` | `{storageURL}preview` (نسخة `2026102601`) |
| 116 | `priceOff` | `2022121301` | `{storageURL}priceOff` (نسخة `2022121301`) |
| 117 | `pumpkin` | `2013031901` | `{storageURL}pumpkin` (نسخة `2013031901`) |
| 118 | `purple` | `—` | `{storageURL}purple` (نسخة `بلا نسخة`) |
| 119 | `PVP0` | `2013062401` | `{storageURL}PVP0` (نسخة `2013062401`) |
| 120 | `qgift` | `—` | `{storageURL}qgift` (نسخة `بلا نسخة`) |
| 121 | `qiqi` | `2014110401` | `{storageURL}qiqi` (نسخة `2014110401`) |
| 122 | `recharge` | `2014061702` | `{storageURL}recharge` (نسخة `2014061702`) |
| 123 | `rechargeRank` | `2023062501` | `{storageURL}rechargeRank` (نسخة `2023062501`) |
| 124 | `recommend` | `—` | `{storageURL}recommend` (نسخة `بلا نسخة`) |
| 125 | `regionCountryIcons` | `—` | `{storageURL}regionCountryIcons` (نسخة `بلا نسخة`) |
| 126 | `regressionAward` | `—` | `{storageURL}regressionAward` (نسخة `بلا نسخة`) |
| 127 | `rotaryTable` | `2021091801` | `{storageURL}rotaryTable` (نسخة `2021091801`) |
| 128 | `sad` | `2013050702` | `{storageURL}sad` (نسخة `2013050702`) |
| 129 | `school` | `—` | `{storageURL}school` (نسخة `بلا نسخة`) |
| 130 | `score` | `—` | `{storageURL}score` (نسخة `بلا نسخة`) |
| 131 | `secret` | `2012122701` | `{storageURL}secret` (نسخة `2012122701`) |
| 132 | `seven` | `2013122301` | `{storageURL}seven` (نسخة `2013122301`) |
| 133 | `sevenDays` | `2019092401` | `{storageURL}sevenDays` (نسخة `2019092401`) |
| 134 | `shiming` | `2016031101` | `{storageURL}shiming` (نسخة `2016031101`) |
| 135 | `sns` | `2014051301` | `{storageURL}sns` (نسخة `2014051301`) |
| 136 | `soul` | `2021080201` | `{storageURL}soul` (نسخة `2021080201`) |
| 137 | `specialRight` | `2017042801` | `{storageURL}specialRight` (نسخة `2017042801`) |
| 138 | `star` | `2022112901` | `{storageURL}star` (نسخة `2022112901`) |
| 139 | `strategyBox` | `2017120501` | `{storageURL}strategyBox` (نسخة `2017120501`) |
| 140 | `strike` | `—` | `{storageURL}strike` (نسخة `بلا نسخة`) |
| 141 | `superBloodyBattle` | `—` | `{storageURL}superBloodyBattle` (نسخة `بلا نسخة`) |
| 142 | `superRecruitCard` | `2023110101` | `{storageURL}superRecruitCard` (نسخة `2023110101`) |
| 143 | `sword` | `2013070901` | `{storageURL}sword` (نسخة `2013070901`) |
| 144 | `tanbao` | `2015042101` | `{storageURL}tanbao` (نسخة `2015042101`) |
| 145 | `tanks` | `—` | `{storageURL}tanks` (نسخة `بلا نسخة`) |
| 146 | `tanksBox` | `2022120601` | `{storageURL}tanksBox` (نسخة `2022120601`) |
| 147 | `teach` | `2024010201` | `{storageURL}teach` (نسخة `2024010201`) |
| 148 | `threeDays` | `—` | `{storageURL}threeDays` (نسخة `بلا نسخة`) |
| 149 | `timeLimit` | `2024061901` | `{storageURL}timeLimit` (نسخة `2024061901`) |
| 150 | `timelimitGiving` | `—` | `{storageURL}timelimitGiving` (نسخة `بلا نسخة`) |
| 151 | `timelimitUp` | `2019052301` | `{storageURL}timelimitUp` (نسخة `2019052301`) |
| 152 | `topupGift` | `2025011701` | `{storageURL}topupGift` (نسخة `2025011701`) |
| 153 | `twice` | `—` | `{storageURL}twice` (نسخة `بلا نسخة`) |
| 154 | `UniteRegionGift` | `2020010801` | `{storageURL}UniteRegionGift` (نسخة `2020010801`) |
| 155 | `upgrade` | `—` | `{storageURL}upgrade` (نسخة `بلا نسخة`) |
| 156 | `vip` | `2016112201` | `{storageURL}vip` (نسخة `2016112201`) |
| 157 | `vipAward` | `2022102101` | `{storageURL}vipAward` (نسخة `2022102101`) |
| 158 | `vipDemand` | `2018011101` | `{storageURL}vipDemand` (نسخة `2018011101`) |
| 159 | `vipGift` | `2013090301` | `{storageURL}vipGift` (نسخة `2013090301`) |
| 160 | `weaponShop` | `—` | `{storageURL}weaponShop` (نسخة `بلا نسخة`) |
| 161 | `winner` | `—` | `{storageURL}winner` (نسخة `بلا نسخة`) |
| 162 | `words` | `2013062501` | `{storageURL}words` (نسخة `2013062501`) |
| 163 | `workmanshipTip` | `—` | `{storageURL}workmanshipTip` (نسخة `بلا نسخة`) |
| 164 | `xiangou` | `2016040502` | `{storageURL}xiangou` (نسخة `2016040502`) |
| 165 | `youli` | `2013121703` | `{storageURL}youli` (نسخة `2013121703`) |
