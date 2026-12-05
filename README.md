# Was geht – Regie-Status aller Chats

Live: https://wasgeht-dashboard.pages.dev · Martin (05.12.2026, 02:07): „verschiedene regiestatusse von anderen chats in eine einzelne html bündeln, wo ich auch aktualisieren klicken kann“.

## So funktioniert es
- Jeder Chat, der den Skill **regiestatus** nutzt, legt seine Karte zusätzlich als `status/<chat-kürzel>.json` hier ab und pusht direkt auf `main` (nur die eigene Datei anfassen; vorher `git pull --rebase`).
- Cloudflare Pages baut bei jedem Push neu (`python3 bauen.py`, Ausgabe `site`) – etwa eine Minute später ist der Stand online.
- Der Knopf „Aktualisieren“ lädt den neuesten Stand nach; die Seite lädt außerdem alle 2 Minuten von selbst.
- Rote Karte „hängt?“: Der Chat sagt „läuft“, hat sich aber seit über 30 Minuten nicht gemeldet.

## Format `status/<kürzel>.json`
```json
{
 "chat": "Junky Island – Regie",
 "projekt": "Junky Island",
 "link": "https://claude.ai/code/session_…",
 "aktualisiert": "2026-12-05T02:12:00+01:00",
 "zustand": "laeuft | wartet_auf_dich | pause | fertig",
 "kennzahl": ["Junky-Version", "0.4.50"],
 "wecker": "Fr 11.12., 20:40",
 "wecker_zeit": "2026-12-11T20:40:00+01:00",
 "jetzt": "Ein Satz, was gerade läuft.",
 "schritte": [["Text", "fertig | laeuft | wartet | nutzer", "Zeit"]],
 "ziel": "Ziel: …",
 "dashboard": "https://… (optional)"
}
```
Zeiten immer aus dem Uhr-Werkzeug (Europe/Berlin), nie erfunden. `wecker_zeit` nur, wenn wirklich ein Wecker gestellt ist, sonst weglassen und `"wecker": "kein Wecker"`.

## Neu bauen lokal
`python3 bauen.py` → `site/`
