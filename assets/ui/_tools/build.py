import json, os, shutil, csv, hashlib, collections, re, sys
from PIL import Image
import xml.etree.ElementTree as ET

REPO='/tmp/gd'; PKG='/tmp/pkg'
RAW='/tmp/work/raw_ui'
rows = json.load(open('/tmp/work/rows.json'))
man = json.load(open('/tmp/work/manifest.json'))
byid = {i['char_id']: i for i in man['images']}
SWF='source/client.swf'
SWF_SHA='9b88ec28d56058a7786c13b7d8b12186a2318d402ffd3a49ad57fcebf57e2ec3'

def san(s): return ''.join(c if (c.isalnum() or c in '-_.') else '_' for c in s)

# folder: misc gets subfolder by top container
for r in rows:
    if r['category']=='misc':
        r['folder']='misc/'+san(r['top'] or 'no-container')
    else:
        r['folder']=r['category']

if os.path.isdir(PKG): shutil.rmtree(PKG)
os.makedirs(PKG+'/assets/ui', exist_ok=True)
os.makedirs(PKG+'/docs', exist_ok=True)

# copy + verify
bad=[]; seen_names=collections.defaultdict(int)
records=[]
for r in rows:
    d = os.path.join(PKG,'assets/ui',r['folder'])
    os.makedirs(d, exist_ok=True)
    fn = r['filename']
    dst = os.path.join(d, fn)
    if os.path.exists(dst):
        seen_names[dst]+=1
        base,ext = os.path.splitext(fn); fn = '%s_c%d%s' % (base, r['cid'], ext); dst = os.path.join(d, fn)
    shutil.copyfile(os.path.join(RAW, r['file']), dst)
    # verify
    try:
        im = Image.open(dst); im.load(); w,h = im.size
        if (w,h)!=(r['w'],r['h']): bad.append((dst,'size mismatch'))
    except Exception as e:
        bad.append((dst,str(e)))
    records.append(dict(r, out_path='assets/ui/%s/%s' % (r['folder'], fn)))

# manifest
cols=['out_path','filename','name','char_id','width','height','category','container_path','top_container','swf_tag','source_file','sha256','bytes']
with open(PKG+'/assets/ui/manifest.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for r in records:
        w.writerow({'out_path':r['out_path'],'filename':r['filename'],'name':r['sym'] or '',
                    'char_id':r['cid'],'width':r['w'],'height':r['h'],'category':r['category'],
                    'container_path':r['pathstr'],'top_container':r['top'],'swf_tag':r['tag'],
                    'source_file':SWF,'sha256':byid[r['cid']]['sha256'],'bytes':byid[r['cid']]['bytes']})
json.dump([{k:v for k,v in r.items() if k!='path'} for r in records],
          open(PKG+'/assets/ui/manifest.json','w'), indent=1)

# dll.xml layout
raw_xml = open(REPO+'/source/dll.xml', encoding='utf-8').read()
raw_xml = re.sub(r'&(?!(#\d+|#x[0-9a-fA-F]+|[a-zA-Z]+);)', '&amp;', raw_xml)
tree = ET.ElementTree(ET.fromstring(raw_xml))
panels=[]
for p in tree.getroot().iter('panel'):
    d=dict(id=p.get('id'),name=p.get('name') or '',width=p.get('width'),height=p.get('height'),
           x=p.get('x'),y=p.get('y'),close=p.get('close'),frame=p.get('frame'),button=p.get('button'),view_src='',elements=[])
    for v in p.findall('view'):
        d['view_src']=v.get('src') or ''
        for el in v:
            d['elements'].append({'tag':el.tag, **{k:v2 for k,v2 in el.attrib.items()}})
    panels.append(d)
json.dump(panels, open(PKG+'/assets/ui/layout/dll-panels.json','w') if os.path.isdir(PKG+'/assets/ui/layout') else open('/dev/null','w'))
os.makedirs(PKG+'/assets/ui/layout', exist_ok=True)
json.dump(panels, open(PKG+'/assets/ui/layout/dll-panels.json','w'), ensure_ascii=False, indent=1)
with open(PKG+'/assets/ui/layout/dll-panels.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['panel_id','panel_name','panel_w','panel_h','panel_x','panel_y','close','frame','button','view_src','elem_tag','elem_x','elem_y','elem_w','elem_h','elem_src','elem_text','elem_size','elem_color','elem_align'])
    for p in panels:
        if not p['elements']:
            w.writerow([p['id'],p['name'],p['width'],p['height'],p['x'],p['y'],p['close'],p['frame'],p['button'],p['view_src'],'','','','','','','','','',''])
        for e in p['elements']:
            w.writerow([p['id'],p['name'],p['width'],p['height'],p['x'],p['y'],p['close'],p['frame'],p['button'],p['view_src'],
                        e['tag'],e.get('x',''),e.get('y',''),e.get('width',''),e.get('height',''),e.get('src',''),e.get('text',''),e.get('size',''),e.get('color',''),e.get('align','')])
print('panels', len(panels), 'elements', sum(len(p['elements']) for p in panels))
print('bad', len(bad), bad[:5])
json.dump(dict(records=len(records), bad=bad, panels=len(panels),
               elements=sum(len(p['elements']) for p in panels)), open('/tmp/work/build_stats.json','w'))
cnt=collections.Counter(r['category'] for r in records)
print(sorted(cnt.items(), key=lambda x:-x[1]))
