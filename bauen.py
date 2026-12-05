#!/usr/bin/env python3
"""Fasst alle status/*.json (eine Datei je Chat) zu alle.json zusammen.
Läuft automatisch als GitHub-Action bei jedem Push in status/ (.github/workflows/zusammenfassen.yml)."""
import json, os, glob, datetime
D = os.path.dirname(os.path.abspath(__file__))
chats = []
for f in sorted(glob.glob(os.path.join(D, 'status', '*.json'))):
    try:
        s = json.load(open(f, encoding='utf-8'))
        s.setdefault('chat', os.path.basename(f)[:-5]); s['datei'] = os.path.basename(f)
        chats.append(s)
    except Exception as e:
        chats.append({'chat': os.path.basename(f), 'zustand': 'pause', 'jetzt': 'Statusdatei kaputt: ' + str(e), 'aktualisiert': None, 'schritte': []})
json.dump({'gebaut': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), 'chats': chats},
          open(os.path.join(D, 'alle.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(chats), 'Chats -> alle.json')
