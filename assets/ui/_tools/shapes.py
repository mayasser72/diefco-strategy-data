import sys, json
sys.path.insert(0,'/tmp/work')
from swflib import *

def parse_matrix(r):
    r.align(); hs = r.ubits(1)
    if hs:
        n = r.ubits(5); r.sbits(n); r.sbits(n)
    hr = r.ubits(1)
    if hr:
        n = r.ubits(5); r.sbits(n); r.sbits(n)
    n = r.ubits(5); r.sbits(n); r.sbits(n); r.align()

def parse_fillstyles(r, shape_ver):
    n = r.u8()
    if n == 0xff: n = r.u16()
    bits = []
    for _ in range(n):
        t = r.u8()
        if t == 0x00:
            r.p += 4 if shape_ver >= 3 else 3
        elif t in (0x10, 0x12, 0x13):
            parse_matrix(r)
            g = r.u8(); g = r.u16() if g == 0xff else g
            r.p += g * (5 if shape_ver >= 3 else 4)
        elif t in (0x40, 0x41, 0x42, 0x43):
            bid = r.u16(); parse_matrix(r)
            bits.append(bid)
        else:
            return bits, n  # unknown, bail
    return bits, n

data = load_swf('/tmp/gd/source/client.swf'); h = file_header(data)
out = {}
for code, pos, ln in iter_tags(data, h['header_end']):
    if code in (2, 22, 32, 83):
        r = Reader(data, pos)
        try:
            cid = r.u16(); r.rect()
            ver = {2:1, 22:2, 32:3, 83:4}[code]
            bits, n = parse_fillstyles(r, ver)
            if bits: out[cid] = bits
        except Exception as e:
            pass
json.dump(out, open('/tmp/work/shape_bitmaps.json','w'))
print('shapes with bitmap fills', len(out), 'refs', sum(len(v) for v in out.values()))
