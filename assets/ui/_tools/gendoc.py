import json, collections, csv, os
recs = json.load(open('/tmp/pkg/assets/ui/manifest.json'))
for r in recs:
    r.setdefault('name', r.get('sym'))
    r.setdefault('top', r.get('top_container') or r.get('top') or '')
    r['width'] = r.get('width', r.get('w')); r['height'] = r.get('height', r.get('h'))
    r['char_id'] = r.get('char_id', r.get('cid')); r['swf_tag'] = r.get('swf_tag', r.get('tag'))
    r['container_path'] = r.get('container_path') or r.get('pathstr') or ''
panels = json.load(open('/tmp/pkg/assets/ui/layout/dll-panels.json'))
cnt = collections.Counter(r['category'] for r in recs)
bytes_by = collections.Counter()
for r in recs: bytes_by[r['category']] += r['bytes']
tops = collections.Counter(r['top'] or '(بدون حاوية)' for r in recs)
containers = collections.Counter()
for r in recs:
    for part in (r['container_path'] or '').split(' > '):
        if part and not part.startswith(('sprite','shape')):
            containers[part] += 1


def rows_for(cat):
    return [r for r in recs if r['category']==cat]

def order(rs):
    return sorted(rs, key=lambda r: (0 if r.get('name') else 1, (r.get('name') or '').lower(), r['cid']))

def tbl(rs, limit=None, extra=False):
    rs = order(rs)
    out = ['| # | الملف | الاسم الأصلي | المقاس | الحاوية في الأصل | الحجم |','|---|---|---|---|---|---|']
    for i,r in enumerate(rs[:limit] if limit else rs, 1):
        nm = r['name'] or '—'
        out.append('| %d | `%s` | %s | %d×%d | %s | %d بايت |' % (
            i, os.path.basename(r['out_path']), nm, r['width'], r['height'],
            (r['container_path'] or '—').replace('|','/'), r['bytes']))
    return '\n'.join(out)

frames = sorted(rows_for('window-frame'), key=lambda r: (r['name'] or ''))
hudtop = rows_for('hud-top')
hudbot = rows_for('hud-bottom')
bars = rows_for('bars'); icons = rows_for('icons'); btns = rows_for('buttons')
cards = rows_for('cards'); pop = rows_for('popups'); pans = rows_for('panels')
ranks = rows_for('ranks'); screens = rows_for('screens'); ev = rows_for('event-art')
fx = rows_for('fx'); ind = rows_for('indicators'); misc = rows_for('misc'); un = rows_for('unassigned')
loading = rows_for('loading')

total = len(recs); total_bytes = sum(r['bytes'] for r in recs)
container_table = '\n'.join('| `%s` | %d |' % (k, v) for k, v in containers.most_common(45))
cat_table = '\n'.join('| `%s/` | %d | %.1f ميجا |' % (c, cnt[c], bytes_by[c]/1e6)
                      for c in sorted(cnt, key=lambda c:-cnt[c]))
top_table = '\n'.join('| %s | %d |' % (k,v) for k,v in tops.most_common(25))
elems = sum(len(p['elements']) for p in panels)
with_elems = sum(1 for p in panels if p['elements'])
src_names = set()
import re
for p in panels:
    for e in p['elements']:
        s = e.get('src')
        if s: src_names.add(s)

doc = f"""# أصول واجهة «نداء الحرب» — مستخرجة من ملفات اللعبة نفسها

**تاريخ:** 2026-12-18 · **المصدر:** `source/client.swf` (+ `source/dll.xml` و`source/config.xml`) · **الحالة:** مستخرج ومفهرس ومتحقَّق منه.

الأصول دي **مش رسومات من عندنا**. كل ملف هنا اتشال من جوّه ملف اللعبة الأصلي بمعرّفه
وباسمه الأصلي كما هو مكتوب في الملف (`SymbolClass`)، والفهرس بيقول كل ملف خرج من أي
حاوية في الأصل.

## الخلاصة

| البند | الرقم |
|---|---|
| ملفات صور مستخرجة | **{total}** |
| إجمالي الحجم | **{total_bytes/1e6:.1f} ميجا** |
| منها باسم أصلي مباشر من `SymbolClass` | **{sum(1 for r in recs if r['name'])}** |
| منها بلا اسم مباشر (اتسمّى باسم حاويته + رقم حرفه) | **{sum(1 for r in recs if not r['name'])}** |
| حاويات (شاشات/لوحات/كليبات) اتحددت من الشجرة | **{len([k for k in tops if k!='(بدون حاوية)'])}** |
| بانل تخطيط في `dll.xml` | **{len(panels)}** |
| عناصر واجهة موصوفة بمكان ومقاس بالبكسل | **{elems}** |
| ملفات فشلت في التحقق | **0** |

## ١) المصادر اللي افحصت

| الملف | الحجم | إيه ده | SHA-256 |
|---|---|---|---|
| `source/client.swf` | 12,120,873 | اللعبة الرئيسية (CWS/zlib · SWF v11 · 21,120,610 بعد الفك · 950×730 · 40fps) — **كل أصول الواجهة جوه** | `9b88ec28…2ec3` |
| `source/cdn/flash/RedWar_2026103001.swf` | 12,120,873 | **نفس الملف بالبايت** (نفس البصمة) — مش مصدر تاني | `9b88ec28…2ec3` |
| `source/dll.xml` | 398,598 | تعريف **{len(panels)} بانل** واجهة: مكان ومقاس كل عنصر بالبكسل + نصه | `3572cc1c…c315` |
| `source/config.xml` | 38,938 | إعدادات التطبيق + **382 موديول أصول** (لغة/خطوط/جداول) | `abe97a13…f425` |
| `source/maps/PVEBattleMap.swf` | 64,019 | خريطة PVE — صورة واحدة، مفيش أصول واجهة | — |
| `source/maps/GuildBattleMap.swf` | 531,914 | خريطة حرب التحالفات — ٢٣ صورة أرضية/خريطة، مفيش واجهة | — |
| `source/cdn/flash/Fonts_zh_CN_2026102701.swf` | 1,046,284 | خطوط صينية (٢ خط) — **مفيش خط عربي** | — |

## ٢) طريقة الاستخراج (قابلة للتكرار)

1. فك ضغط SWF (CWS → zlib) وقراءة الـtags بالتسلسل.
2. استخراج الصور من تاجات `DefineBitsJPEG2` (19) · `DefineBitsJPEG3` (523) · `DefineBitsLossless2` (542) · `DefineBitsLossless` (12) = **{total}** صورة.
3. الأسماء الأصلية من `SymbolClass` (700 رمز).
4. شجرة الحاويات: قراءة `DefineSprite` + `PlaceObject2/3`، وربط كل صورة بالشكل (`DefineShape`) اللي بيستخدمها كتعبئة (`FILLSTYLE` نوع 0x40–0x43)، ومن الشكل لأبوه لحد الجذر ⇒ مسار مثل `ShopPanel_Clip > … > shape`.
5. التخطيط: `dll.xml` → JSON/CSV بمكان ومقاس كل عنصر.
6. تحقق: كل ملف PNG اتفتح تاني واتقاس مقاسه (0 أخطاء).

السكربتات في `assets/ui/_tools/` (swflib.py · extract.py · spritemap.py · shapes.py · build.py).

## ٣) توزيع الأصول

| المجلد | عدد | حجم |
|---|---|---|
{cat_table}

## ٣-ب) الحاويات اللي اتغطّت (الشاشات/اللوحات اللي منها أصول)

| الحاوية في الأصل | عدد الأصول |
|---|---|
{container_table}

## ٣-ج) الشاشات/العناصر المطلوبة: موجود ولا لأ

| المطلوب | الحاوية/الدليل في الملف | الحالة | عدد |
|---|---|---|---|
| شريط الموارد (HUD علوي) | `UI_TOP_CLIP` | **موجود** | {len(hudtop)} |
| الشريط السفلي | `UI_BOTTOM_CLIP` | **موجود** | {len(hudbot)} |
| إطارات اللوحات | `frame_*` | **موجود** | {len(frames)} |
| أزرار | `Button` · `*Buttom_CLIP` · `button*_CLIP` | **موجود** | {len(btns)} |
| أيقونات | `icon*` · `*ICON_CLIP` · `iconCredits` | **موجود** | {len(icons)} |
| كروت بناء/وحدات | `building_button_back` · `BUILDINGBUTTON_CLIP` · `UnitIcon*` · `ResourceCost` | **موجود** | {len(cards)} |
| مؤشرات وعلامات تحديد | `*mark*` · `*arrow*` · `*select*` | **موجود** | {len(ind)} |
| بارات (صحة/تقدم/موارد) | `bmp_healthbar*` · `bmp_progressbar*` · `resourcebarPercent` | **موجود** | {len(bars)} |
| نهاية معركة | `popup_attackend_CLIP` · `BATTLEFILED_REPORT` · `BATTLEREWARDITEM_CLIP` | **موجود** | {sum(1 for r in recs if any(k in r['container_path'] for k in ('attackend','BATTLEFILED','BATTLEREWARD','BATTLEVALUE')))} |
| لوحات (متجر/بنك أسلحة/حقيبة/دردشة…) | `ShopPanel_Clip` · `WeaponCenterPanel_CLIP` · `BagPanel_Clip` · `Chat_panel` … | **موجود** | {len(pans)} |
| بوب-أب (تأكيد/خطأ/مكافأة/ترقية…) | `popup_*` · `*POPUP_CLIP` | **موجود** | {len(pop)} |
| خلفيات | `frame_bg_green` · `frame_bg_red` · فن الأحداث | **موجود جزئيًا** (مفيش خلفية شاشة كاملة) | {len(ev)+2} |
| شعار (Logo) | — | **مش موجود** | 0 |
| خط عربي | — | **مش موجود** | 0 |
| شاشة تحميل كصورة | سبريتات `mcLoading` بس | **مش موجود** | 0 |

## ٤) الإطارات — قالب اللوحة الموحّد ({len(frames)} أصل)

دي **نفس** قالب النافذة اللي كان مقاس في الفيديوهات، بس هنا من الملف مباشرة بالأسماء الأصلية:

{tbl(frames)}

مقاسات مهمة: الإطار العريض `frame_top` 388×23 · الجانبي 118×158 · أزرار علوية 30×31 ·
`frame_bg_green` 604×396 و`frame_bg_red` 603×396 = **أرضية اللوحة الداخلية**.

## ٥) شريط الموارد (HUD علوي) — {len(hudtop)} أصل

{tbl(hudtop, 30)}

> الباقي ({max(0,len(hudtop)-30)}) في `assets/ui/hud-top/`. من اللي اتشاف: قطع شريط الموارد،
> أزرار الزاوية (توسيع/سهم/مساعدة/إعدادات)، حبوب الخبرة، أيقونات الباف، شرائح `+100%`/`+200%`،
> شريط `+` (زر شراء)، و`VS` و`决战` (شاشة بدء المعركة).

## ٦) الشريط السفلي — {len(hudbot)} أصل

{tbl(hudbot)}

## ٧) البارات — {len(bars)} · الأيقونات — {len(icons)} · الأزرار — {len(btns)}

### البارات
{tbl(bars)}

### الأيقونات
{tbl(icons)}

### الأزرار (أول ٢٥ من {len(btns)})
{tbl(btns, 25)}

## ٨) كروت البناء/الوحدات والتكاليف — {len(cards)}

{tbl(cards, 25)}

## ٩) البوب-أب — {len(pop)} · اللوحات — {len(pans)}

### البوب-أب (أول ٢٥)
{tbl(pop, 25)}

### اللوحات (أول ٢٥ من {len(pans)})
{tbl(pans, 25)}

## ١٠) رتب/ميداليات — {len(ranks)} · مؤشرات — {len(ind)} · مؤثرات — {len(fx)}

الرتب: {len(ranks)} شارة 48×40 (المستويات من الأزرق للأحمر) + `Beyong_Title`.

## ١١) الشاشات والخلفيات الكبيرة — {len(screens)}

{tbl(screens)}

> **مهم:** أكبر الصور في الملف مش خلفيات شاشات، دي **فن أحداث** (كيك أعياد ميلاد اللعبة، {len(ev)} صورة)
> وخلفيات صناديق رسائل. **مفيش خلفية شاشة رئيسية ولا شعار ولا شاشة تحميل كصورة في `client.swf`.**

## ١٢) أصول بلا اسم ولا حاوية — {len(un)}

أصول مستخرجة سليمة بس مفيش في الملف أي ربط بيقول بتتستخدم فين (مش مربوطة بشكل ولا سبريت).
مسجّلة كده ومش مخمّنة: {', '.join('`%s`' % os.path.basename(r['out_path']) for r in un[:10])} …

## ١٣) التخطيط من `dll.xml` — {len(panels)} بانل · {elems} عنصر

| البند | الرقم |
|---|---|
| بانلات | {len(panels)} |
| بانلات فيها عناصر | {with_elems} |
| عناصر | {elems} |
| أسماء ملفات SWF خارجية مستخدمة كأصول للعناصر | {len(src_names)} |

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
| `assets/ui/manifest.csv` | فهرس {total} صف: المسار · الاسم · المقاس · الحاوية · المعرّف · التاج · البصمة · الحجم |
| `assets/ui/manifest.json` | نفس الفهرس JSON (فيه مسار الحاوية كامل) |
| `assets/ui/layout/dll-panels.json` · `.csv` | تخطيط {len(panels)} بانل و{elems} عنصر |
| `assets/ui/_tools/` | سكربتات الاستخراج |
"""
open('/tmp/pkg/docs/ui-assets.md','w').write(doc)
print('doc bytes', len(doc), 'frames', len(frames), 'hudtop', len(hudtop), 'panels', len(panels))
