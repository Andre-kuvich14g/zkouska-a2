import wave,numpy as np,hashlib,json,os,subprocess,sys
from cut import *
SR=44100; O=R+'60dni/zvuk'; os.makedirs(O,exist_ok=True); W={}
def rd(x):
    if x[0]=='f':
        b=subprocess.run(['ffmpeg','-v','error','-i',x[1],'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; y=np.frombuffer(b,np.int16).astype(np.float32)/32768
        i=np.where(abs(y)>.01)[0]; y=y[max(0,i[0]-1500):i[-1]+2500]
    else:
        s,a,z=x[1],float(x[2]),float(x[3]); w=W.setdefault(s,wave.open(s+'.44.wav')); a=max(0,a-.05); w.setpos(int(a*SR)); y=np.frombuffer(w.readframes(int((z-a+.11)*SR)),np.int16).astype(np.float32)/32768
        L=len(key(x[4])) if len(x)>4 else 99
        if L>6 and len(y)/SR/(L+2.5)>.15:  # довгий хвіст (відлік, музика): лишаємо до першої паузи >= 0,45 с
            f=y[:len(y)//441*441].reshape(-1,441); e=np.sqrt((f**2).mean(1)); on=np.where(e>e[:max(60,int(L*9))].max()*.06)[0]; g=np.where(np.diff(on)>45)[0]
            for q in g:
                if (on[q]-on[0])/100/(L+2.5)>=.05: y=y[:min(len(y),(on[q]+9)*441)]; break
    y=y.copy(); n=int(.012*SR); y[:n]*=np.linspace(0,1,n); m=int(.04*SR); y[-m:]*=np.linspace(1,0,m)
    fr=y[:len(y)//441*441].reshape(-1,441); e=np.sqrt((fr**2).mean(1)); L=np.sqrt((e[e>e.max()*.2]**2).mean()); y*=min(.13/L,.89/abs(y).max(),6); return y
M={}; F=frags(); tot=0; dur=[]
for s in F:
    ks=words(s)
    if not ks or '_' in s or '…' in s or s[0] in '*-' : continue
    if all(len(w)==1 for w in ks) and not any(w in 'áéíóúý' for w in ks): continue
    c=comp(s)
    if not c: continue
    h=hashlib.sha1(s.encode()).hexdigest()[:12]; P=[]
    if len(c)==1 and c[0][0]=='v': c=[tuple(c[0])+(s,)]
    for i,x in enumerate(c):
        if i: P.append(np.zeros(int(.42*SR),np.float32))
        P.append(rd(x))
    y=np.concatenate(P); 
    if len(y)/SR/(len(key(s))+2.5)<.045: print('ОБРІЗАНО, пропуск:',s); continue
    dur.append((len(y)/SR/(len(key(s))+2.5),s,round(len(y)/SR,2),len(c)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-ar','24000','-b:a','40k',f'{O}/{h}.mp3'],input=(y*32767).astype(np.int16).tobytes(),check=True); M[s]=h; tot+=os.path.getsize(f'{O}/{h}.mp3')
json.dump(M,open(R+'tools/c60/zvuk.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
dur.sort(); print(len(M),tot//1024,'KB'); print('ШВИДКІ',dur[:25]); print('ПОВІЛЬНІ',dur[-40:])
