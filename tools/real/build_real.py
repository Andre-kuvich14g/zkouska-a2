"""Reálná zkouška 2026: tools/real/real_data.py -> data/real.json (formát webu; Čtení/Poslech zkopírováno z variant 1–10 jen kvůli kompatibilitě, na stránce se nepoužívá)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
from real_data import V
om = lambda icon: ['-'.join(f'{ord(c):X}' for c in icon if ord(c) != 0xFE0F)]
OMS = lambda s: [om(ch)[0] for ch in []]

def card(c):
    qs = [p for p in c['points']]
    # otázky kandidáta: vytvoříme přirozené otázky z replik (model) – zadané ručně v replies/own
    user_q = c.get('ask') or None
    return qs

def build():
    base = json.load(open(os.path.join(ROOT, 'data-variants.json')))['variants']
    out = []
    for i, v in enumerate(V):
        b = base[i]
        w1 = dict(v['w1']); w2 = dict(v['w2'])
        w2['prompts'] = [dict(icon=p['icon'], q=p['q'], om=om(p['icon'])) for p in w2['prompts']]
        s1 = [dict(topic=t['topic'], questions=[q for q, a in t['qa']], answers=[a for q, a in t['qa']]) for t in v['s1']]
        s2 = []
        for c in v['s2']:
            asks = c['ask']
            dlg = [['T', 'Dobrý den. Co pro vás můžu udělat?'], ['U', 'Dobrý den, ' + asks[0][0].lower() + asks[0][1:]]]
            dlg += [['T', c['replies'][0]]]
            for k in (1, 2): dlg += [['U', asks[k]], ['T', c['replies'][k]]]
            dlg += [['U', c['own'][0]], ['T', c['own'][1]], ['U', 'Děkuju za informace. Na shledanou.'], ['T', c['close']]]
            s2.append(dict(situation=c['situation'], goal=c['goal'], points=c['points'] + ['…? (vaše otázka)'],
                           examiner=dict(open='Dobrý den. Co pro vás můžu udělat?', replies=c['replies'], own=c['own'][1], close=c['close']),
                           model='Dobrý den, ' + ' '.join([asks[0][0].lower() + asks[0][1:]] + asks[1:3] + [c['own'][0]]), dialog=dlg))
        t3 = v['s3']
        s3 = dict(title=t3['title'], q=t3['q'], pictures=t3['pictures'], model=t3['model'],
                  om=[[f'{ord(ch):X}' for ch in p.split(' ')[0] if ord(ch) not in (0xFE0F, 0x200D)] for p in t3['pictures']])
        t4 = v['s4']; opts = t4['options']; o = t4['order']; ex = t4['examiner']
        lab = lambda k: opts[k]['label']
        dlg = [['T', t4['situation'] + ' Máš nějaký nápad? Můžeš vybírat z těchto možností.'],
               ['U', f'Můžeme zkusit {lab(o[0])}.' if False else f'Co třeba {lab(o[0])}?'], ['T', ex[0]],
               ['U', f'Tak {lab(o[1])}?'], ['T', ex[1]],
               ['U', f'Tak {lab(o[2])}.'], ['T', ex[2]], ['U', t4['why']], ['T', t4['end']]]
        s4 = dict(situation=t4['situation'], options=[dict(icon=x['icon'], label=x['label'], om=om(x['icon'])) for x in opts],
                  examiner=ex, model=' – '.join([f'Co třeba {lab(o[0])}?', f'Tak {lab(o[1])}?', f'Tak {lab(o[2])}.', t4['why'], t4['end']]), dialog=dlg)
        out.append(dict(id=i + 1, real=True, reading=b['reading'], listening=b['listening'],
                        writing=dict(t1=w1, t2=w2), speaking=dict(t1=s1, t2=s2, t3=s3, t4=s4)))
    return out

if __name__ == '__main__':
    out = build()
    json.dump(dict(format='real-2026', variants=out), open(os.path.join(ROOT, 'data', 'real.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'variant')
