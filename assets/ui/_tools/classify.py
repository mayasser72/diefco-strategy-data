import json, re, collections
rows = json.load(open('/tmp/work/rows.json'))

def san(s): return ''.join(c if (c.isalnum() or c in '-_.') else '_' for c in s)

RULES = [
 ('window-frame', lambda r: (r['sym'] or '').startswith('frame_') or 'frame_title' in r['pathstr'] or 'frame_pagenumber' in r['pathstr']),
 ('hud-top',      lambda r: 'UI_TOP_CLIP' in r['pathstr'] or r['sym'] in ('all_fla.UI_TOP_powerwarning_9',)),
 ('hud-bottom',   lambda r: 'UI_BOTTOM_CLIP' in r['pathstr']),
 ('loading',      lambda r: 'load' in (r['pathstr']+str(r['sym'])).lower() or 'PLEASEWAIT' in r['pathstr']),
 ('ranks',        lambda r: 'Beyong_Title' in r['pathstr'] or 'Grade_Star' in r['pathstr'] or 'GradeLv' in r['pathstr']),
 ('bars',         lambda r: re.search(r'bar', (r['sym'] or '')+r['pathstr'], re.I) and 'barrack' not in r['pathstr'].lower()),
 ('popups',       lambda r: 'popup' in (r['pathstr']+str(r['sym'])).lower()),
 ('cards',        lambda r: any(k in (r['pathstr']+str(r['sym'])) for k in ('UnitIcon','ResourceCost','cost_resources','building_button','BUILDINGBUTTON','mission_item','BATTLEREWARDITEM','HERO_IMG','Item_Clip','GOGOBAR_ITEM'))),
 ('panels',       lambda r: 'Panel' in r['pathstr'] or 'CLIP' in r['pathstr'] or 'Clip' in r['pathstr'] or 'panel' in (r['sym'] or '').lower()),
 ('buttons',      lambda r: re.search(r'btn|button|Buttom', (r['sym'] or '')+r['pathstr'], re.I)),
 ('icons',        lambda r: re.search(r'icon', (r['sym'] or '')+r['pathstr'], re.I)),
 ('fx',           lambda r: re.search(r'Effect|Eff_|Anim|Timeline|Star|shader|Splash', (r['sym'] or '')+r['pathstr'])),
 ('event-art',    lambda r: 'CAKE' in r['pathstr'] or 'Snowman' in r['pathstr'] or 'Christmas' in r['pathstr']),
]

def classify(r):
    for name, fn in RULES:
        try:
            if fn(r): return name
        except Exception: pass
    if not r['path'] and not r['sym']: return 'unassigned'
    if r['w'] >= 500 or r['h'] >= 400: return 'screens'
    return 'misc'

cnt = collections.Counter()
for r in rows:
    c = classify(r); r['category'] = c; cnt[c] += 1
    # filename
    if r['sym']:
        base = san(r['sym'])
    else:
        cont = ''
        if r['path']:
            cont = san(r['path'][-1]) + '__'
        base = '%sc%d_%dx%d' % (cont, r['cid'], r['w'], r['h'])
    r['filename'] = base + '.png'
json.dump(rows, open('/tmp/work/rows.json','w'))
for k,v in cnt.most_common(): print(v, k)
print('total', sum(cnt.values()))
