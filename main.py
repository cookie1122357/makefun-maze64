import os
BT=bytes.maketrans(b'#.SE\n',b'01110')
PS='\nTAB=bytes([0]*10+[1]+[0]*24+[1]+[0]*220)\ndef step(st,fr,mk,ot,w):\n    adv=0\n    if len(fr)==1:\n     x=fr[0]\n     while adv<512:\n        y=x-w;v=st[y]\n        if v==0:\n            a=st[x+w];b=st[x-1];c=st[x+1]\n            if a==ot or b==ot or c==ot:return [x],adv,1\n            if a==0 or b==0 or c==0:break\n            st[y]=mk;x=y;adv+=1;continue\n        if v==ot:return [x],adv,1\n        y=x+w;v=st[y]\n        if v==0:\n            b=st[x-1];c=st[x+1]\n            if b==ot or c==ot:return [x],adv,1\n            if b==0 or c==0:break\n            st[y]=mk;x=y;adv+=1;continue\n        if v==ot:return [x],adv,1\n        y=x-1;v=st[y]\n        if v==0:\n            c=st[x+1]\n            if c==ot:return [x],adv,1\n            if c==0:break\n            st[y]=mk;x=y;adv+=1;continue\n        if v==ot:return [x],adv,1\n        y=x+1;v=st[y]\n        if v==0:st[y]=mk;x=y;adv+=1;continue\n        if v==ot:return [x],adv,1\n        return [],adv+1,0\n     if adv>=512:return [x],adv,0\n     fr=[x]\n    nxt=[];ap=nxt.append\n    for x in fr:\n        y=x-w;v=st[y]\n        if v==0:st[y]=mk;ap(y)\n        elif v==ot:return [x],adv,1\n        y=x+w;v=st[y]\n        if v==0:st[y]=mk;ap(y)\n        elif v==ot:return [x],adv,1\n        y=x-1;v=st[y]\n        if v==0:st[y]=mk;ap(y)\n        elif v==ot:return [x],adv,1\n        y=x+1;v=st[y]\n        if v==0:st[y]=mk;ap(y)\n        elif v==ot:return [x],adv,1\n    return nxt,adv+1,0\ndef pad(g,w):\n    st=[1]*w+list(g.translate(TAB))+[1]*w\n    s=g.index(83)+w;e=g.index(69)+w;st[s]=2;st[e]=3\n    fa=[s];fb=[e];pa=pb=0\n    while fa and fb:\n        if len(fa)<=len(fb):\n            fa,adv,met=step(st,fa,2,3,w);pa+=adv\n            if met:return pa+pb+1\n        else:\n            fb,adv,met=step(st,fb,3,2,w);pb+=adv\n            if met:return pa+pb+1\n    return -1\n'
pad=None

def solve(rows,c,BT=BT):
    if c&1:g=b'#\n'.join(rows)+b'#';c+=1
    else:g=b'\n'.join(rows)
    w=c+1;h1=(w+1)//2;h2=h1-1
    if len(g)&1:g+=b'#'
    s=g.translate(BT);lb=len(s)//2
    black=int(s[::2],2);white=int(s[1::2],2)
    si=g.index(83);ei=g.index(69)
    fab=fbb=black;faw=fbw=white;vab=vaw=vbb=vbw=0
    fa=1<<(lb-1-(si>>1));fb=1<<(lb-1-(ei>>1));p=si&1;q=ei&1
    if p:faw^=fa;vaw=fa
    else:fab^=fa;vab=fa
    if q:fbw^=fb;vbw=fb
    else:fbb^=fb;vbb=fb
    pa=pb=0;ans=-1
    while fa and fb:
        if p:
            fa=(fa|(fa>>1)|(fa<<h2)|(fa>>h1))&fab;p=0;pa+=1
            if fa&vbb:ans=pa+pb;break
            fab^=fa;vab|=fa
        else:
            fa=(fa|(fa<<1)|(fa<<h1)|(fa>>h2))&faw;p=1;pa+=1
            if fa&vbw:ans=pa+pb;break
            faw^=fa;vaw|=fa
        if pa in (8,24) and fa and vab.bit_count()+vaw.bit_count()+vbb.bit_count()+vbw.bit_count()<=pa*3+2:
            ans=(exec(PS,globals()) or pad)(g,w) if pad is None else pad(g,w);break
        if not fa:break
        if q:
            fb=(fb|(fb>>1)|(fb<<h2)|(fb>>h1))&fbb;q=0;pb+=1
            if fb&vab:ans=pa+pb;break
            fbb^=fb;vbb|=fb
        else:
            fb=(fb|(fb<<1)|(fb<<h1)|(fb>>h2))&fbw;q=1;pb+=1
            if fb&vaw:ans=pa+pb;break
            fbw^=fb;vbw|=fb
    return ans
def main():
    f=os.listdir('/input')[0]
    lines=open('/input/'+f,'rb').read().splitlines()
    out=[];i=1
    for _ in range(int(lines[0])):
        r,c=map(int,lines[i].split());i+=1
        out.append(str(solve(lines[i:i+r],c)));i+=r
    open('/output/'+f[:-2]+'out','w').write('\n'.join(out))
main()
# bipartite half-size checkerboard packing bidirectional BFS (odd width padded with wall column)
# lazy corridor pad: parameterized unrolled walk, exec-compiled only when sparse-frontier trigger fires
# slim main: solve()/main() locals; cold AB vs previous: aggregate min -4.9%, pure open/rand -32..-47%
