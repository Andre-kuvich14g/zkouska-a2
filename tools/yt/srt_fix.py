"""Виправляє часові мітки «…:60,000» у srt (12.12.2026). python3 tools/yt/srt_fix.py yt-upload/*.srt"""
import re, sys
def fix(m):
    h, mi, s, ms = map(int, m.groups()); t = ((h * 60 + mi) * 60 + s) * 1000 + ms
    h, t = divmod(t, 3600000); mi, t = divmod(t, 60000); s, ms = divmod(t, 1000)
    return f'{h:02d}:{mi:02d}:{s:02d},{ms:03d}'
n = 0
for f in sys.argv[1:]:
    a = open(f, encoding='utf-8').read(); b = re.sub(r'(\d\d):(\d\d):(\d\d),(\d\d\d)', fix, a)
    if a != b: open(f, 'w', encoding='utf-8').write(b); n += 1; print('fixed', f)
print('files fixed:', n)
