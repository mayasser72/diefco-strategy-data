# شجرة شاشات الواجهة من `dll.xml`

## مسارات المصدر والمخرج

| البند | المسار |
|---|---|
| الملف الخام | `source/dll.xml` (398,598 بايت · 385 `<panel>`) |
| المخرج | `docs/analysis/ui-panels.md` + `data/ui-panels.csv` |
| الأمر | `docs/analysis/scripts/README.md` §4 (regex لإن الملف فيه `&#x000A;` بيكسر XML الصارم) |
| ملفات اتولدت | `data/ui-panels.csv` (385 صف × 15 عمود) |

## أرقام

| القياس | القيمة |
|---|---|
| عدد `<panel>` | **385** |
| أرقام تعريف فريدة | **347** |
| أرقام تعريف مكررة | **26** (نفس الشاشة معرّفة أكتر من مرة — نسخ لمنصات/مواسم) |
| فيها `<view src>` (كلاش) | **95** |
| فيها `<data>` بمحتوى | **381** |
| فيها نافذة وقت `<pushtime>` | **367** |
| بدون اسم | **5** |
| أنواع `<topbtn type>` | bitmap (الغالب) + قيم أخرى |

**أكثر أرقام تعريف مكررة:** `openServerCredit` · `openServerLogin` · `wheel` · `wheelBuy` · `enlist` · `hongbao` · `jiangxing` · `hunt` · `vipBox` · `lvgift` · `month` · `soul`

## بنية كل لوحة (الأعمدة في `data/ui-panels.csv`)

`panel_id` · `name` · `width` · `height` · `close` · `frame` · `button` · `view_src` · `topbtn_flag` · `topbtn_type` · `push_start` · `push_end` · `data_children` · `n_data_children`

**دلالة الحقول:** `view src` = اسم الكلاش اللي بيترسم جوه الشاشة · `<data>` = شروط الظهور والأزرار (`topbtn flag` = نوع النشاط، `pushtime` = نافذة التواريخ) · `button="true"` = الشاشة بتظهر كزرار في الشريط.

## مثال (أول 8 لوحات)

| id | الاسم | view src | زر |
|---|---|---|---|
| `giveSend` | — | `give` | false |
| `vipGift` | — | `vipGift` | false |
| `wishSend` | — | `give` | false |
| `lanternSend` | — | `give` | false |
| `activity` | 活动及公告 | `—` | true |
| `qqvip` | 会员礼包 成为会员用户可独享以下特权： 1、充值勋章八折优惠。 2、10分钟内生 | `—` | true |
| `luckymoney` | 公会红包 | `—` | true |
| `yellow` | 黄钻礼包 成为黄钻用户可独享以下特权： 1、充值勋章八折优惠。 2、10分钟内生 | `—` | true |

**ملاحظة:** `dll.xml` بيوصف **الأنشطة واللوحات المنبثقة** أكتر من الشاشات الأساسية؛ الشاشات الأساسية كلاسات في الـSWF (`assets_fla` 65 · `all_fla` 21 · أسماء مباشرة 501).
