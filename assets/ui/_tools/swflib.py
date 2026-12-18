import zlib, struct, io, sys

class Reader:
    def __init__(self, data, pos=0):
        self.d = data; self.p = pos; self.bitpos = 0; self.bitbuf = 0
    def u8(self):
        v = self.d[self.p]; self.p += 1; return v
    def u16(self):
        v = struct.unpack_from('<H', self.d, self.p)[0]; self.p += 2; return v
    def s16(self):
        v = struct.unpack_from('<h', self.d, self.p)[0]; self.p += 2; return v
    def u32(self):
        v = struct.unpack_from('<I', self.d, self.p)[0]; self.p += 4; return v
    def align(self):
        self.bitpos = 0
    def ubits(self, n):
        v = 0
        for _ in range(n):
            if self.bitpos == 0:
                self.bitbuf = self.d[self.p]; self.p += 1
                self.bitpos = 8
            v = (v << 1) | ((self.bitbuf >> (self.bitpos-1)) & 1)
            self.bitpos -= 1
        return v
    def sbits(self, n):
        if n == 0: return 0
        v = self.ubits(n)
        if v & (1 << (n-1)):
            v -= (1 << n)
        return v
    def rect(self):
        self.align(); n = self.ubits(5)
        xmin = self.sbits(n); xmax = self.sbits(n); ymin = self.sbits(n); ymax = self.sbits(n)
        self.align()
        return (xmin, xmax, ymin, ymax)
    def string(self):
        s = b''
        while True:
            c = self.d[self.p]; self.p += 1
            if c == 0: break
            s += bytes([c])
        return s.decode('utf-8', 'replace')

def load_swf(path):
    raw = open(path, 'rb').read()
    sig = raw[:3]
    if sig == b'CWS':
        ver = raw[3]
        body = zlib.decompress(raw[8:])
        data = raw[:8] + body
    elif sig == b'FWS':
        data = raw
    else:
        raise ValueError('not swf: %r' % sig)
    return data

def file_header(data):
    r = Reader(data, 0)
    sig = data[:3].decode()
    ver = data[3]
    flen = struct.unpack_from('<I', data, 4)[0]
    r.p = 8
    rect = r.rect()
    fps_fixed = r.u16(); frames = r.u16()
    return dict(sig=sig, version=ver, file_length=flen, rect=rect,
                width=(rect[1]-rect[0])/20.0, height=(rect[3]-rect[2])/20.0,
                fps=fps_fixed/256.0, frames=frames, header_end=r.p)

def iter_tags(data, pos, end=None):
    if end is None: end = len(data)
    while pos < end:
        if pos + 2 > end: break
        code_len = struct.unpack_from('<H', data, pos)[0]; pos += 2
        code = code_len >> 6
        ln = code_len & 0x3f
        if ln == 0x3f:
            ln = struct.unpack_from('<I', data, pos)[0]; pos += 4
        yield code, pos, ln
        pos += ln
