#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compare_columns.py — يقارن أعمدة داتا شغلنا بجداول client.swf قيمة بقيمة.

المدخلات (عدّل المسارات فوق في final.py حسب مكانك):
  * جداول الـSWF: أي مجلد فيه ملفات `*_zh_CN.bin` (ناتج `ffdec -export binaryData`)
  * داتا شغلنا: building_levels.csv · units.csv · units_levels.csv · defenses.csv

المخرجات:
  * column_mapping.md  (لكل عمود: مصدره في الـSWF ونسبة التطابق)
  * final_cmp.json     (كل خلية مختلفة: الملف/الصف/الليفل/العمود/عندنا/في SWF/المصدر)

قاعدة المقارنة: توحيد `|` لـ`,` وتجاهل الفواصل البادئة قبل المقارنة، عشان فروق
الصيغة في ملفاتنا ما تتعدّش فروق قيم.
"""
import re,glob,csv,json
def load(name):
    f=[x for x in glob.glob('/tmp/out_bin/*.bin') if name in x][0]
    raw=open(f,'rb').read()[4:]
    L=raw.decode('gbk','replace').replace('\r\n','\n').split('\n')
    hdr=L[1].split('\t'); keys=[]
    for h in hdr:
        m=re.search(r'\(([^)]+)\)',h); keys.append(m.group(1) if m else h.strip())
    return keys,[l.split('\t') for l in L[2:] if l.strip()]
def cl(s):
    s=(s or '').strip()
    if s.startswith('"'): s=s[1:]
    if s.endswith('"'): s=s[:-1]
    return s.replace('""','"')
def lst(s):
    s=cl(s)
    if not s: return []
    p=s.split(',')
    if p and p[0]=='': p=p[1:]
    return p
def jj(s):
    s=cl(s).replace('|',',')
    if not s: return []
    try: return json.loads(s)
    except: return None
def norm(v):
    """normalize a cell for comparison"""
    if v is None: return ''
    if isinstance(v,list): v=','.join(str(x).strip() for x in v)
    s=str(v).strip().replace('|',',')
    if s.startswith('"') and s.endswith('"') and len(s)>1: s=s[1:-1]
    s=s.strip(',').strip()
    try:
        return repr(float(s))
    except Exception:
        pass
    try:
        j=json.loads(s)
        return json.dumps(j,separators=(',',':'))
    except Exception:
        return s
# --- buildings
bk,brows=load('RedWar_buildingData_zh_CN'); bi={k:i for i,k in enumerate(bk)}
def gb(r,k): return r[bi[k]] if k in bi and bi[k]<len(r) else ''
B={}; BL={}
for r in brows:
    bid=cl(gb(r,'id'))
    if not bid: continue
    hp=lst(gb(r,'hp')); cap=lst(gb(r,'capacity')); pr=lst(gb(r,'produce')); rp=lst(gb(r,'repairTime'))
    cy=lst(gb(r,'cycleTime')); ex=lst(gb(r,'exp')); qt=lst(gb(r,'quantity'))
    cs=jj(gb(r,'costs')) or []; st=jj(gb(r,'stats')) or []
    dm=lst(gb(r,'damage')); dp=lst(gb(r,'damage_percent'))
    n=max(len(hp),len(cs),1)
    B[bid]={'name':cl(gb(r,'name')),'type':cl(gb(r,'type')),'levels':n,'size':cl(gb(r,'size')),
            'baseLv':cl(gb(r,'baseLv')),'tutstage':cl(gb(r,'tutstage')),'order':cl(gb(r,'order')),'group':cl(gb(r,'group'))}
    for lv in range(1,n+1):
        a=lambda L:(L[lv-1] if lv-1<len(L) else '')
        c=cs[lv-1] if lv-1<len(cs) else {}
        s=st[lv-1] if lv-1<len(st) else {}
        BL[(bid,lv)]={'hp':a(hp),'capacity':a(cap),'produce':a(pr),'repair_time':a(rp),'cycleTime':a(cy),'exp':a(ex),
          'quantity':a(qt),'damage':a(dm),'damage_percent':a(dp),
          'metal':c.get('r1',''),'oil':c.get('r2',''),'other':json.dumps(c['r3'],separators=(',',':')) if 'r3' in c else '',
          'build_time_sec':c.get('time',''),'requires':json.dumps(c.get('re',[]),separators=(',',':')),
          'damage_stats':s.get('damage',''),'range':s.get('range',''),'rate':s.get('rate',''),'splash':s.get('splash',''),'speed':s.get('speed',''),
          'size':B[bid]['size'],'baseLv':B[bid]['baseLv'],'tutstage':B[bid]['tutstage'],'order':B[bid]['order'],'group':B[bid]['group'],'type':B[bid]['type'],'name':B[bid]['name']}
# --- army
ak,arows=load('RedWar_armyData_zh_CN'); ai={k:i for i,k in enumerate(ak)}
def ga(r,k): return r[ai[k]] if k in ai and ai[k]<len(r) else ''
A={}; AL={}
for r in arows:
    t=cl(ga(r,'type'))
    if not t: continue
    hp=lst(ga(r,'maxHealth')); dmg=lst(ga(r,'damage')); rg=lst(ga(r,'attackRange'))
    p1=lst(ga(r,'productionCostR1')); p2=lst(ga(r,'productionCostR2'))
    u1=lst(ga(r,'upgradeCostR1')); u2=lst(ga(r,'upgradeCostR2')); ut=lst(ga(r,'upgradeTime')); ac=lst(ga(r,'upgradeAcademyLevel'))
    n=max(len(hp),len(dmg),1)
    A[t]={'name':cl(ga(r,'name')),'group':cl(ga(r,'group')),'useable':cl(ga(r,'useable')),'pop':cl(ga(r,'storage')),
          'speed':cl(ga(r,'maxSpeed')),'fire_rate':cl(ga(r,'fireRate')),'reload':cl(ga(r,'reloadTime')),
          'build_time':cl(ga(r,'productionTime')),'air_type':cl(ga(r,'air')),'can_hit_air':cl(ga(r,'canTargetAir')),
          'can_hit_land':cl(ga(r,'canTargetLand')),'armor':cl(ga(r,'armorType')),'requires':cl(ga(r,'requires')),'levels':n,
          'hp':hp,'damage':dmg,'range':rg,'cost_metal':p1,'cost_oil':p2,'upg_metal':u1,'upg_oil':u2,'upg_time':ut,'upg_academy_lv':ac}
    for lv in range(1,n+1):
        a=lambda L:(L[lv-1] if lv-1<len(L) else '')
        AL[(t,lv)]={'hp':a(hp),'damage':a(dmg),'range':a(rg),'cost_metal':a(p1),'cost_oil':a(p2),
                    'upg_metal':a(u1),'upg_oil':a(u2),'upg_time':a(ut),'upg_academy_lv':a(ac),'name':A[t]['name'],'group':A[t]['group']}
json.dump({'B':B,'A':A,'levels_b':len(BL),'levels_a':len(AL)},open('/tmp/final_parsed.json','w'),ensure_ascii=False)
print('buildings',len(B),len(BL),'army',len(A),len(AL))

DIFF=[]   # (file,key,col,ours,swf,src)
def run(fname, rows, keyfn, srcmap, listcols=()):
    stat=[]
    for c in rows[0].keys():
        if c in ('id','level','type_id'): continue
        src=srcmap.get(c)
        if src is None:
            stat.append((c,None,0,0,'لا يوجد مصدر في SWF'))
            continue
        field,getter=src
        ok=0;tot=0
        for row in rows:
            k=keyfn(row)
            if k is None: continue
            sv=getter(k)
            if sv is None: continue
            tot+=1
            if norm(row[c])==norm(sv): ok+=1
            else: DIFF.append((fname,row.get('name') or row.get('id') or row.get('type_id'),row.get('level',''),c,row[c],sv,field))
        stat.append((c,field,ok,tot,''))
    return stat
def m(src): return {k:(k,lambda kk,k=k: src.get(kk)) for k in []}
# building_levels
bl=list(csv.DictReader(open('/downloads/building_levels-9e84d4bb.csv')))
bsrc={c:(c,(lambda kk,c=c: BL[kk][c])) for c in ['hp','metal','oil','other','build_time_sec','requires','capacity','produce','repair_time']}
st1=run('building_levels.csv',bl,lambda r:(r['id'].strip(),int(r['level'])),bsrc)
# defenses
df=list(csv.DictReader(open('/downloads/defenses-19242746.csv')))
dsrc={'hp':('hp',lambda k:BL[k]['hp']),'damage':('stats.damage',lambda k:BL[k]['damage_stats']),
 'range':('stats.range',lambda k:BL[k]['range']),'rate':('stats.rate',lambda k:BL[k]['rate']),
 'splash':('stats.splash',lambda k:BL[k]['splash']),'speed':('stats.speed',lambda k:BL[k]['speed']),
 'cost_metal':('costs[].r1',lambda k:BL[k]['metal']),'cost_oil':('costs[].r2',lambda k:BL[k]['oil']),
 'cost_other':('costs[].r3',lambda k:BL[k]['other']),'build_time':('costs[].time',lambda k:BL[k]['build_time_sec']),
 'requires':('costs[].re',lambda k:BL[k]['requires']),'repair_time':('repairTime',lambda k:BL[k]['repair_time']),
 'max_count_by_cc':('quantity',lambda k:BL[k]['quantity']),'type':('type',lambda k:BL[k]['type'])}
st2=run('defenses.csv',df,lambda r:(r['id'].strip(),int(r['level'])),dsrc)
# units_levels
ul=list(csv.DictReader(open('/downloads/units_levels-6995dd8b.csv')))
usrc={c:(c,(lambda kk,c=c: AL[kk][c])) for c in ['hp','damage','cost_metal','cost_oil','upg_metal','upg_oil','upg_time','upg_academy_lv','group']}
st3=run('units_levels.csv',ul,lambda r:(r['type_id'].strip(),int(r['level'])),usrc)
# units
un=list(csv.DictReader(open('/downloads/units-eee5124b.csv')))
usrc1={c:(c,(lambda kk,c=c: A[kk][c])) for c in ['group','useable','pop','speed','fire_rate','reload','build_time','air_type','can_hit_air','can_hit_land','armor','requires','hp','damage','range','cost_metal','cost_oil','upg_metal','upg_oil','upg_time','upg_academy_lv']}
st4=run('units.csv',un,lambda r:r['type_id'].strip(),usrc1)
json.dump({'stats':{'building_levels':st1,'defenses':st2,'units_levels':st3,'units':st4},'diffs':DIFF},open('/tmp/final_cmp.json','w'),ensure_ascii=False)
for nm,st in (('building_levels',st1),('defenses',st2),('units_levels',st3),('units',st4)):
    print('###',nm)
    for c,fld,ok,tot,note in st:
        print('   %-18s %-18s %s/%s %s'%(c,fld,ok,tot,note))
print('TOTAL DIFF CELLS',len(DIFF))
