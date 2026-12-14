import os
f = os.listdir('/input')[0]
lines = open('/input/' + f, 'rb').read().splitlines()
BT = bytes.maketrans(b'#.SE', b'0111')
TAB = bytes([0]*35 + [1] + [0]*220)
def pad(rows, r, c):
    w = c + 2
    g = b'#'*w + b''.join(b'#' + x + b'#' for x in rows) + b'#'*w
    st = bytearray(g.translate(TAB))
    s = g.index(83); e = g.index(69); st[s] = 2; st[e] = 3
    fa = [s]; fb = [e]; pa = pb = 0
    while fa and fb:
        if len(fa) <= len(fb):
            nxt = []; ap = nxt.append
            for x in fa:
                y = x - w; v = st[y]
                if v == 0: st[y] = 2; ap(y)
                elif v == 3: return pa + pb + 1
                y = x + w; v = st[y]
                if v == 0: st[y] = 2; ap(y)
                elif v == 3: return pa + pb + 1
                y = x - 1; v = st[y]
                if v == 0: st[y] = 2; ap(y)
                elif v == 3: return pa + pb + 1
                y = x + 1; v = st[y]
                if v == 0: st[y] = 2; ap(y)
                elif v == 3: return pa + pb + 1
            fa = nxt; pa += 1
        else:
            nxt = []; ap = nxt.append
            for x in fb:
                y = x - w; v = st[y]
                if v == 0: st[y] = 3; ap(y)
                elif v == 2: return pa + pb + 1
                y = x + w; v = st[y]
                if v == 0: st[y] = 3; ap(y)
                elif v == 2: return pa + pb + 1
                y = x - 1; v = st[y]
                if v == 0: st[y] = 3; ap(y)
                elif v == 2: return pa + pb + 1
                y = x + 1; v = st[y]
                if v == 0: st[y] = 3; ap(y)
                elif v == 2: return pa + pb + 1
            fb = nxt; pb += 1
    return -1
out = []; i = 1; cache = {}
for _ in range(int(lines[0])):
    r, c = map(int, lines[i].split()); i += 1
    rows = lines[i:i+r]; i += r
    g = b''.join(rows); n = r*c
    s = n - 1 - g.index(83); e = n - 1 - g.index(69)
    op = int(g.translate(BT), 2)
    col = cache.get((r, c))
    if col is None:
        col = ((1 << n) - 1)//((1 << c) - 1); cache[(r, c)] = col
    A = op & ~col; B = op & ~(col << (c-1))
    va = fa = 1 << s; vb = fb = 1 << e; pa = pb = 0; ans = -1
    while fa and fb:
        fa = (((fa << 1) & A) | ((fa >> 1) & B) | (((fa << c) | (fa >> c)) & op)) & ~va
        pa += 1
        if fa & vb: ans = pa + pb; break
        va |= fa
        if pa in (8, 24) and va.bit_count() + vb.bit_count() < pa*6:
            ans = pad(rows, r, c); break
        if not fa: break
        fb = (((fb << 1) & A) | ((fb >> 1) & B) | (((fb << c) | (fb >> c)) & op)) & ~vb
        pb += 1
        if fb & va: ans = pa + pb; break
        vb |= fb
    out.append(str(ans))
open('/output/' + f[:-2] + 'out', 'w').write('\n'.join(out))
# bit-parallel bidir BFS + pad fallback
