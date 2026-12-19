# Ausblick: Design-Bibliothek als Quelle für den Bauschritt

Heute baut der Bauschritt jede Vorschau aus dem Branding der alten Seite und den Vorgaben im Auftrag. Ein möglicher nächster Ausbau:

**Eine eigene Sammlung guter Webseiten (ein «Webseiten-Wiki»).** Zu jeder Seite steht eine kurze Notiz: Branche, Aufbau, Farben und Schriften, was gut funktioniert, ein Screenshot für Handy und Desktop, die gemessenen Design-Tokens (`skills/homepage-bauen/scripts/extract_design_tokens.py`).

**Wie der Ablauf darauf zugreift:**
1. Beim Brief (Schritt 1 in `homepage-bauen`) wählt die KI 2 bis 3 passende Notizen nach Branche und Stimmung.
2. Der Bau-Auftrag bekommt sie als Gefühls- und Qualitätsvorlage. Übernommen wird nur der Stil, nie Texte, Bilder oder Logos fremder Seiten.
3. Gute neue Ergebnisse werden nach Freigabe als Notiz in die Bibliothek aufgenommen. Die Sammlung wächst mit.

**Regeln dafür:** Nur eigene Arbeiten und Seiten mit freier Lizenz aufnehmen. Die Quelle jeder Notiz festhalten. Keine Daten von Betrieben oder Kundschaft in die Bibliothek.

Das ist ein Konzept, kein Teil von Version 1.
