import sys, os, zlib, io, json, hashlib
sys.path.insert(0,'/tmp/work')
from swflib import *
from PIL import Image

def decode_lossless(fmt, w, h, color_table_size, raw):
    d = zlib.decompress(raw)
    if fmt == 3:
        ncol = color_table_size + 1
        pal = []; i = 0
        for _ in range(ncol):
            pal.append((d[i], d[i+1], d[i+2])); i += 3
        rows = []; stride = (w + 3) & ~3
        for y in range(h):
            rows.append(d[i:i+stride][:w]); i += stride
        im = Image.frombytes('P', (w, h), b''.join(rows))
        im.putpalette([c for p in pal for c in p] + [0]*(768-3*len(pal)))
        return im.convert('RGBA')
    elif fmt == 4:
        return Image.frombytes('RGB', (w, h), d[:w*h*2], 'raw', 'BGR;15').convert('RGBA')
    elif fmt == 5:
        arr = d[:w*h*4]; out = bytearray(w*h*4)
        for p in range(w*h):
            a, r_, g_, b_ = arr[p*4], arr[p*4+1], arr[p*4+2], arr[p*4+3]
            if a and a != 255:
                r_ = min(255, r_*255//a); g_ = min(255, g_*255//a); b_ = min(255, b_*255//a)
            out[p*4] = r_; out[p*4+1] = g_; out[p*4+2] = b_; out[p*4+3] = a
        return Image.frombytes('RGBA', (w, h), bytes(out))
    raise ValueError('fmt %s' % fmt)

def main(path, outdir, manifest_path):
    data = load_swf(path); h = file_header(data)
    symbols = {}
    for code, pos, ln in iter_tags(data, h['header_end']):
        if code in (76, 56):
            r = Reader(data, pos); n = r.u16()
            for _ in range(n):
                cid = r.u16(); symbols[cid] = r.string()
    imgs = {}; tagsrc = {}; errs = []
    for code, pos, ln in iter_tags(data, h['header_end']):
        r = Reader(data, pos)
        try:
            if code == 21:
                cid = r.u16(); im = Image.open(io.BytesIO(data[pos+2:pos+ln])); im.load()
                imgs[cid] = im.convert('RGBA'); tagsrc[cid]='DefineBitsJPEG2'
            elif code in (35, 90):
                cid = r.u16(); off = r.u32()
                hdr = 6 if code == 35 else 8
                if code == 90: r.u16()
                jpg = data[pos+hdr: pos+hdr+off]
                alpha = zlib.decompress(data[pos+hdr+off: pos+ln])
                im = Image.open(io.BytesIO(jpg)); im.load(); im = im.convert('RGBA')
                w, hh = im.size; a = alpha[:w*hh]
                if len(a) < w*hh: a = a + b'\xff'*(w*hh-len(a))
                im.putalpha(Image.frombytes('L', (w, hh), a))
                imgs[cid] = im; tagsrc[cid]='DefineBitsJPEG3' if code==35 else 'DefineBitsJPEG4'
            elif code in (20, 36):
                cid = r.u16(); fmt = r.u8(); w = r.u16(); hh = r.u16()
                cts = r.u8() if fmt == 3 else 0
                imgs[cid] = decode_lossless(fmt, w, hh, cts, data[r.p: pos+ln])
                tagsrc[cid] = 'DefineBitsLossless' + ('2' if code==36 else '')
        except Exception as e:
            errs.append((code, pos, str(e)))
    os.makedirs(outdir, exist_ok=True)
    man = []
    for cid, im in sorted(imgs.items()):
        buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True); b = buf.getvalue()
        nm = symbols.get(cid)
        safe = ''.join(c if c.isalnum() or c in '-_.' else '_' for c in (nm or 'char%d'%cid))
        fn = safe + '.png'
        open(os.path.join(outdir, fn), 'wb').write(b)
        man.append(dict(char_id=cid, symbol=nm, width=im.size[0], height=im.size[1],
                        tag=tagsrc[cid], sha256=hashlib.sha256(b).hexdigest(),
                        bytes=len(b), file=fn))
    json.dump(dict(swf=path, header=h, images=man, errors=errs), open(manifest_path,'w'), indent=1)
    print('images', len(man), 'errors', len(errs),
          'named', sum(1 for m in man if m['symbol']), 'unnamed', sum(1 for m in man if not m['symbol']))
    for e in errs[:10]: print('ERR', e)

main(sys.argv[1], sys.argv[2], sys.argv[3])
