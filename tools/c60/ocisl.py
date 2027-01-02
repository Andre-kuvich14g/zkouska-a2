# ocisl.py NN part lang < секції перекладів → preklad/NN.p.lang.tr з номерами рядків; звіряє кількість у кожній секції
import sys,re
n,part,l=sys.argv[1:4]; H='/home/claude/zkouska-a2/tools/c60/'; C=re.compile('[а-яіїєґё]',re.I); BR=re.compile(r'^\[[^\]]+\]$')
src=open(f'{H}lekce/{n}.{part}.uk.txt').read().split('\n'); sec='head'; need={'head':[]}; inq=False
for i,s in enumerate(src,1):
    s=s.rstrip()
    if not s.strip(): inq=False; continue
    if s.startswith('## '): sec=s[3:].split(' | ')[0]; need[sec]=[]
    if s[0]=='|': r=any(C.search(c) and not BR.match(c.strip().lstrip('*')) for c in s.strip('|').split('|'))
    elif s[0]=='>': r=True
    else: r=bool(C.search(s))
    if r: need[sec].append((i,s))
got={'head':[]}; sec='head'
for x in sys.stdin.read().split('\n'):
    if not x.strip(): continue
    if x.startswith('## '): sec=x[3:].strip(); got[sec]=[]; continue
    got[sec].append(x)
ok=True; out=[]
for k,v in need.items():
    g=got.pop(k,[])
    if len(g)!=len(v):
        ok=False; print(l,part,'СЕКЦІЯ',k,len(v),len(g))
        for a,b in zip(v,g): print('   ',a[0],a[1][:50],'<<',b[:50])
        for a in v[len(g):]: print('   БРАК',a)
    out+=[f'{i} {t}' for (i,_),t in zip(v,g)]
if got: ok=False; print('зайві',list(got))
if ok: open(f'{H}preklad/{n}.{part}.{l}.tr','w').write('\n'.join(out)+'\n'); print(l,part,'записано',len(out))
