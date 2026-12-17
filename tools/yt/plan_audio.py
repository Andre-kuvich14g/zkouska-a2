"""MP3 přímo z plan.json (bez videa): python3 tools/yt/plan_audio.py <plan.json> <out.mp3> "<title>"."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
plan, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
P = json.load(open(plan)); T = f'/tmp/pa_{os.getpid()}'; os.makedirs(T, exist_ok=True)
parts = []
for i, s in enumerate(P['segs']):
    f = f'{T}/{i:04d}.wav'; d = s['dur']; sl = s['slide']
    if s.get('audio'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', s['audio'], '-af', f'apad=whole_dur={d}', '-t', f'{d}', '-ar', '44100', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True)
    elif str(sl.get('kind', '')).endswith('-wait') and sl.get('c') is not None:
        snd = os.path.join(HERE, 'sfx', 'ding.wav' if sl.get('c') == 1 else 'tick.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', snd, '-af', f'apad=whole_dur={d}', '-t', f'{d}', '-ar', '44100', '-ac', '1', '-c:a', 'pcm_s16le', f], check=True)
    else:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', f'{d}', '-c:a', 'pcm_s16le', f], check=True)
    parts.append(f)
open(f'{T}/l.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '1', '-b:a', '96k',
                '-metadata', f'title={title}', '-metadata', 'artist=Zkouška A2 nanečisto', out], check=True)
subprocess.run(['rm', '-rf', T]); print(out)
