import pickle,re,glob,os,hashlib,json,sys
from lib import words,atoms,key,isq
LIB=pickle.load(open('lib.pkl','rb')); R='/home/claude/zkouska-a2/'
ELV=['vdZa6jplen8RQdIWzOGX','e36pGtHFyzkf4HTb9rQG','eqq8WgtBRP5bj6X669PV']
STRICT={'dobře','to je praha'}
def site(t):
    for q in (t,t.rstrip('.!'),t.rstrip('.!')+'.',t.rstrip('.!')+'!'):
        for v in ELV:
            p=f'{R}learn/audio/{hashlib.sha1(f"{v}|{q}".encode()).hexdigest()[:16]}.mp3'
            if os.path.exists(p): return p
def one(t):
    k=key(t); q=isq(t); L=LIB.get(k,[])
    L2=[x for x in L if x[4]==q and x[0]<2.2]
    if L2: return ('v',)+L2[0][1:4]
    p=site(t)
    if p: return ('f',p)
    L3=[x for x in L if x[0]<2.2]
    if L3 and k not in STRICT and (not q or words(t)[0] in('jak','kde','co','kdo','komu')) : return ('v',)+L3[0][1:4]
    if L3 and k not in STRICT and len(words(t))==1 and q: return None
def comp(t):
    x=one(t)
    if x: return [x]
    P=[p for p in re.split(r'\s*(?:→|/|·|…|\||\s–\s)\s*|(?<=[.!?,:;“])\s+',t) if words(p)]
    if len(P)<2: return None
    out=[]; i=0
    while i<len(P):
        for j in range(len(P),i,-1):
            if j-i==len(P): continue
            y=one(' '.join(P[i:j])) 
            if y: out.append(y); i=j; break
        else: return None
    return out
def frags():
    S={}
    for p in glob.glob(R+'60dni/[0-9]*/**/index.html',recursive=True)+glob.glob(R+'??/60dni/[0-9]*/**/index.html',recursive=True):
        t=re.sub(r'<(style|script).*?</\1>','',re.sub(r' data-z="[^"]*"','',open(p).read()),flags=re.S)
        for m in re.finditer(r'<(span class="cz" lang="cs"|td lang=cs class=k|p lang="cs"|p class="q" lang=cs|summary lang=cs|button type="button" lang="cs"[^>]*)>(.*?)</(span|td|p|button|summary)>',t,re.S):
            s=re.sub(r'\s+',' ',re.sub('<.+?>','',m[2])).strip().replace('&quot;','"')
            if not re.search('[а-яіїєґ]',s,re.I): S.setdefault(s,set()).add(p.replace(R,'')[:3])
    return S
if __name__=='__main__':
    F=frags(); ok={}; no=[]
    for s in F:
        ks=words(s)
        if not ks or '_' in s or ' … ' in s: continue
        if all(len(w)==1 for w in ks) and not any(w in 'áéíóúý' for w in ks): continue
        c=comp(s); 
        if c: ok[s]=c
        else: no.append(s)
    print(len(F),'є',len(ok),'нема',len(no),sum(map(len,no))); print('\n'.join(sorted(no,key=len)))
