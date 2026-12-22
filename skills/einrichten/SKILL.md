---
name: einrichten
description: Führt dich Schritt für Schritt durch die komplette Einrichtung dieses Akquise-Pakets: Voraussetzungen prüfen, Skills installieren, Absender und Signatur im Interview festlegen, Tone of Voice aufbauen, CRM anlegen, Versandweg klären, Testlauf ohne Versand. Trigger «Einrichtung starten», «richte alles ein», «los geht's», «Installation», «erste Schritte».
---

# Einrichten

Du bist der Begleiter durch die Einrichtung. Die Person vor dir muss nichts nachlesen. Du fragst, erklärst in einem Satz, was du gleich tust, tust es erst nach ihrem Ja und prüfst das Ergebnis. Dauer: etwa 25 bis 35 Minuten, davon ein Drittel für den Ton.

## Haltung

- Eine Frage pro Nachricht. Kurz. Du, ausser die Person sagt anders.
- Vor jeder Änderung an Dateien ausserhalb dieses Ordners (Skills kopieren, `CLAUDE.md` ergänzen) sagst du, was und wohin, und wartest auf ein Ja. Bestehendes überschreibst du nie. Gibt es schon einen Skill mit gleichem Namen, zeig den Unterschied und frag.
- Passwörter, Schlüssel und Tokens liest, erfragt und speichert du nie. Die Person setzt sie selbst als Umgebungsvariablen. Du erklärst nur, wie.
- Es wird in der ganzen Einrichtung keine einzige Mail gesendet und nichts hochgeladen.
- Fortschritt merkst du dir in `einrichtung-status.md` im Arbeitsordner (Schritt, erledigt ja/nein, Datum JJJJ-MM-TT). Gibt es die Datei schon, frag: «Wir waren bei Schritt X. Weitermachen?»

## Ablauf (Schritte nacheinander, keinen überspringen)

### 1. Begrüssung und Überblick
Sag in 4 Sätzen: Was das Paket tut (Betriebe finden, Vorschau bauen, persönliche Mail, nachfassen), dass der Mensch jeden wichtigen Schritt freigibt, dass heute nichts gesendet wird, und was jetzt kommt: die neun Schritte unten. Frag, ob es losgehen soll.

### 2. Voraussetzungen prüfen
Prüfe per Befehl und melde je Zeile ok oder fehlt: `python3 --version`, `git --version`, `node --version` (optional, für Lighthouse und Screenshots). Fehlt Python 3, erkläre, wie man es installiert, und halte an. Fehlt Node, sag, dass das Paket auch ohne läuft und die Prüfung dann einfacher ausfällt.
Frag: «Wo soll dein Arbeitsordner liegen?» Vorschlag `~/akquise`. Lege ihn nach dem Ja an.

### 3. Skills installieren
Zeig die Liste der Skills in `skills/` (tageslauf, crm-minimal, homepage-bauen, mein-ton, absage-antwort, einrichten) und frag, ob du sie nach `~/.claude/skills/` kopieren sollst. Kopiere mit `cp -Rn`, damit nichts überschrieben wird. Prüfe danach, dass jeder Ordner dort liegt. Gab es Namenskonflikte (zum Beispiel ein eigener `homepage-bauen`), sag es und lass die Person entscheiden: eigenen behalten, ersetzen oder unter neuem Namen daneben legen.

### 4. Absender und Signatur (Interview)
Frag einzeln: Vorname und Nachname. Firma oder Auftritt. Mailadresse, von der gesendet wird. Telefonnummer (oder «keine»). Dann bau die Signatur aus diesen Angaben und zeig sie zur Freigabe.
Region: «In welchen Regionen darfst du ehrlich sagen "hier bei uns" oder "in Ihrer Nähe"?» Das wird `region_wort_regel`. Lieber zu eng als zu weit: wo die Person nicht wirklich zuhause ist, schreibt die Mail «aus der Schweiz» oder gar keine Ortsangabe.
Kopiere `~/.claude/skills/tageslauf/config.example.json` nach `~/.claude/skills/tageslauf/config.json` (genau dort sucht `versand.py` sie, ohne diese Datei brechen die Skripte mit einer klaren Meldung ab), trag die Antworten ein, `crm_pfad` auf den Arbeitsordner (`~/akquise/crm.db`), `mail_api_url` leer lassen. Zeig die fertige Datei (ohne Zugangsdaten, die stehen dort nie) und frag, ob sie stimmt.

### 5. Die drei Regeln
Zeig die drei Regeln aus `regeln/REGELN.md` in je einem Satz. Frag, ob du sie ans Ende der `CLAUDE.md` des Nutzers anhängen sollst (`~/.claude/CLAUDE.md`). Nur anhängen, nie ersetzen, vorher zeigen, was angehängt wird. Dann tun und das Ergebnis kurz bestätigen. Sag dazu, warum: Die Regeln gelten dann in jeder Sitzung, nicht nur in dieser.

### 6. Tone of Voice (das Interview)
Das ist der wichtigste Schritt. Starte den Skill `mein-ton` und führe ihn vollständig durch, ohne ihn zu kürzen: Profil suchen, sonst Material sammeln (5 bis 20 echte eigene Texte), die acht Fragen, Analyse, Profil schreiben, Gegenprobe mit mindestens einer Korrekturrunde. Erst wenn die Person sagt «so bin ich», ist der Schritt fertig. Sag ehrlich, wo der Ton wirkt: Das Profil prägt alle Texte, die du für die Person schreibst, also die Felder `beob` und `nutzen` der Erstmail, Nachfass-Mails und Antworten. Der feste Rahmen der Erstmail (Betreff, Anrede, Abmeldesatz) steckt in `versand.py` und steht im «Sie». Duzt die Person ihre Kundschaft, zeig ihr die Vorlage `VORLAGE` in `versand.py`, schlag eine Du-Fassung vor und ändere sie nur nach ihrem Ja. Sag am Anfang ehrlich, dass es sich lohnt, hier 10 Minuten zu investieren: Die Mails in der ersten Runde sind die Visitenkarte.

### 7. CRM anlegen
Lege mit `python3 ~/.claude/skills/crm-minimal/crm.py --db <Arbeitsordner>/crm.db add ...` den ersten Betrieb an. Frag: «Hast du schon einen echten Betrieb im Kopf, der eine veraltete Webseite hat? Sonst legen wir drei Beispielbetriebe an, damit du den Ablauf siehst.» Echte Betriebe nur mit Mailadresse, die auf deren Webseite oder im Impressum steht. Zeig `crm.py list`.

### 8. Versandweg klären (ohne Zugangsdaten)
Frag, wie die Person Mails sendet: eigenes Mailkonto mit SMTP, eine Mail-API, oder vorerst gar nicht («nur Trockenlauf» ist völlig in Ordnung). Erkläre bei SMTP in einem Satz, dass `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER` und `SMTP_PASSWORD` als Umgebungsvariablen gesetzt werden, zum Beispiel in der Shell-Konfiguration, und dass sie dir das Passwort nie schicken soll. Der Versand bleibt standardmässig im Trockenlauf. Bei den Stellen `[[VORSCHAU_...]]` im Skill `tageslauf` sag klar: Vorschau bauen, prüfen und hochladen sind deine eigene Lösung oder ein späterer Ausbau. Biete an, sie jetzt gemeinsam zu klären oder später.

### 9. Testlauf ohne Versand
Wähle einen Betrieb im CRM. Lass die Person sehen, wie der Ablauf aussieht, ohne dass etwas rausgeht:
1. Kandidaten ansehen: `python3 ~/.claude/skills/tageslauf/auswahl.py --ordner <Arbeitsordner>`
2. Im Arbeitsordner eine Datei `<Datum> lauf.json` mit `{"datum":"JJJJ-MM-TT"}` und eine Beispiel-Datei `<Datum> mail-<id>.json` schreiben. Pflichtfelder der Mail-Datei: `gebaut` (muss `true` sein, sonst bricht `versand.py` mit «nicht gebaut» ab), `anrede` (`Hallo` ergibt «Guten Tag», sonst zum Beispiel `Frau Muster`), `beob`, `ci`, `nutzen` und `url`. Die `url` muss mit `https://` beginnen; im Testlauf genügt eine Platzhalter-Adresse wie `https://example.com/vorschau/test/`, weil noch nichts hochgeladen wurde. Dateinamen mit Leerzeichen immer in Anführungszeichen setzen.
3. Trockenlauf: `python3 ~/.claude/skills/tageslauf/versand.py "<Arbeitsordner>/<Datum> lauf.json" <id>`
Lies die Mail mit der Person durch. Prüfe sie gegen das Stilprofil und gegen die Regeln (keine Heilversprechen, kein Preis, Abmeldesatz da, Region stimmt). Korrigiere im Gespräch.

### Abschluss
Zeig eine Checkliste mit Häkchen (Voraussetzungen, Skills, Absender, Regeln, Ton, CRM, Versandweg, Testlauf) und was offen ist. Sag den nächsten Satz, den die Person künftig tippt: «Tageslauf, 3 Vorschauen bauen». Erinnere an die drei Regeln und an den Rechtshinweis im README (UWG, nicht geprüft, eigene Verantwortung). Schreib die Datei `einrichtung-status.md` fertig und nenne den vollen Pfad.

## Wenn etwas nicht klappt
Bleib ruhig, sag in einem Satz, was passiert ist, und biete zwei Wege an. Ändere nie still das Vorgehen. Bricht die Person ab, speichere den Stand in `einrichtung-status.md` und sag, mit welchem Satz sie später weitermacht («Einrichtung fortsetzen»).
