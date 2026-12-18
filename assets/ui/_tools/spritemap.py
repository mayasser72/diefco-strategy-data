import sys, json, collections
sys.path.insert(0,'/tmp/work')
from swflib import *

def parse_matrix(r):
    r.align()
    has_scale = r.ubits(1)
    if has_scale:
        n = r.ubits(5); r.sbits(n); r.sbits(n)
    has_rot = r.ubits(1)
    if has_rot:
        n = r.ubits(5); r.sbits(n); r.sbits(n)
    n = r.ubits(5); r.sbits(n); r.sbits(n); r.align()

def parse_cxform(r):
    r.align()
    has_add = r.ubits(1); has_mult = r.ubits(1); n = r.ubits(4)
    if has_mult:
        for _ in range(4): r.sbits(n)
    if has_add:
        for _ in range(4): r.sbits(n)
    r.align()

def place2(r, code):
    f1 = r.u8()
    cls = None
    if code == 70:
        f2 = r.u8()
        if f2 & 0x04: cls = r.string()
    depth = r.u16()
    cid = None
    if f1 & 0x02: cid = r.u16()
    if f1 & 0x04: parse_matrix(r)
    if f1 & 0x08: parse_cxform(r)
    if f1 & 0x10: r.u16()
    name = None
    if f1 & 0x20: name = r.string()
    if f1 & 0x40: r.u16()
    return cid, name, cls, depth

def walk(data, start, end, parents, names, sprites):
    pos = start
    for code, p, ln in iter_tags(data, start, end):
        if code == 39:
            r = Reader(data, p); sid = r.u16(); r.u16()
            sprites.add(sid)
            walk(data, r.p, p+ln, parents, names, sprites)
        elif code in (26, 70):
            r = Reader(data, p)
            try:
                cid, nm, cls, depth = place2(r, code)
            except Exception:
                continue
            if cid is not None:
                parents.setdefault(cid, set())
                if len(parents[cid]) < 8: parents[cid].add(cur_sprite[0] if cur_sprite else 0)
                if nm: names.setdefault((cur_sprite[0] if cur_sprite else 0, cid), set()).add(nm)
        elif code == 4:
            r = Reader(data, p)
            try:
                cid = r.u16(); depth = r.u16(); parse_matrix(r)
                parents.setdefault(cid, set())
                if len(parents[cid]) < 8: parents[cid].add(cur_sprite[0] if cur_sprite else 0)
            except Exception:
                pass

cur_sprite = [None]
def walk2(data, start, end, parents, names, sprites, cur):
    for code, p, ln in iter_tags(data, start, end):
        if code == 39:
            r = Reader(data, p); sid = r.u16(); r.u16()
            sprites.add(sid)
            walk2(data, r.p, p+ln, parents, names, sprites, sid)
        elif code in (26, 70):
            r = Reader(data, p)
            try: cid, nm, cls, depth = place2(r, code)
            except Exception: continue
            if cid is not None:
                s = parents.setdefault(cid, set())
                if len(s) < 12: s.add(cur)
                if nm: names.setdefault((cur, cid), set()).add(nm)
        elif code == 4:
            r = Reader(data, p)
            try:
                cid = r.u16(); r.u16(); parse_matrix(r)
                s = parents.setdefault(cid, set())
                if len(s) < 12: s.add(cur)
            except Exception: pass

data = load_swf('/tmp/gd/source/client.swf'); h = file_header(data)
symbols = {}
for code, pos, ln in iter_tags(data, h['header_end']):
    if code in (76, 56):
        r = Reader(data, pos); n = r.u16()
        for _ in range(n):
            cid = r.u16(); symbols[cid] = r.string()
parents = {}; names = {}; sprites = set()
walk2(data, h['header_end'], len(data), parents, names, sprites, 0)
json.dump(dict(parents={str(k): sorted(v) for k,v in parents.items()},
               names={f"{k[0]}:{k[1]}": sorted(v) for k,v in names.items()},
               sprites=sorted(sprites), symbols={str(k):v for k,v in symbols.items()}),
          open('/tmp/work/tree.json','w'))
print('sprites', len(sprites), 'parents entries', len(parents), 'named instances', len(names))
