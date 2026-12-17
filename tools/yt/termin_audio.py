"""Audio do kurzu «Reálná zkouška 2026 · Termín» (jen pro kupující – výstup do /home/claude/kurz_out/3_Bonus/Realna_zkouska, NE do gitu).
python3 tools/yt/termin_audio.py N [--hard] [--miss]
  bez --hard: normální stopa = zvuk z videa zk(60+N) (yt-upload/zk{60+N}.mp4) → MP3.
  --hard: těžký režim (jen ústní část): zkoušející rychleji (1,15×), pauza 3 s, zpětné otázky «A proč?», v M4 další odmítnutí.
  --miss: jen vypíše chybějící hlasy (JSON na stdout), nic nestaví.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import voice
from voice import EL_M, EL_F
from tts_cs import say_cs
from gen import masc, fem, cznum

N = int(sys.argv[1]); HARD = '--hard' in sys.argv; MISS = '--miss' in sys.argv
OUTD = os.environ.get('TERM_OUT', '/home/claude/kurz_out/3_Bonus/Realna_zkouska'); os.makedirs(OUTD, exist_ok=True)
V = json.load(open(os.path.join(ROOT, 'tools', 'yt', 'bonus', f'term{N:02d}.json'), encoding='utf-8'))
TMP = f'/tmp/term_audio_{N}'; os.makedirs(TMP, exist_ok=True)
FAST = 1.15
name = f"Realna_zkouska_Termin_{N:02d}_{V['term'].replace('.', '').replace(' ', '_').replace('(', '').replace(')', '')}"

if not HARD:
    mp4 = os.path.join(ROOT, 'yt-upload', f'zk{60 + N}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vn', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '1', '-b:a', '96k',
                    '-metadata', f"title=Reálná zkouška 2026 · Termín {N} ({V['term']})", '-metadata', 'artist=Zkouška A2 nanečisto', f'{OUTD}/{name}.mp3'], check=True)
    print(f'{OUTD}/{name}.mp3'); sys.exit()

SEQ = []  # (voice, text, pad, fast) | ('wait', n)
def say(t, v=EL_M, pad=0.6, fast=False): SEQ.append((v, t, pad, fast))
def ex(t, pad=0.4): say(fem(t), EL_F, pad, True)
def me(t, pad=0.6): say(masc(t), EL_M, pad, False)
def wait(n=3): SEQ.append(('wait', n))

S = V['speaking']
say(f"Těžký režim. Termín {cznum(N) if N > 1 else 'jedna'}. Zkoušející mluví rychleji a ptá se dál. Na odpověď máte jen tři sekundy. Když potřebujete víc času, zastavte nahrávku.", pad=1.0)
say('Mluvení, úloha jedna.', pad=0.5)
wq, wa = S['warm']; ex(wq); wait(); me(wa)
xs = S.get('x', [])
for ti, tp in enumerate(S['t1']):
    ex(f"Téma: {tp['topic']}.", 0.3)
    for qi, (q, a) in enumerate(zip(tp['questions'], tp['answers'])):
        ex(q); wait(); me(a)
        if qi == 1 and ti < len(xs):
            ex(xs[ti][0]); wait(); me(xs[ti][1])
say('Mluvení, úloha dvě. Dvě karty. Ptejte se celou větou.', pad=0.5)
for ci, c in enumerate(S['t2'], 1):
    say(f"Karta {'jedna' if ci == 1 else 'dvě'}. {c['situation']} {c['goal']} Zeptejte se: {', '.join(re.sub(r'\s*Kč', '', p.rstrip('?')).strip().lower() or 'cena' for p in c['points'][:3]).replace(', ,', ', cena,')} a na jednu vlastní otázku.", pad=0.6)
    for r, t in c['dialog']:
        if r == 'T': ex(t)
        else: wait(); me(t)
t3 = S['t3']
say(f"Mluvení, úloha tři. {t3['title']}. Mluvte v minulém čase, použijte všechny čtyři obrázky.", pad=0.5)
for p in t3['pictures']: say('Obrázek: ' + re.sub(r'^[^A-Za-zÀ-ž]+', '', p).strip(), EL_M, 0.3)
ex(t3['q']); wait(5)
for s in re.split(r'(?<=[.!?])\s+', masc(t3['model'])): me(s, 0.3)
t4 = S['t4']
say(f"Mluvení, úloha čtyři. Zkoušející je kamarádka, tykáte si. Možnosti: {', '.join(o['label'] for o in t4['options'])}.", pad=0.5)
dl = t4['dialog'][:-2] + [t4['dialog'][-2]] if False else t4['dialog']
# těžký režim: po «A proč…?» a zdůvodnění přijde další námitka (hard) místo souhlasu
cut = max(i for i, (r, t) in enumerate(dl) if r == 'U' and t.startswith('Protože')) + 1
for r, t in dl[:cut] + [list(x) for x in t4.get('hard', [])]:
    if r == 'T': ex(t)
    else: wait(); me(t)
say('Konec těžkého režimu. Zvládli jste to? Zkuste to ještě jednou a odpovídejte rychleji.', pad=1.5)

miss = []; parts = []
for i, it in enumerate(SEQ):
    if it[0] == 'wait': continue
    v, t, pad, fast = it
    p, d = voice.say(v, say_cs(t))
    if not p: miss.append(dict(k=voice.key(v, say_cs(t)), v=v, t=say_cs(t)))
if MISS or miss:
    print(json.dumps(miss, ensure_ascii=False)); sys.stderr.write(f'missing {len(miss)} / {sum(len(m["t"]) for m in miss)} chars\n'); sys.exit(0 if MISS else 1)

def sil(sec, f):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=44100:cl=mono', '-t', f'{sec:.2f}', '-c:a', 'pcm_s16le', f], check=True)
SFX = os.path.join(HERE, 'sfx')
k = 0
for it in SEQ:
    if it[0] == 'wait':
        for c in range(it[1]):
            f = f'{TMP}/{k:04d}.wav'; k += 1
            snd = os.path.join(SFX, 'ding.wav' if c == it[1] - 1 else 'tick.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', snd, '-af', 'apad=whole_dur=1', '-ar', '44100', '-ac', '1', '-t', '1', '-c:a', 'pcm_s16le', f], check=True); parts.append(f)
        continue
    v, t, pad, fast = it; p, d = voice.say(v, say_cs(t))
    f = f'{TMP}/{k:04d}.wav'; k += 1
    af = (f'atempo={FAST},' if fast else '') + f'apad=pad_dur={pad}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', af, '-ar', '44100', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True); parts.append(f)
lst = f'{TMP}/list.txt'; open(lst, 'w').write(''.join(f"file '{x}'\n" for x in parts))
out = f'{OUTD}/{name}_tezky_rezim.mp3'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '1', '-b:a', '96k',
                '-metadata', f"title=Reálná zkouška 2026 · Termín {N} · těžký režim", '-metadata', 'artist=Zkouška A2 nanečisto', out], check=True)
print(out, round(voice.dur(out)), 's')
