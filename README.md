# Akquise-Ablauf «Vom Fund zur neuen Homepage» (Vorlage, Version 1.2.2)

Ein Paket aus Claude-Code-Skills und kleinen Skripten. Die KI findet und prüft Betriebe mit veralteter Webseite, baut für jeden eine Vorschau und schreibt eine persönliche Mail. Der Mensch entscheidet über jeden wichtigen Schritt.

Das Paket ist bereinigt und enthält keine echten Daten. Du füllst Absender, Ton und Versandweg selbst ein.

## Der Ablauf in 12 Schritten

1. Firmen finden
2. CRM und Auswahl
3. Vorschau bauen
4. Prüfen
5. Ich schaue drüber (**mein Ja nötig**)
6. Freigeben und hochladen (**mein Ja nötig**)
7. Persönliche Mail (**mein Ja nötig**)
8. Alles notieren
9. Nachfassen (**mein Ja nötig**)
10. Antwort: Interesse oder Absage mit Sperre (**mein Ja nötig**)
11. Gespräch und Anpassen
12. Livegang

Details je Schritt: [docs/ABLAUF.md](docs/ABLAUF.md).

## Voraussetzungen

- Claude Code mit Abo
- Python 3 (nur Standardbibliothek)
- Ein Mailkonto mit SMTP-Zugang oder eine eigene Mail-API
- Optional: Node.js für Lighthouse und Screenshots

## Schnellstart: Claude führt dich durch alles

1. Dieses Paket herunterladen (ZIP entpacken oder `git clone`).
2. Den Ordner in Claude Code öffnen: `cd akquise-ablauf-vorlage && claude`
3. Schreib: **«Einrichtung starten»**

Der Skill `einrichten` begleitet dich dann in etwa 30 Minuten durch alles: Voraussetzungen prüfen, Skills installieren, Absender und Signatur im Interview festlegen, die drei Regeln übernehmen, dein Stilprofil (Tone of Voice) in einem Gespräch aufbauen, das CRM anlegen, den Versandweg klären und einen Testlauf ohne Versand machen. Er fragt vor jeder Änderung, überschreibt nichts und liest nie ein Passwort. Heute geht keine Mail raus.

Du kannst auch alles von Hand machen, so wie unten beschrieben.

## Installation von Hand

```
git clone <dieses-repo> akquise-ablauf-vorlage
cd akquise-ablauf-vorlage
cp -Rn skills/* ~/.claude/skills/
cp ~/.claude/skills/tageslauf/config.example.json ~/.claude/skills/tageslauf/config.json
```

Hast du schon eigene Skills mit ähnlicher Aufgabe (Webseiten, Mails, CRM, Schreibstil), kopiere nichts blind: `cp -n` überschreibt nichts, aber du bekommst dann zwei ähnliche Skills. Besser ist der Weg über «Einrichtung starten»: Claude vergleicht dein Bestehendes mit dem Paket und baut deine vorhandenen Skills aus, statt neue daneben zu legen.

Dann `config.json` ausfüllen: Absender, Signatur, `crm_pfad`, optional `mail_api_url`, `region_wort_regel` (Regionen, in denen «hier bei uns» stimmt). Die drei Regeln aus [regeln/REGELN.md](regeln/REGELN.md) in die eigene `CLAUDE.md` kopieren. Den Skill `mein-ton` starten: Er nutzt dein vorhandenes Stilprofil oder baut dir in einem kurzen Gespräch eins.

Zugangsdaten für den Versand setzt du als Umgebungsvariablen (`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, bei einer API `MAIL_API_TOKEN`). Sie stehen nie im Code, nie in der config und nie im Chat.

## Erster Lauf in 7 Schritten

1. CRM anlegen und 3 bis 5 Betriebe erfassen: `python3 skills/crm-minimal/crm.py --db ~/akquise/crm.db add "Beispiel Garage AG" --ort Beispielstadt --mail info@example.com`
2. `mein-ton` starten (nutzt ein vorhandenes Stilprofil oder baut ein neues).
3. Kandidaten ansehen: `python3 skills/tageslauf/auswahl.py --ordner <Arbeitsordner>`
4. Claude sagen: «Tageslauf, 3 Vorschauen bauen». Er folgt `skills/tageslauf/SKILL.md`.
5. Ergebnisse prüfen und erst bei Gefallen **Ja** sagen zum Hochladen.
6. Die Vorschau-URL in die `mail-<id>.json` eintragen, dann den **Trockenlauf** lesen: `python3 skills/tageslauf/versand.py "<Arbeitsordner>/<Datum> lauf.json" 1`
7. Nur wenn alles stimmt: mit `--senden` verschicken. Nach 7 Tagen mit `crm.py faellig` nachfassen.

## Die drei Regeln

1. **Der Mensch entscheidet.** Freigeben, hochladen und senden nur nach deinem Ja, pro Runde neu. Der Versand läuft standardmässig im Trockenlauf.
2. **Einzeln und ehrlich.** Persönliche Mails mit Abmeldesatz. Eine Absage ist eine endgültige Sperre. Keine Heilversprechen, keine Garantien, keine Preise in der Erstmail.
3. **Daten und Schlüssel bleiben lokal.** CRM, Listen und Mail-JSONs gehören nie in ein öffentliches Repo. Passwörter liest nur das Skript, nie die KI.

Volltext: [regeln/REGELN.md](regeln/REGELN.md).

## Inhalt

- `skills/einrichten/` Geführte Einrichtung mit Interview (Start: «Einrichtung starten»)
- `skills/tageslauf/` Auswahl, Bau-Auftrag, Versand (Trockenlauf als Standard)
- `skills/crm-minimal/` SQLite-CRM mit Tabellen `firmen` und `kontakte`
- `skills/homepage-bauen/` Ablauf zum Bauen und Prüfen einer Homepage
- `skills/mein-ton/` Schreibstil: nutzt dein Profil oder baut ein Tone-of-Voice-Profil
- `skills/absage-antwort/` Antworten auf Absagen und Abmeldungen, mit Sperre
- `regeln/`, `docs/`

## Optional und nicht enthalten

- **prospecting:** Für Schritt 1 (Firmen finden) gibt es frei verfügbare Skills dieses Namens, zum Beispiel aus Marketing-Skills-Sammlungen. Sie sind nicht Teil dieser Vorlage. Prüfe Herkunft und Lizenz selbst.
- **Design-Systeme:** Die Sammlung `references/design-systems/` aus dem Originalskill ist weggelassen. Sie beschreibt Marken-Designsysteme, stammt aus einer weiteren Quelle mit eigenem Lizenztext, der hier fehlt. Das mitgelieferte Skript `extract_design_tokens.py` (MIT, Lizenz liegt bei) funktioniert auch ohne sie.
- **Eigene Lösungen** für Vorschau-Gerüst, Vorschau-Prüfung, Hochladen, Rechnung und Mail-Programm trägst du an den Stellen `[[...]]` selbst ein.

## Haftungs- und Rechtshinweis

Diese Vorlage ist keine Rechtsberatung. Du bist selbst verantwortlich für jede Mail und jeden Anruf.

- **Schweiz:** Das Bundesgesetz gegen den unlauteren Wettbewerb (UWG) regelt Massenwerbung und Werbeanrufe. Relevant sind Art. 3 Abs. 1 lit. o (Massenwerbung braucht korrekte Absenderangabe und einen Hinweis zur Ablehnung, ohne Einwilligung gelten strenge Grenzen) und lit. u (Sterneintrag im Verzeichnis: keine Werbeanrufe). Darum: einzelne, persönliche Mails, klarer Absender, Abmeldesatz, Absagen sofort sperren, Sterneinträge respektieren.
- **EU und andere Länder:** Es gelten oft strengere Regeln (zum Beispiel vorherige Einwilligung für Werbemails). Prüfe das für dein Land selbst, bevor du Mails an Betriebe dort sendest.
- Die Autorinnen und Autoren übernehmen keine Haftung für die Nutzung. Prüfe die geltenden Gesetze und lass dich im Zweifel beraten.

## Lizenz

MIT, siehe [LICENSE](LICENSE). Fremdmaterial behält seine Lizenz: `skills/homepage-bauen/scripts/extract_design_tokens.py` (MIT, `skills/homepage-bauen/LICENSE-xiaopu-MIT.txt`).
