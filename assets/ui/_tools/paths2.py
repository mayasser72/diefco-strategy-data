import json, collections
tree = json.load(open('/tmp/work/tree.json'))
man = json.load(open('/tmp/work/manifest.json'))
sbm = json.load(open('/tmp/work/shape_bitmaps.json'))
sym = {int(k):v for k,v in tree['symbols'].items()}
parents = {int(k):v for k,v in tree['parents'].items()}
shape_of = collections.defaultdict(list)
for s, bits in sbm.items():
    for b in bits: shape_of[int(b)].append(int(s))

def chain(cid, depth=0, seen=frozenset()):
    if cid in seen or depth > 14: return []
    ps = parents.get(cid) or []
    best = []
    for p in ps:
        cand = [] if p == 0 else chain(p, depth+1, seen | {cid}) + [sym.get(p) or 'sprite%d'%p]
        if len(cand) > len(best): best = cand
    return best

rows = []
for im in man['images']:
    cid = im['char_id']
    paths = []
    if cid in shape_of:
        for s in shape_of[cid]:
            c = chain(s) + [sym.get(s) or 'shape%d'%s]
            paths.append(c)
    else:
        paths.append(chain(cid))
    paths.sort(key=lambda c: -len(c))
    best = paths[0] if paths else []
    rows.append(dict(cid=cid, sym=im['symbol'], w=im['width'], h=im['height'], bytes=im['bytes'],
                     tag=im['tag'], shapes=shape_of.get(cid, []), path=best,
                     pathstr=' > '.join(best), top=(best[0] if best else ''),
                     npaths=len(paths)))
json.dump(rows, open('/tmp/work/rows.json','w'))
cnt = collections.Counter(r['top'] or '(none)' for r in rows)
print('=== bitmaps per top-level container ===')
for k,v in cnt.most_common(50): print(v, k)
print('\n=== with path, sample ===')
for r in rows[:15]: print(r['cid'], r['sym'], r['w'],'x',r['h'],'|', r['pathstr'][:100])
