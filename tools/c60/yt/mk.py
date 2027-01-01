import json,subprocess,re,os
V='/home/claude/zkouska-a2/tools/yt/voice/'; Y='/home/claude/c60yt/'; U='/home/claude/c60up/'
import sys,importlib; sys.path.insert(0,'.'); M=importlib.import_module(sys.argv[1]); S=M.S  # python3 mk.py s02
run=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
sec=lambda t:sum(float(v)*m for v,m in zip(t.replace(',','.').split(':'),(3600,60,1)))
ft=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
EN=dict(cs='Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu.',uk='Аудіокурс «Zkouška A2 do sluchátek» можна купити, посилання в описі.',ru='Аудиокурс «Zkouška A2 do sluchátek» можно купить, ссылка в описании.',en='You can buy the audio course “Zkouška A2 do sluchátek”; the link is in the description.',vi='Bạn có thể mua khóa học audio “Zkouška A2 do sluchátek”, đường dẫn ở phần mô tả.')
OD=dict(cs='Líbí se vám lekce? Odebírejte náš kanál! Jmenuje se Zkouška A2 nanečisto.',uk='Подобається урок? Підпишіться на наш канал! Він називається Zkouška A2 nanečisto.',ru='Нравится урок? Подпишитесь на наш канал! Он называется Zkouška A2 nanečisto.',en='Do you like the lesson? Subscribe to our channel! It is called Zkouška A2 nanečisto.',vi='Bạn thích bài học không? Hãy đăng ký kênh Zkouška A2 nanečisto!')
for s in S:
    json.dump(s,open('spec.json','w')); subprocess.run(['node','mk.js','spec.json'],check=True,env={**os.environ,'NODE_PATH':subprocess.getoutput('npm root -g')}); parts=[]; t0=0; cues={l:[] for l in EN}
    for i,g in enumerate(s['segs']):
        o=f"{s['id']}_{i}.ts"; enc=['-r','25','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2','-b:a','192k']
        if g.get('end'):
            k,a,b=g['v']; d=b-a+2.6
            run('-loop','1','-t',str(d),'-i',f"{s['id']}_{i}.png",'-ss',str(a),'-t',str(b-a),'-i',(k if '/' in k else V+k+'.mp3'),'-filter_complex','[1:a]aresample=44100,afade=t=in:d=0.05,adelay=600|600,apad[a]','-map','0:v','-map','[a]','-t',str(d),*enc,o)
            for l in EN: cues[l].append((t0+.6,t0+.6+b-a,(OD if g['end']=='rano' else EN)[l]))
        else:
            d=g['b']-g['a']
            run('-ss',str(g['a']),'-t',str(d),'-i',U+s['file'],'-i',f"{s['id']}_{i}.png",'-filter_complex',f"[0:v]crop={g.get('w',1350)}:1080:{g['x']}:0,scale=1080:-2,pad=1080:1920:0:500+(864-ih)/2:color={g.get('bg',s['bg']).replace('#','0x')}[v];[v][1:v]overlay[o];[0:a]afade=t=in:d=0.04,afade=t=out:st={d-.06}:d=0.06[a]",'-map','[o]','-map','[a]',*enc,o)
            for l in EN:
                for x in open(f"{U}yt-upload/{s['key']}.{l}.srt",encoding='utf-8').read().replace('\r','').split('\n\n'):
                    q=x.strip().split('\n')
                    if len(q)<3: continue
                    a,b=map(sec,q[1].split(' --> '))
                    if a>=g['a']-.1 and a<g['b']-.3: cues[l].append((t0+max(0,a-g['a']),t0+min(d,b-g['a']),' '.join(q[2:])))
        t0+=d; parts.append(o)
    open('l.txt','w').write(''.join(f"file '{p}'\n" for p in parts)); run('-f','concat','-i','l.txt','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart',s['id']+'.mp4')
    for l in EN: open(f"{s['id']}.{l}.srt",'w',encoding='utf-8').write('\n'.join(f"{n+1}\n{ft(a)} --> {ft(b)}\n{x}\n" for n,(a,b,x) in enumerate(cues[l])))
    print(s['id'],t0,[len(c) for c in cues.values()])
    run('-i',s['id']+'.mp4','-vf','fps=1/4.5,scale=270:-1,tile=12x1','-frames:v','1',s['id']+'_chk.png')
