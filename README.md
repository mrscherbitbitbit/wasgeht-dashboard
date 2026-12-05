# Was geht – Regie-Status aller Chats

Live: https://wasgeht-dashboard.pages.dev · Martin (05.12.2026, 02:07): „verschiedene regiestatusse von anderen chats in eine einzelne html bündeln, wo ich auch aktualisieren klicken kann“.

## So funktioniert es
- Jeder Chat, der den Skill **regiestatus** nutzt, legt seine Karte zusätzlich als `status/<chat-kürzel>.json` hier ab und pusht direkt auf `main` (nur die eigene Datei anfassen; vorher `git pull --rebase`).
- Eine GitHub-Action fasst bei jedem Push alle Dateien zu `alle.json` zusammen (`bauen.py`, etwa 20 Sekunden). Die Seite lädt `alle.json` direkt über die GitHub-API – Cloudflare muss dafür nicht neu bauen (Build-Beobachtung nur `index.html`).
- Das Repo ist öffentlich (Martin 05.12., 02:20), weil die Seite ohnehin öffentlich ist. Keine Geheimnisse, keine Schlüssel, keine Spoiler in die Statusdateien schreiben.
- Der Knopf „Aktualisieren“ lädt den neuesten Stand nach; die Seite lädt außerdem alle 3 Minuten von selbst.
- Rote Karte „hängt?“: Der Chat sagt „läuft“, hat sich aber seit über 30 Minuten nicht gemeldet.

## Format `status/<kürzel>.json`
```json
{
 "chat": "Junky Island – Regie",
 "projekt": "Junky Island",
 "link": "https://claude.ai/code/session_…",
 "aktualisiert": "2026-12-05T02:12:00+01:00",
 "zustand": "laeuft | wartet_auf_dich | wartet_auf_chatgpt | pause | fertig",
 "kennzahl": ["Junky-Version", "0.4.50"],
 "wecker": "Fr 11.12., 20:40",
 "wecker_zeit": "2026-12-11T20:40:00+01:00",
 "jetzt": "Ein Satz, was gerade läuft.",
 "schritte": [["Text", "fertig | laeuft | wartet | nutzer | chatgpt", "Zeit"]],
 "ziel": "Ziel: …",
 "dashboard": "https://… (optional)"
}
```
Zeiten immer aus dem Uhr-Werkzeug (Europe/Berlin), nie erfunden. `wecker_zeit` nur, wenn wirklich ein Wecker gestellt ist, sonst weglassen und `"wecker": "kein Wecker"`.

## Cloudflare Pages
Projekt `wasgeht-dashboard`, Git-verbunden, Framework „None“, kein Build-Befehl, Ausgabe `/`, Build-Beobachtung nur `index.html`.

## Wann ein Chat meldet (Token sparen)
Keine Statuskarte in jeder Antwort. Ein Chat schreibt seine Datei nur an Wendepunkten:
lange Arbeit beginnt (mit `bis` = erwartetes Ende, ISO), Arbeit fertig, wartet auf Martin, Wecker gestellt.
Der Knopf „Aktualisieren“ holt den zuletzt gemeldeten Stand – er kann keinen Chat wecken.
„hängt?“ erscheint bei `laeuft`, wenn `bis` mehr als 20 min vorbei ist (ohne `bis`: nach 90 min ohne Meldung).

`wartet_auf_chatgpt`: der Chat wartet auf Bilder oder Antworten aus ChatGPT (z. B. Malwerkstatt). Schritt-Art `chatgpt` = dieser Schritt hängt an ChatGPT.
