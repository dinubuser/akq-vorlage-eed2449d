---
name: absage-antwort
description: Höfliche, kurze Antwort auf Absagen, Abmeldungen und «kein Bedarf»-Mails im Akquise-Ablauf, plus endgültige Sperre im CRM. Trigger «Absage», «will keine Mails mehr», «bitte löschen», «kein Interesse».
---

# Absage und Abmeldung beantworten

Wer absagt oder sich abmeldet, bekommt eine kurze, freundliche Antwort und danach nie wieder Post.

## 1. Stil laden
Lies Skill `mein-ton` (Anrede, Du/Sie, Schluss).

## 2. Mail einordnen
- **Absage oder kein Bedarf:** danken, bestätigen, nichts mehr senden.
- **Abmeldung oder Bitte um Löschung:** zusätzlich bestätigen, dass die Daten gelöscht oder gesperrt werden.
- **Rückfrage oder Interesse:** keine Absage. Weiter mit dem Gespräch.
- **Unklar:** Mensch fragen, nichts senden.

## 3. Antwort schreiben (immer so kurz wie möglich)
```
Betreff: Aw: [Originalbetreff]

Guten Tag [Name]

Vielen Dank für Ihre Rückmeldung. Ich melde mich nicht mehr bei Ihnen.
[Bei Löschbitte: Ihre Angaben habe ich gelöscht bzw. gesperrt.]
[Der Entwurf Ihrer Webseite wird entfernt.]

Alles Gute für Ihren Betrieb.

[Grussformel und Unterschrift]
```
Nicht nachhaken, keine Gegenangebote, keine «Tür für später».

## 4. Sperre eintragen (Pflicht)
`python3 skills/crm-minimal/crm.py sperre <ID> "Absage per Mail am JJJJ-MM-TT"`

Danach ist die Firma endgültig gesperrt. `versand.py` bricht für sie ab. Sperre nie aufheben und nie über eine zweite Adresse derselben Firma umgehen. Vorschau-Seite entfernen oder offline nehmen (eigene Lösung eintragen).

## 5. Senden
Nur nach deinem ausdrücklichen Ja. Danach im Gesendet-Ordner prüfen.
