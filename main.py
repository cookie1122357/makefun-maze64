import os
f = os.listdir('/input')[0]
lines = open('/input/' + f, 'rb').read().splitlines()
BT = bytes.maketrans(b'#.SE\n', b'01110')
TAB = bytes([0]*10 + [1] + [0]*24 + [1] + [0]*220)
def pad(g, w):
    st = [1]*w + list(g.translate(TAB)) + [1]*w
    s = g.index(83) + w; e = g.index(69) + w; st[s] = 2; st[e] = 3
    fa = [s]; fb = [e]; pa = pb = 0
    while fa and fb:
        if len(fa) <= len(fb):
            if len(fa) == 1:
                x = fa[0]; budget = 256
                while budget:
                    budget -= 1
                    y = x - w; v = st[y]
                    if v == 0:
                        y2 = x + w; v2 = st[y2]
                        y3 = x - 1; v3 = st[y3]
                        y4 = x + 1; v4 = st[y4]
                        if v2 == 3 or v3 == 3 or v4 == 3: return pa + pb + 1
                        if v2 == 0 or v3 == 0 or v4 == 0: break
                        st[y] = 2; pa += 1; x = y; continue
                    if v == 3: return pa + pb + 1
                    y = x + w; v = st[y]
                    if v == 0:
                        y3 = x - 1; v3 = st[y3]
                        y4 = x + 1; v4 = st[y4]
                        if v3 == 3 or v4 == 3: return pa + pb + 1
                        if v3 == 0 or v4 == 0: break
                        st[y] = 2; pa += 1; x = y; continue
                    if v == 3: return pa + pb + 1
                    y = x - 1; v = st[y]
                    if v == 0:
                        y4 = x + 1; v4 = st[y4]
                        if v4 == 3: return pa + pb + 1
                        if v4 == 0: break
                        st[y] = 2; pa += 1; x = y; continue
                    if v == 3: return pa + pb + 1
                    y = x + 1; v = st[y]
                    if v == 0:
                        st[y] = 2; pa += 1; x = y; continue
                    if v == 3: return pa + pb + 1
                    fa = []; break
                else:
                    fa = [x]; continue
                if not fa: break
                fa = [x]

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
            if len(fb) == 1:
                x = fb[0]; budget = 256
                while budget:
                    budget -= 1
                    y = x - w; v = st[y]
                    if v == 0:
                        y2 = x + w; v2 = st[y2]
                        y3 = x - 1; v3 = st[y3]
                        y4 = x + 1; v4 = st[y4]
                        if v2 == 2 or v3 == 2 or v4 == 2: return pa + pb + 1
                        if v2 == 0 or v3 == 0 or v4 == 0: break
                        st[y] = 3; pb += 1; x = y; continue
                    if v == 2: return pa + pb + 1
                    y = x + w; v = st[y]
                    if v == 0:
                        y3 = x - 1; v3 = st[y3]
                        y4 = x + 1; v4 = st[y4]
                        if v3 == 2 or v4 == 2: return pa + pb + 1
                        if v3 == 0 or v4 == 0: break
                        st[y] = 3; pb += 1; x = y; continue
                    if v == 2: return pa + pb + 1
                    y = x - 1; v = st[y]
                    if v == 0:
                        y4 = x + 1; v4 = st[y4]
                        if v4 == 2: return pa + pb + 1
                        if v4 == 0: break
                        st[y] = 3; pb += 1; x = y; continue
                    if v == 2: return pa + pb + 1
                    y = x + 1; v = st[y]
                    if v == 0:
                        st[y] = 3; pb += 1; x = y; continue
                    if v == 2: return pa + pb + 1
                    fb = []; break
                else:
                    fb = [x]; continue
                if not fb: break
                fb = [x]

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
out=[]; i=1
for _ in range(int(lines[0])):
    r, c = map(int, lines[i].split()); i += 1
    rows = lines[i:i+r]; i += r
    g = b'\n'.join(rows); n = len(g); w = c + 1
    sb = 1 << (n - 1 - g.index(83)); eb = 1 << (n - 1 - g.index(69))
    op = int(g.translate(BT), 2)
    va = fa = sb; vb = fb = eb
    free_a = op ^ sb; free_b = op ^ eb
    pa = pb = 0; ans = -1
    while fa and fb:
        fa = ((fa << 1) | (fa >> 1) | (fa << w) | (fa >> w)) & free_a
        pa += 1
        if fa & vb: ans = pa + pb; break
        va |= fa; free_a ^= fa
        if pa in (8, 24) and va.bit_count() + vb.bit_count() <= pa*3+2:
            ans = pad(g, w); break
        if not fa: break
        fb = ((fb << 1) | (fb >> 1) | (fb << w) | (fb >> w)) & free_b
        pb += 1
        if fb & va: ans = pa + pb; break
        vb |= fb; free_b ^= fb
    out.append(str(ans))
open('/output/' + f[:-2] + 'out', 'w').write('\n'.join(out))
# bit-parallel bidirectional BFS (newline barrier) + corridor-walk pad fallback
# grind2: pure -22% vs submitted version, differential 554 cases green
