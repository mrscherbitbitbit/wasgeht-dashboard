#!/usr/bin/env python3
"""Baut die Seite für wasgeht-dashboard.pages.dev (Cloudflare Pages: Build-Befehl „python3 bauen.py“, Ausgabe „site“).
Liest alle status/*.json (eine Datei je Chat) und schreibt site/alle.json und site/index.html."""
import json, os, glob, shutil, datetime
D = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(D, 'site')
os.makedirs(SITE, exist_ok=True)
chats = []
for f in sorted(glob.glob(os.path.join(D, 'status', '*.json'))):
    try:
        s = json.load(open(f, encoding='utf-8'))
        s.setdefault('chat', os.path.basename(f)[:-5]); s['datei'] = os.path.basename(f)
        chats.append(s)
    except Exception as e:
        chats.append({'chat': os.path.basename(f), 'zustand': 'pause', 'jetzt': 'Statusdatei kaputt: ' + str(e), 'aktualisiert': None, 'schritte': []})
json.dump({'gebaut': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'chats': chats}, open(os.path.join(SITE, 'alle.json'), 'w', encoding='utf-8'), ensure_ascii=False)
shutil.copy(os.path.join(D, 'index.html'), os.path.join(SITE, 'index.html'))
open(os.path.join(SITE, '_headers'), 'w').write('/alle.json\n  Cache-Control: no-store\n')
print(len(chats), 'Chats ->', SITE)
