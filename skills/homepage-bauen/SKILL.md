---
name: homepage-bauen
description: Fester Ablauf für neue oder umgebaute Homepages. Brief, Branding der alten Seite auslesen, Richtung wählen, bauen, Endprüfung (Regeln, Barrierefreiheit, Lighthouse, Handy), Vorschau-Link. Trigger «Homepage für X», «Webseite für X bauen», «Redesign von X», «homepage-bauen».
argument-hint: "<Kunde oder URL der alten Seite>"
---

# Homepage bauen

Ein Ablauf, damit jede Seite dieselbe Qualitätskontrolle durchläuft. Nichts davon ersetzt die Freigabe durch den Menschen.

## Harte Regeln

- Nie live stellen ohne ausdrückliches Go. Vorschau freigeben und hochladen nur auf dein Wort.
- Formulare auf Live-Seiten nie absenden (echte Mails).
- Passwörter nie lesen oder ausgeben. Zugangsdaten verwendet nur das Deploy-Skript.
- Inhalte und Preise eines Betriebs 1:1 übernehmen, nichts erfinden. Fehlt etwas, Platzhalter `[[FEHLT: ...]]` setzen und am Schluss auflisten.
- Pro Projekt nur EIN Bauleiter (ein Design-Skill). Weitere Skills prüfen nur.
- Projektordner ausserhalb von Notiz-Vaults, ohne `node_modules` oder Renders im Wissensspeicher.

## Schritt 1: Brief (kurz, eine Frage pro Nachricht)

Kläre nur, was fehlt: Wer ist der Betrieb, was bietet er an, für wen? Ziel der Seite (Anruf, Termin, Anfrage, Kauf)? Alte Seite (URL), Vorbilder? Was muss bleiben (Logo, Farben, Texte)? Ergebnis als `BRIEF.md` (Ziel, Zielgruppe, Inhalte, Muss/Darf/Nie).

Im `BRIEF.md` zusätzlich eine **Gefühlskurve**: pro Abschnitt eine Zeile «Abschnitt: was der Besucher fühlen soll», genau ein Höhepunkt, und ein Satz «Nach dem Besuch sagt man: ...».

## Schritt 2: Bestand auslesen

- Branding (Farben, Schriften, Logo) und Inhalte (Texte, Öffnungszeiten, Kontakt) der alten Seite mit einem Scraping-Werkzeug deiner Wahl auslesen.
- Design-Tokens im Detail: `python3 -I scripts/extract_design_tokens.py --url <URL>` (liest nur, schreibt nur auf die Standardausgabe).
- Vorbild-Seiten: Screenshots bei 390 und 1440 px als Gefühlsvorlage, nie zum Kopieren von Texten, Bildern oder Logo.
- Eine Sammlung guter Webseiten als Quelle: siehe `docs/VORLAGEN-WIKI.md` (Ausblick).
- Bilder der alten Seite nach `bilder/`, Herkunft im `BRIEF.md`.

### Social-Kanäle prüfen
Nur verlinken, was sicher dem Betrieb gehört (Name UND Ort oder Telefon stimmen) und aktiv ist (letzter Beitrag jünger als 12 Monate). Ergebnis als Tabelle im `BRIEF.md`. Unbestätigte Kanäle erst nach deinem Ja einbauen.

### Fotos und Videos
Reihenfolge: Material vom Betrieb, alte Website, bestätigte Social-Kanäle (nur selbst gepostete Beiträge), freie Stockbilder (Lizenz notieren). KI-Bilder nur für Stimmung, nie als «echtes» Foto von Team, Räumen oder Produkten. Rechte vor dem Livegang vom Betrieb bestätigen lassen. Erkennbare Personen und Kinder nur mit ausdrücklicher Bestätigung. Herkunft jedes Bildes in `bilder/QUELLEN.md`. Bezahlte Dienste: vorher Kosten klären.

## Schritt 3: Richtung wählen

2 Richtungen in je 2 Sätzen vorschlagen (Stimmung, Farben, Schriften, Aufbau), der Mensch wählt. Bestehende Markenfarben haben Vorrang. Bei Unsicherheit 3 bis 4 deutlich verschiedene Start-Entwürfe mit Platzhaltern zeigen, dann bauen. Im Tageslauf-Betrieb gibt der Auftrag die Richtung vor.

## Schritt 4: Bauen

- Statisches HTML/CSS als Standard (eine `index.html`, Bilder in `bilder/`).
- Schriften lokal einbinden (Datenschutz), nicht von Fremdservern laden.
- Pflicht: Impressum und Datenschutz (verlinkt oder als Platzhalter), Kontakt auf dem Handy ohne Scrollen sichtbar, `lang`, Title, Meta-Description.
- Fotos aufbereiten: WebP in zwei Grössen (`srcset`), `width`, `height`, deutscher `alt`, `loading="lazy"` unterhalb des ersten Bildschirms.
- Videos kurz (5 bis 15 s), ohne Ton, unter 2 MB, Posterbild, bei reduzierter Bewegung nur Poster.
- Keine eingebetteten Social-Feeds oder Widgets (Fremdskripte, Cookies).
- Optionale Design-Skills (z.B. für Gestaltung und Bewegung) kannst du ergänzen, sie gehören nicht zu dieser Vorlage.

## Schritt 5: Endprüfung (Befunde beheben, dann nochmals prüfen)

Lokal per `python3 -m http.server` servieren, nicht als Datei öffnen.
1. Web-Richtlinien-Prüfung (z.B. «Web Interface Guidelines»).
2. Barrierefreiheit: Kontrast, Labels, Tastatur (axe, AccessLint oder Ähnliches).
3. Lighthouse, Ziel je ab 90 (Performance, Barrierefreiheit, Best Practices, SEO).
4. Alle Links und Buttons klicken, kein horizontales Scrollen.
5. Scroll-Raster bei 390 und 1440 px (`scripts/scroll_raster.js`, Animationen aus), Kontaktbogen mit ffmpeg bauen und ansehen: tote Flächen, zu kleiner Text, fehlende Bilder, wirkt der Höhepunkt der Gefühlskurve?

Ergebnis als Tabelle: Prüfung, vorher, nachher, was offen ist.

## Schritt 6: Vorschau für den Betrieb

Vorschau mit `noindex` hochladen. Freigabe und Upload nur auf dein Wort. Eigene Lösung eintragen:
- Prüfen: `[[VORSCHAU_PRUEFEN_BEFEHL]]`
- Hochladen: `[[VORSCHAU_HOCHLADEN_BEFEHL]]` (Zugangsdaten nur im Skript, nie im Chat, nie im Repo)
Danach Link live prüfen (curl, Handy-Screenshot).

## Schritt 7: Abschluss

Kurze Meldung: Link, Prüfwerte, offene Punkte (`[[FEHLT: ...]]`, Impressum, Hosting, Bildrechte).

## Quellen im Skill

`scripts/extract_design_tokens.py` stammt aus github.com/xiaopu-ai/web-design (MIT, Lizenz liegt in `LICENSE-xiaopu-MIT.txt`). Die dortige Sammlung `references/design-systems/` ist hier bewusst nicht enthalten (siehe README).
