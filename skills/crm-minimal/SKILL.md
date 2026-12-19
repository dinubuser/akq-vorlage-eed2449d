---
name: crm-minimal
description: Kleines lokales CRM (SQLite) für den Akquise-Ablauf. Firmen erfassen, Kontakte notieren, Wiedervorlagen, endgültige Sperre bei Absage. Trigger «CRM», «Firma erfassen», «Kontakt notieren», «wer ist fällig», «sperren».
---

# CRM minimal

Eine Datei, eine Datenbank, keine Abhängigkeiten. Die Datenbank liegt lokal und kommt nie ins Git.

## Befehle

`python3 crm.py --db <PFAD> <befehl>` (oder Umgebungsvariable `CRM_DB`):

- `add "Name" --ort .. --mail .. [--region .. --branche .. --score ..]` Firma erfassen. Doppelte Mailadressen werden abgelehnt.
- `list [--status neu]` Übersicht.
- `log ID mail raus erstkontakt "Text" --faellig JJJJ-MM-TT` Kontakt notieren, Wiedervorlage setzen.
- `sperre ID "Grund"` Absage oder Abmeldung. Endgültig. `log ... raus` und der Versand lehnen gesperrte Firmen ab.
- `faellig` Wiedervorlagen bis heute.
- `export > firmen.csv` CSV auf der Standardausgabe.

## Regeln

- Jede Mail und jeder Anruf wird notiert, am selben Tag.
- Eine Sperre wird nie aufgehoben und nie umgangen (auch nicht über eine zweite Adresse derselben Firma).
- Echte Daten nie in ein öffentliches Repo.
