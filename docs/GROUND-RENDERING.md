# كيف ترسم اللعبة الأصلية الأرضية — تحليل من الكود

**المصدر:** `source/client.swf` (١٢٬١٢٠٬٨٧٣ بايت) مفكوك بـffdec.
**الكلاس المسؤول:** `vyny.MAP` — `out_c01/scripts/vyny/MAP.as` (٩٬٤٤٠ سطر).
**التاريخ:** ١٨ ديسمبر ٢٠٢٦.

---

## ١) الخلاصة في سطر واحد

**الأرضية **مش متبلّطة ومش متولّدة**. هي **صورة واحدة كبيرة مرسومة مسبقًا** لكل خريطة، بتتحمّل من SWF منفصل وتتحط في `BitmapData` بمقاس الخريطة بالظبط.**

**مفيش:** خوارزمية تبليط · نويز (perlin/value) · أوزان احتمالية · hash بالخانة · seed · اختيار عشوائي.
**في:** `new BitmapData(width, height, true, 4289377201)` ثم `this.cyto.draw(param1)` — نسخ صورة واحدة جاهزة.

---

## ٢) الكود — بالحرف

### أ) إنشاء سطح الأرض بمقاس ثابت لكل وضع
`MAP.as` — المتغير `cyto:BitmapData` معلَن في السطر **١٨٦**:
```as3
private var cyto:BitmapData;                                        // سطر 186
```

والإنشاء بيتكرر حسب وضع الخريطة:
```as3
this.cyto = new BitmapData(1900,1536,true,4289377201);   // سطر 447
g = _GROUND.addChild(new Bitmap(this.teze())) as Bitmap;  // سطر 448
```
```as3
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 474
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 533
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 1213
this.cyto = new BitmapData(3242,2000,true,4289377201);   // سطر 1511
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 1781
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 1905
this.cyto = new BitmapData(3242,2000,true,4289377201);   // سطر 1929
this.cyto = new BitmapData(3242,2000,true,4289377201);   // سطر 1996
this.cyto = new BitmapData(4000,2000,true,4289377201);   // سطر 2029
```
**`4289377201` = `0xFFA0A0A1`** — لون تعبئة مبدئي (رمادي شبه شفاف). **[استنتاج: ده لون الخلفية قبل تحميل الصورة، مش لون الأرض.]**

### ب) `teze()` — الدالة اللي بترجّع سطح الأرض
`MAP.as` سطر **٩٤١٦**:
```as3
private function teze(param1:BitmapData = null) : BitmapData
{
   ...
   this.cyto.draw(param1);      // سطر 9433
   ...
   return this.cyto;            // سطر 9436
}
```
**⇒ الدالة دي **بتنسخ صورة واحدة** (`param1`) على `cyto`. مفيش حلقة تبليط، مفيش `for x`/`for y`، مفيش `copyPixels` متكرر.**

### ج) من فين بتيجي الصورة — بأسمائها
`MAP.as` — `LoaderMax.getContent("<name>")` ثم `_GROUND.addChild(...)`:

| الخريطة | السطر | الكود |
|---|---|---|
| `GVGBattleMap` | 485 | `if(LoaderMax.getContent("GVGBattleMap") != null)` |
| `PVEBattleMap` | 1219 · 9185 | `LoaderMax.getContent("PVEBattleMap") as ContentDisplay` |
| `guildBattleMap` | 1259 | `LoaderMax.getContent("guildBattleMap")` |
| `countryMap` | 1585 · 9133 | `LoaderMax.getContent("countryMap")` |
| `RegionCountryMap` | 1835 · 9166 | `LoaderMax.getContent("RegionCountryMap")` |
| `GVEMap` | 1935 | `LoaderMax.getContent("GVEMap")` |
| `GVGMap` | 2004 | `LoaderMax.getContent("GVGMap")` |

**والتركيب — سطر ٩١٨٦–٩١٨٩:**
```as3
qibawuhu = _GROUND.addChild(_loc2_.rawContent as DisplayObject) as MovieClip;
qibawuhu.x = -qibawuhu.width * 0.5;
qibawuhu.y = -qibawuhu.height * 0.5;
```
**⇒ الأرض **بتتحط مركزية**: `x = -width/2` و`y = -height/2`. ده كل «التموضع» اللي في الكود.**

---

## ٣) مقاسات الأرض لكل وضع

| الوضع | مقاس `BitmapData` | عدد المرات |
|---|---|---|
| GVGBattle | **1900 × 1536** | ١ |
| PVEBattle · RegionCountry · GVE · GVG | **4000 × 2000** | ٦ |
| countryMap | **3242 × 2000** | ٣ |
| (وضع إضافي) | **3200 × 1800** | ١ |

---

## ٤) الشجر والحجر والشجيرات — **مش في الكود ولا في الصور**

**بحثت في ١٬١٢٩ صورة مفكوكة من `client.swf` بفلتر لوني (أخضر ≥ ٢٢٪ + شفافية) → ٢٢ مرشح، بصّيت عليهم كلهم: مفيش شجرة واحدة.**
**وبحثت في الـconstant pool بتاع الـSWF عن أسماء إنجليزية (`tree · rock · stone · bush · plant · wood · forest · deco · prop`): **صفر**.**
**وبحثت في `data/asset-symbols.csv` (٧٠٠ رمز): مفيش غير `Stone_Light` (char id 4365).**

**⇒ الزخارف **مش أصول نقطية في `client.swf`**. أقرب تفسيرين، والاتنين مش مثبتين:**
1. **مرسومة جوّه صورة الخلفية الكبيرة** نفسها (لو كده، مفيش سبرايتات نفصلها أصلًا).
2. **أشكال متجهة (vector shapes) في الـSWF** — حاولت أصدّرها بـ`-export shape` على `client.swf` و**السكربت قعد ١٠٠ ثانية وطلع **صفر ملف** (اتقطع بالمهلة).**

**[استنتاج] الأرجح (١):** لأن الكود بيحط صورة خلفية واحدة لكل خريطة، والشجر في اللقطة بيقع بنفس إضاءة الأرض وظلالها.

---

## ٥) حواف الخريطة

**مفيش:** لا بلاطة حافة · لا جدار · لا صف زخارف.
**الدليل:** كل الأرض صورة واحدة بمقاس ثابت، والكود بيحطها مركزية. **مفيش أي كود بيرسم حدود.**
**والـ١١ بلاطة (١٥٠×١٠٠) مش هي أرضية الخريطة** — دي **مجموعة بلاطات منفصلة**، ومفيش في الكود أي استدعاء ليها بالأرقام (`107`…`175` مش موجودة في `MAP.as` ولا في `MapRoomCell.as`).

---

## ٦) يعني إيه ده للمشروع

**الشكل اللي في اللقطة الأصلية مش «تبليط ناجح» — ده **صورة واحدة**. عشان نوصّل نفس الشكل:**
- **إما** نستخدم صور الخلفية الأصلية نفسها (`4000×2000` · `1900×1536` — موجودة في `source/maps/`).
- **أو** نرسم خلفية واحدة كبيرة بنفس المقاسات، بدل تبليط ١٥٠×١٠٠.

**والتبليط هو سبب «الرقع الفاتحة والغامقة» اللي محمد شافها** — لأن البلاطات الستة مختلفة في اللون، والتبليط بيخلّي الفرق بارز. **الأصل مفيهوش الفرق ده لأنه مش متبلّط.**

---

## ٧) الأرضيات الأصلية — اتلاقت كلها (تحديث)

**في الـSWF المضغوط (بعد فك zlib) ٩ مسارات أرضية في `imageLoad/`:**

| الملف | الصيغة الحقيقية | المقاس | إيه هي |
|---|---|---|---|
| `large_ground.jpg` | JPEG | 4000×2000 | **أرضية عشبية + ممرات ترابية — القاعدة الافتراضية** |
| `large_groundB.jpg` | JPEG | 4000×2000 | ثلج |
| `large_groundC.jpg` | JPEG | 4000×2000 | ثلج + أشجار صنوبر على الحواف |
| `large_groundD.jpg` | JPEG | 4000×2000 | خرسانة/مدينة |
| `large_groundE.jpg` | **PNG** | 4000×2000 | شاطئ رملي + بحر + نخيل |
| `large_groundF.jpg` | **PNG** | 4000×2000 | خريف/حصاد |
| `large_groundG.png` | PNG | 4000×2000 | جليد/كريستال |
| `large_groundH.png` | PNG | 4000×2000 | حديقة + أزهار كرز |
| `large_groundI.png` | PNG | 4000×2000 | بحيرة استوائية |

**⚠️ `large_groundE.jpg` و`large_groundF.jpg` امتدادهم `.jpg` لكن **محتواهم PNG** (magic bytes `89 50 4E 47`). لازم يُتعاملوا كـPNG.**
**المصدر:** `https://redwar-cdn.sincetimes.com/100616028/res/20120522/imageLoad/<name>` — كلهم رجعوا ٢٠٠.
**مكانهم في الريبو:** `source/maps/base-ground/` + `base-ground-index.csv`.

**⇒ **الشجر والحجر والطرق مرسومين جوّه الصور دي**، مش سبرايتات منفصلة. وده اللي بيأكد إن مفيش زخارف منفصلة في الداتا.

---

## ٨) الأرضية بتتغير إزاي؟ — من الكود، بدليل

**الدالة المسؤولة:** `tajuv.Gacimyfow.volaro()` — `m_01/scripts/tajuv/Gacimyfow.as` سطر **٨٩٧**.
**بترجّع مسار الصورة بناءً على `this.use_type`:**

```as3
public static const TYPE_UNKNOWN:int = 0;   // سطر 25
public static const TYPE_NORMAL:int  = 1;   // سطر 27
public static const TYPE_WINTER:int  = 2;   // سطر 29
public static const TYPE_SPRING:int  = 3;   // سطر 31
public static const TYPE_STAR:int    = 4;   // سطر 33
public static const riwolyci:int = 10001;   // سطر 35
public static const byhaki:int   = 10002;   // سطر 37
public static const zajez:int    = 10003;   // سطر 39
public static const mikeparu:int = 10004;   // سطر 41
public static const qaf:int      = 10005;   // سطر 87
```

| `use_type` | الصورة | السطر |
|---|---|---|
| `TYPE_STAR` = 4 | `large_groundD.jpg` (خرسانة/مدينة) | ٩٢٢ |
| `TYPE_SPRING` = 3 | `large_groundC.jpg` (تلج + صنوبر) | ٩٣٩ |
| `TYPE_WINTER` = 2 | `large_groundB.jpg` (تلج) | ٩٧١ |
| `riwolyci` = 10001 | `large_groundE.jpg` (شاطئ) | ٩٦٠ |
| `byhaki` = 10002 | `large_groundG.png` (جليد) | ١٠٠٩ |
| `zajez` = 10003 | `large_groundF.jpg` (خريف) | ٩٧٩ |
| `mikeparu` = 10004 | `large_groundH.png` (حديقة) | ١٠٢٨ |
| `qaf` = 10005 | `large_groundI.png` (بحيرة) | ١٠٤٨ |
| **أي حاجة تانية (٠ · ١)** | **`large_ground.jpg` (العشب الافتراضي)** | **١٠٤٥** |

### مين بيحدد `use_type`؟ — **اللاعب، ومحفوظ**
```as3
GLOBAL.syjavok("mapuse_flag", selectedType);   // Kybohy.as سطر 821
this.sceneInfo.use_type = selectedType;        // Kybohy.as سطر 826
```
```as3
GLOBAL.syjavok("mapuse_flag", Gacimyfow.TYPE_STAR);   // Lydagozy.as سطر 363
BASE.ownSceneInfo.use_type = Gacimyfow.TYPE_STAR;     // Lydagozy.as سطر 366
```
**`syjavok` = دالة حفظ إعدادات، والمفتاح اسمه `mapuse_flag`.** يعني **اختيار اللاعب بيتخزن ويرجع.**

### و`large_ground.jpg` هي الافتراضي في `MAP.as`
```as3
ImageCache.GetImageWithCallBack("imageLoad/large_ground.jpg", this.totelo, true, 1, "", [g]);  // MAP.as سطر 2413
```

### الإجابة النهائية
**الأرضية **مش بتتغير مع الوقت ولا الفصول تلقائيًا**. هي **اختيار محفوظ للاعب** (`mapuse_flag`) من قائمة أشكال، والافتراضي `large_ground.jpg`.
**`TYPE_SPRING` و`TYPE_WINTER` أسماء **ثيمات في القائمة**، مش مواسم بتتغير لوحدها — الكود بيقارن رقم ثابت، ومفيش أي قراءة لتاريخ أو شهر.**
**بحثت في كل السكربتات عن `season · spring · winter · autumn · summer · festival · 季节 · 圣诞` — اللي ظهر منها كله أسماء **أنشطة/واجهات** (شجرة كريسماس · مهرجان)، مفيش أي واحد بيختار صورة الأرضية.**

---

## ٩) ليه ٩ نماذج؟ — شرط الفتح بمدة (تصحيح)

**⚠️ تصحيح على القسم ٨:** قلت «مفيش أي قراءة لتاريخ». **ده غلط.** التاريخ موجود — بس **مش في اختيار الصورة، في **شرط الفتح**.**

### `huhevel(type)` — دالة الفتح · `Gacimyfow.as` سطر ٥٢٧
```as3
public function huhevel(param1:int) : Boolean {
   if(IS_TEST) return true;                              // وضع الاختبار: كله مفتوح
   if(param1 == TYPE_NORMAL) return true;                // العادي دايمًا متاح
   if(param1 == TYPE_WINTER) {
      if(this.nykysut > 0)
         if(Posijacig.gaf(GLOBAL.Timestamp()*1000, null, new Date(this.nykysut*1000)))
            return true;                                  // سطر 577-590
   }
   if(param1 == TYPE_SPRING) { /* نفس النمط بـ pynirudeh */ }  // سطر 632 · 682
   if(param1 == TYPE_STAR)   { /* نفس النمط بـ soh */ }        // سطر 610 · 649
   ...
}
```
**الحقول الثلاثة (سطر ٩١ · ٩٣ · ٩٥):** `public var nykysut:uint;` · `public var pynirudeh:uint;` · `public var soh:uint;`

### و`Posijacig.gaf(now, null, date)` = **فحص صلاحية زمنية**
`m_01/scripts/com/sincetimes/redwar/game/utils/Posijacig.as` سطر **١٥٣** — بيقارن `param1` (الوقت الحالي) بـ`param3` (تاريخ الانتهاء). **يعني: «لسه صالح لحد التاريخ ده».**

### ⇒ الإجابة
**الـ٩ مش ٩ خيارات دايمة. هي **بشرات بتتفتح لمدة**، والمدة محفوظة كـ**تاريخ انتهاء** في `sceneInfo`:**
| النوع | شرط الفتح |
|---|---|
| `TYPE_NORMAL` (١) — `large_ground.jpg` | **دايمًا** |
| `TYPE_WINTER` (٢) — `large_groundB` | `nykysut > 0` **و** الوقت الحالي قبل `nykysut` |
| `TYPE_SPRING` (٣) — `large_groundC` | `pynirudeh > 0` **و** الوقت قبل `pynirudeh` |
| `TYPE_STAR` (٤) — `large_groundD` | `soh > 0` **و** الوقت قبل `soh` |
| 10001–10005 | فرع منفصل في `huhevel` (`riwolyci` … `qaf`) |

**⇒ يعني الأرضيات دي **مكافآت/بشرات مؤقتة** — اللاعب بيحصل عليها لمدة، وبعد انتهاء التاريخ بترجع الافتراضية.**
**⇒ ومفيش تبديل تلقائي بالتقويم: اللاعب **لازم** يختار، والاختيار بيتحفظ في `mapuse_flag`. اللي بيتغير مع الوقت هو **الصلاحية**، مش الصورة.**

### واجهة الاختيار
**`najurima.Kybohy` (يمتد `Dutiny`) — `out_c03/scripts/najurima/Kybohy.as` (١٬١٦١ سطر).**
دوالها: `processPanel()` (سطر ٣٨) · `sceneInfo()` (٣٢٤) · `wezequkam()` (٣٢٩) · `sevyro()` (٣٩٦).
**وبتنادي `huhevel(type)` قبل ما تسمح بالاختيار — سطر ٦١٦ · ٦٣٥ · ٦٤٩.**
