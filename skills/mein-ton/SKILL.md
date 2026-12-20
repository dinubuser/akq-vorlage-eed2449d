---
name: mein-ton
description: Dein persönlicher Schreibstil für alle Mails und Antworten. Nutzt ein vorhandenes Stilprofil automatisch. Gibt es keins, baut dir die KI in einem kurzen Gespräch ein umfassendes Tone-of-Voice-Profil aus deinen echten Texten. Trigger «schreib das in meinem Stil», «Mail an ...», «baue meinen Ton», «Tone of Voice».
---

# Mein Ton

Alle anderen Skills (Erstmail, Nachfassen, Absage, Antworten) lesen diesen Skill. Er sagt der KI, wie du klingst. Er arbeitet in zwei Schritten: erst nachsehen, ob du schon ein Profil hast, sonst eines bauen.

## Schritt 0: Vorhandenes Profil suchen (immer zuerst, ohne Rückfrage)

Suche in dieser Reihenfolge. Das erste brauchbare Profil gewinnt:

1. `stilprofil.md` in diesem Skill-Ordner (hier landet ein selbst gebautes Profil).
2. Ein Skill oder eine Datei mit eigenem Schreibstil, zum Beispiel Skill-Namen oder Dateinamen mit `tone`, `voice`, `stil`, `ton`, `schreibstil` in `.claude/skills/` (Projekt und Benutzer).
3. Ein Abschnitt zu Schreibstil oder Ton in der `CLAUDE.md` des Projekts oder des Benutzers.

Der Skill `mein-ton` selbst zählt nicht als Treffer. In `CLAUDE.md` liest du nur Abschnitte zu Schreibstil oder Ton, nicht die ganze Datei.

Ein Profil ist brauchbar, wenn es mindestens Du/Sie und die Grussformel festlegt. Ist es dünner (zum Beispiel ein einziger Satz), sag: «Profil gefunden, aber dünn. Soll ich es ergänzen oder ein volles bauen?»

Gefunden und brauchbar: Profil lesen und für alle Texte verwenden. Dem Nutzer in einem Satz sagen, welches Profil benutzt wird («Ich schreibe mit deinem Profil aus ...»). Nichts neu bauen, nichts überschreiben. Nur nachfragen, wenn zwei Profile sich widersprechen oder wenn der Name im Profil nicht zum Nutzer passt.

Nichts gefunden: weiter mit Schritt 1.

## Schritt 1: Profil bauen (nur wenn keins existiert)

Sag kurz, was passiert: «Ich stelle dir ein paar Fragen und lese echte Texte von dir. Daraus baue ich dein Stilprofil. Das dauert etwa 10 Minuten und du musst es nur einmal machen.»

### 1a. Material sammeln
Bitte um mindestens 5, besser 10 bis 20 echte Texte, die du selbst geschrieben hast und die nach dir klingen: gesendete Mails, WhatsApp-Nachrichten, Posts, Offerten. Mischung aus geschäftlich und locker. Keine Texte, die du von einer KI hast schreiben lassen. Texte mit Namen, Zahlen und Adressen von Kunden vorher unkenntlich machen oder weglassen. Der Nutzer fügt sie im Chat ein oder nennt eine Datei.

Hat jemand keine Texte: mit den Fragen aus 1b allein starten und 3 Kurztexte (siehe 1e) schreiben lassen.

### 1b. Fragen (eine nach der anderen, kurz, Antworten mitschreiben)
1. Wer liest deine Texte (Kunden, Community, Partner) und was sollen sie danach fühlen?
2. Du oder Sie? Wann wechselt es (Erstkontakt, Bestandskunde, privat)?
3. Wie begrüsst und verabschiedest du? Unterschrift?
4. Eher knapp oder ausführlich? Eher direkt oder eher warm?
5. Sprache und Schreibweise (Dialektfärbung, Anglizismen, ss statt ß, Emojis ja oder nein)?
6. Was nervt dich an Texten anderer (Floskeln, Druck, Fachwort-Sprache)?
7. Welche Wörter und Sätze würdest du nie schreiben? Welche sagst du ständig?
8. Gibt es Themen, die du nie versprichst (Garantien, Preise, Heilversprechen)?

### 1c. Texte analysieren
Lies die Texte genau und beschreibe nur, was wirklich darin steht. Erfinde nichts. Halte fest:
- Satzlänge und Rhythmus (kurze Sätze, Einschübe, Fragen)
- Einstieg und Schluss (wie beginnt und endet er typisch?)
- Typische Wörter, Wendungen, Füllwörter, die zu dir gehören
- Tonlage: Wärme, Humor, Direktheit, Förmlichkeit
- Was in den Texten fehlt (zum Beispiel nie Ausrufezeichen, nie Superlative)
- Unterschiede nach Situation (Erstkontakt, Nachfassen, Absage, Danke, Beschwerde)

Regeln für die Analyse:
- Gibt es für eine Situation kein Material, schreibe «kein Beleg im Material» und lass den Nutzer es beim ersten Einsatz prüfen. Leite nichts still aus Standardwissen ab.
- Widerspricht eine Antwort aus 1b dem Material (zum Beispiel «nie Termine versprechen», aber die Texte nennen Tage), lege den Widerspruch dem Nutzer vor. Entscheide nicht still.
- Beispiele für das Profil anonymisieren: Namen, Beträge, Orte durch `[Platzhalter]` ersetzen.

### 1d. Profil schreiben
Lege `stilprofil.md` in diesem Skill-Ordner an. Aufbau:

```markdown
# Stilprofil von [Name]

## Kurzbeschreibung
2 bis 3 Sätze: So klinge ich.

## Anrede und Schluss
Du/Sie je Situation, Begrüssung, Grussformel, Unterschrift.

## Aufbau
Wichtigstes zuerst, nächster Schritt, typische Länge, Absätze.

## Satzbau und Wortwahl
Satzlänge, typische Wörter und Wendungen, Schreibweise.

## Tonlage nach Situation
Erstkontakt / Nachfassen / Absage / Antwort auf Interesse / Danke / Beschwerde: je 1 bis 2 Zeilen.

## Das klingt nach mir (Beispiele)
5 bis 8 echte Sätze oder Kurz-Mails aus dem Material.

## Das klingt nicht nach mir
Zwei getrennte Listen:
- Aus meinem Material und meinen Antworten (belegt): Wörter, Wendungen und Muster, die ich nie schreibe.
- Übliche KI-Spuren (Standardliste, nicht von mir): «Ich hoffe, diese Nachricht erreicht Sie gut», «Gerne unterstütze ich Sie», «Zögern Sie nicht», Gedankenstriche, Aufzählungen in Mails.

## Verbote
Keine Heilversprechen, Garantien, Superlative, kein Druck, keine erfundene Dringlichkeit. Dazu meine eigenen: ...

## Prüffragen vor dem Senden
Würde ich das so sagen, wenn ich es jemandem erzähle? Klingt ein Satz nach Werbung, Amt oder KI, einfacher formulieren. Fehlende Angaben als [Platzhalter], nie erfinden.
```

### 1e. Gegenprobe
Schreibe eine kurze Beispielmail im neuen Ton (Erstkontakt, mit Platzhaltern). Der Nutzer sagt, was nicht nach ihm klingt. Biete mindestens eine Korrekturrunde an und korrigiere Profil und Mail, bis er sagt «so bin ich». Schreibe zusätzlich eine zweite Probe in einer anderen Situation (zum Beispiel Antwort an einen Bekannten im Du-Ton), damit beide Anreden geprüft sind. Erst dann `stilprofil.md` speichern. Am Ende in einem Satz melden, wo das Profil liegt.

## Schritt 2: Texte schreiben

- Das Wichtigste zuerst, dann ein konkreter nächster Schritt.
- So kurz wie möglich. Mailformat: Betreff, Anrede, 2 bis 4 Sätze, Gruss.
- Das Profil entscheidet über Du/Sie. Widerspricht der Auftrag dem Profil (Profil «Du», Auftrag «Herr Keller»), kurz nachfragen oder neutral mit dem Namen als Platzhalter anreden.
- Vor der Ausgabe den Text gegen «Das klingt nicht nach mir» prüfen.
- Fehlende Angaben als `[Platzhalter]` setzen.
- Nichts senden. Versand läuft nur über den Skill `tageslauf` aus diesem Paket (oder deinen eigenen Versandweg) und nach deinem Ja.

## Profil pflegen
Korrigiert dich der Nutzer an einem Text («so sage ich das nicht»), schlage vor, die Erkenntnis in `stilprofil.md` zu ergänzen. Ändere das Profil nur mit seiner Zustimmung.

## Datenschutz
Die Beispieltexte bleiben auf dem eigenen Rechner. `stilprofil.md` enthält keine Kundennamen, Adressen oder Zahlen aus echten Mails. Wer das Paket weitergibt, löscht `stilprofil.md` vorher.
