# Збирає lekce/NN.x.<мова>.txt з української основи та preklad/NN.x.<мова>.tr (рядок = «номер рядка основи + переклад»)
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); C=re.compile('[а-яіїєґё]',re.I); BR=re.compile(r'^\[[^\]]+\]$')
def pron(s,l):
    s=s.replace("'",'')
    if l=='ru':
        for a,b in (('йе','йэ'),('ньі','ні'),('ї','йі')): s=s.replace(a,b)
        s=s.replace('е','э').replace('є','е').replace('и','ы').replace('і','и').replace('ґ','г')
        return re.sub(r'(^|[\[ /*])е',r'\1йэ',s)
    soft={'en':{'д':'dy','т':'ty','н':'ny'},'vi':{'д':'đy','т':'ty','н':'nh'}}[l]
    s=re.sub('([дтн])(?:ь(?=[іа])|(?=[іє]))',lambda m:'<'+m[1]+'>',s); s=re.sub('([дтн])ь',lambda m:'<'+m[1]+'>',s)
    s=re.sub('<(.)>є',lambda m:soft[m[1]]+'e',s); s=re.sub('<(.)>',lambda m:soft[m[1]],s)
    M=dict(zip('абвгґдеєжзиійїклмнопрстуфхцчшщьяю',['a','b','v','h','g','d','e','ye','zh','z','i','i','y','yi','k','l','m','n','o','p','r','s','t','u','f','kh','ts','ch','sh','shch','','ya','yu']))
    if l=='vi': M['д']='đ'
    return ''.join(M.get(c,c) for c in s)
def build(n,part,l,sub=()):
    src=open(f'{H}/lekce/{n:02d}.{part}.uk.txt',encoding='utf-8').read().split('\n'); T={}
    for x in open(f'{H}/preklad/{n:02d}.{part}.{l}.tr',encoding='utf-8').read().split('\n'):
        if x.strip(): k,v=x.split(' ',1); assert k not in T,k; T[k]=v
    out=[]; bad=[]; inq=False
    for i,s in enumerate(src,1):
        t=T.pop(str(i),None); s=s.rstrip()
        if not s.strip(): inq=False; out.append(''); continue
        if t is not None and t[0]=='!':
            if t!='!-': out.append(t[1:])
            continue
        def need(fs,sep,skip=lambda f:False):
            idx=[j for j,f in enumerate(fs) if C.search(f) and not skip(f)]; v=[y.strip() for y in t.split(sep)] if t else []
            if len(v)!=len(idx): bad.append((i,s,t)); return fs
            for j,y in zip(idx,v): fs[j]=y
            return fs
        if s[0]=='|':
            c=[x.strip() for x in s.strip('|').split('|')]; st=[x.startswith('*') and not x.startswith('**') for x in c]; d=need([x.lstrip('*') if a else x for x,a in zip(c,st)],' | ' if t and ' | ' in t else '|',lambda f:bool(BR.match(f)))
            d=[pron(x,l) if BR.match(x) and C.search(x) and x in c else x for x in d]
            out.append('| '+' | '.join(('*' if a else '')+x for x,a in zip(d,st))+' |'); continue
        if s[0]=='>':
            a,b=s.split(' = ',1); 
            if t is None: bad.append((i,s,t))
            out.append(a+' = '+(t or b)); continue
        if s[0]=='?': inq=True; out.append(s[:3]+need([s[3:]],'\x00')[0]); continue
        if inq:
            f=[x.strip() for x in s.split('||')]; o=f[:]; f=need(f,'||'); 
            for j in (0,1):
                if j<len(f) and C.search(o[j]): f[j]='§'+f[j]
            out.append(' || '.join(f)); continue
        if not C.search(s):
            if t: bad.append((i,s,t))
            out.append(s); continue
        m=re.match(r'@\w+ |## \w+ \| |### |~\w+ |- |\d+\. ',s); p=m[0] if m else ''
        if t is None: bad.append((i,s,t)); t=s[len(p):]
        if 'галочку' in s and p=='### ': p='### ✓'
        out.append(p+t)
    for k in T: bad.append((k,'зайвий',T[k]))
    r='\n'.join(out)
    for a,b in sub: r=r.replace(a,b)
    open(f'{H}/lekce/{n:02d}.{part}.{l}.txt','w',encoding='utf-8').write('# згенеровано sklad.py з preklad/\n'.replace('# ','@gen ')+r)
    print(l,part,'OK' if not bad else f'ПОМИЛОК {len(bad)}'); 
    for b in bad: print('  ',b)
    if l in('en','vi'):
        for i,x in enumerate(r.split('\n'),1):
            if C.search(x): print('  кирилиця',i,x)
S={('p','ru'):[('z Kyjeva','z Almaty'),('Andrij Koval','Andrej Volkov'),('A. Koval','A. Volkov'),('Koval |','Volkov |'),('tady Koval','tady Volkov'),('Tady Koval','Tady Volkov'),('Kovale','Volkove'),('Andrij','Andrej'),('á, en, dé, er, í, jé','á, en, dé, er, é, jé'),('Ká, ó, vé, á, el','Vé, ó, el, ká, ó, vé'),('ká, ó, vé, á, el','vé, ó, el, ká, ó, vé')],
('p','en'):[('z Kyjeva','z Londýna'),('Andrij Koval','Adam Miller'),('A. Koval','A. Miller'),('Koval |','Miller |'),('tady Koval','tady Miller'),('Tady Koval','Tady Miller'),('Kovale','Millere'),('Andrij','Adam'),('á, en, dé, er, í, jé','á, dé, á, em'),('Ká, ó, vé, á, el','Em, í, el, el, é, er'),('ká, ó, vé, á, el','em, í, el, el, é, er')],
('p','vi'):[('z Kyjeva','z Hanoje'),('Andrij Koval','Minh Pham'),('A. Koval','M. Pham'),('Koval |','Pham |'),('tady Koval','tady Pham'),('Tady Koval','Tady Pham'),('Kovale','Phame'),('Andrij','Minh'),('á, en, dé, er, í, jé','em, í, en, há'),('Ká, ó, vé, á, el','Pé, há, á, em'),('ká, ó, vé, á, el','pé, há, á, em')]}
if __name__=='__main__':
    for f in sorted(os.listdir(H+'/preklad')):
        m=re.match(r'(\d\d)\.([tp])\.(\w\w)\.tr$',f)
        if m: build(int(m[1]),m[2],m[3],S.get((m[2],m[3]),()))
