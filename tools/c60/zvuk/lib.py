import re,glob,os,sys,json,hashlib,wave,pickle
import numpy as np
sys.path.insert(0,'.'); from cov import cl,cues
SR=24000
def words(s): return re.sub(r'[^\wáčďéěíňóřšťúůýž]+',' ',s.lower().replace('_',' ')).split()
def atoms(t): return [x for x in re.split(r'(?<=[.!?…,:;–])\s+|\s+[–-]\s+|\n',t) if words(x)]
def key(t): return ' '.join(words(t))
def isq(t): return t.rstrip(' “"').endswith('?')
LIB={}  # key -> list of (score, src, a, z, q)
def build():
    st=[0,0]
    for f in sorted(glob.glob('Lekce*/*.srt')):
        m=re.search(r'Lekce (\d\d) - (\w+)\.cs',f); src=f'{m[1]}-{m[2]}'
        w=wave.open(src+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
        h=SR//100; n=len(x)//h; rms=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
        C=cues(f)
        for i,(a,z,t) in enumerate(C):
            if re.search(r'[♪\[]',t): continue
            A=atoms(t); k=len(A); 
            if not k: continue
            lo=max(a-.25,(C[i-1][1]+a)/2 if i else 0); hi=min(z+.35,(z+C[i+1][0])/2 if i+1<len(C) else z+.35)
            e=rms[int(lo*100):int(hi*100)]
            if len(e)<8 or e.max()<-38: continue
            on=e>max(e.max()-34,-47)
            idx=np.where(on)[0]; best=None
            for d in (60,50,42,35,30,25,20,16,13,10):
                runs=[]; s=p=idx[0]
                for j in idx[1:]:
                    if j-p>d: runs.append((s,p)); s=j
                    p=j
                runs.append((s,p)); runs=[r for r in runs if r[1]-r[0]>=6]
                if len(runs)==k:
                    L=[len(key(q)) for q in A]; D=[(r[1]-r[0]+1)/100 for r in runs]
                    r=[dd/(l+2.5) for dd,l in zip(D,L)]; 
                    if k==1 or (max(r)/min(r)<2.6): best=runs
                    break
            st[1]+=1
            whole=(idx[0],idx[-1])
            segs=best or None
            if segs: st[0]+=1
            def add(txt,s,p,sc):
                dur=(p-s+1)/100; L=len(key(txt)); rr=dur/(L+2.5)
                if rr<.03 or rr>.23: return
                LIB.setdefault(key(txt),[]).append((sc+abs(rr-.085)*8,src,lo+s/100,lo+p/100,isq(txt)))
            base=0 if src[:2]=='01' else 1
            add(t,*whole,base)
            if segs and k>1:
                for q in range(k):
                    for u in range(q,min(k,q+4)):
                        if u-q+1==k: continue
                        add(' '.join(A[q:u+1]),segs[q][0],segs[u][1],base+.6)
    print('репліки поділено',st)
    for k in LIB: LIB[k].sort()
if __name__=='__main__':
    build(); pickle.dump(LIB,open('lib.pkl','wb')); print(len(LIB))
    for k in ('byt','být','káva','á','bé','tady','tam','dobře','šťastný nový rok','á s čárkou','hotel'): print(k,[(round(s,2),r,round(a,2),round(z-a,2),q) for s,r,a,z,q in LIB.get(k,[])[:3]])
