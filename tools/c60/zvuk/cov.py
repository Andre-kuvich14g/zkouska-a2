import re,glob,os,hashlib
R='/home/claude/zkouska-a2/'
def cl(s): return re.sub(r'\s+',' ',re.sub(r'<.+?>','',s)).strip()
def norm(s): return re.sub(r'[^\wáčďéěíňóřšťúůýž ]',' ',s.lower()).split()
def frags():
    S=set()
    for p in ('1/index.html','1/praxe/index.html'):
        t=re.sub(r'<(style|script).*?</\1>','',open(R+'60dni/'+p).read(),flags=re.S)
        for m in re.finditer(r'<(span class="cz" lang="cs"|td lang=cs class=k|p lang="cs"|button type="button" lang="cs"[^>]*)>(.*?)</(span|td|p|button)>',t,re.S): S.add(cl(m[2]))
    return S
def cues(f):
    o=[]
    for b in re.split(r'\n\s*\n',open(f,encoding='utf-8').read().strip()):
        l=b.split('\n')
        if len(l)<3: continue
        a,z=[sum(float(x)*m for x,m in zip(t.strip().replace(',','.').split(':'),(3600,60,1))) for t in l[1].split('-->')]; o.append((a,z,cl(' '.join(l[2:]))))
    return o
if __name__=='__main__':
    F=frags(); full={}; part={}; w={}
    for f in sorted(glob.glob('Lekce*/*.srt')):
        for a,z,t in cues(f):
            n=' '.join(norm(t)); full.setdefault(n,(f,a,z))
            for s in re.split(r'(?<=[.!?…:,])\s+',t): part.setdefault(' '.join(norm(s)),(f,a,z,t))
            for x in norm(t): w[x]=1
    A={' '.join(norm(s)):s for s in F if norm(s)}
    a=[k for k in A if k in full]; b=[k for k in A if k not in full and k in part]; c=[k for k in A if k not in full and k not in part]
    print(len(A),'повна репліка',len(a),'частина',len(b),'нема',len(c),'символів',sum(map(len,c))); print(c[:250])
