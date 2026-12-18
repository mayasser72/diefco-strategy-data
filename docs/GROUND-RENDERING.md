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
