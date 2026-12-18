# `equipment-master.csv` — جدول المعدات الأصلي

**التاريخ:** ٢٠٢٦-١٢-١٨ · **المصدر:** `data/tables/RedWar_equipmentData_zh_CN.tsv` (من `source/client.swf`) · **١٤٤ صفًا × ٢٩ عمودًا** · عمود `source_row` = رقم السطر في الملف.

## البنية

| العمود | المعنى |
| --- | --- |
| `id` | معرّف المعدة (10001+) |
| `name_zh` | الاسم الصيني — **المرجع** |
| `pic` | اسم ملف الصورة (`maozi1.png` …) |
| `quality` | الجودة — ٤ درجات في البيانات |
| `type` | النوع — ٦ أنواع |
| `courage` · `charm` · `strategy` · `command` | السمات الأربع (勇气 · 魅力 · 战略 · 统御) |
| `fit_infantry` · `fit_tank` · `fit_plane` · `fit_building` | الملاءمة مع كل صنف |
| `fight_point` | قوة القتال |
| `strength_limit` · `strength_effect` · `strength_base` · `strength_add_per` | منظومة التعزيز |
| `grade_limit` · `grade_add_per` · `grade4_extra` | منظومة الترقية |
| `country_id` · `same_country_count` · `same_country_effect` | أثر البلد عند تجهيز عدة قطع منه |
| `private_admiral_id` · `admiral_effect` | القائد الخاص وأثره |
| `decompose_item` · `decompose_cnt` | ما يُستخرج عند التفكيك |

## الأرقام

- **١٤٤ معدة** = **٦ أنواع × ٢٤** بالظبط.
- **الجودة:** ٣٦ في كل درجة × ٤ درجات = ١٤٤.
- **الأنواع الستة × ٢٤ = ١٤٤** — توزيع منتظم تمامًا، لا فراغ ولا تكرار.

## ⚠️ ما ليس موجودًا

- **لا ترجمة عربية.** `name_zh` هو الاسم الأصلي، وملف الـ١٧ لغة **لا يحتوي مفاتيح معدات** (مفاتيحه `building*` و`unit*` فقط).
- **قاموس الجودة غير منصوص** في هيدر هذا الجدول (بخلاف `WeaponJammerData` و`weaponComponentData` اللي فيهما قاموس صريح). راجع `quality-colors.md`.
