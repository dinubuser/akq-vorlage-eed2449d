# Der Ablauf in 12 Schritten

«Vom Fund zur neuen Homepage». Die KI arbeitet, der Mensch entscheidet. Schritte mit **Mein Ja nötig** laufen nie ohne ausdrückliches Ja.

| # | Schritt | Was passiert | Skill / Werkzeug | Mein Ja nötig |
|---|---|---|---|---|
| 1 | Firmen finden | Betriebe mit alter oder handy-untauglicher Webseite und öffentlicher Mailadresse suchen. Sperren respektieren. | optional: Skill «prospecting» (nicht enthalten), eigene Recherche | nein |
| 2 | CRM und Auswahl | Jeder Betrieb kommt ins CRM. Dubletten raus, starke Kandidaten zuerst, nach Branche und Region gemischt. | `crm-minimal`, `tageslauf/auswahl.py` | nein |
| 3 | Vorschau bauen | Pro Betrieb eine neue Seite mit dessen Logo, Farben und Inhalten, mehrere Agenten parallel. | `homepage-bauen`, `tageslauf/bau-auftrag.md` | nein |
| 4 | Prüfen | Handy und Desktop, hell und dunkel, Barrierefreiheit, Tempo, Auffindbarkeit. Fällt etwas durch, wird nachgebessert. | `homepage-bauen` Schritt 5 | nein |
| 5 | Ich schaue drüber | Liste: gebaut, nicht gebaut, zurückhalten. Nichts Erfundenes, nichts Heikles. Ohne Ja ist hier Schluss. | Mensch | **ja** |
| 6 | Freigeben und hochladen | Die Vorschau geht als Link online, den Suchmaschinen nicht anzeigen (noindex). | eigene Lösung (Hochladen) | **ja** |
| 7 | Persönliche Mail | Ehrliche Beobachtung zur heutigen Seite und Link zur neuen. Erst Trockenlauf, dann Versand mit 2 Minuten Abstand. | `tageslauf/versand.py`, `mein-ton` | **ja** |
| 8 | Alles notieren | Jede Mail und jeder Anruf steht im CRM, mit Wiedervorlage in 7 Tagen. | `crm-minimal` (`log`, `faellig`) | nein |
| 9 | Nachfassen | Wer nicht geantwortet hat, bekommt eine kurze Erinnerung. Wer geantwortet hat, wird übersprungen. | `crm.py faellig`, `mein-ton` | **ja** |
| 10 | Antwort | Interesse: weiter zum Gespräch. Kein Bedarf: danken, Vorschau entfernen, Sperre eintragen, nie mehr melden. | `absage-antwort`, `crm.py sperre` | **ja** |
| 11 | Gespräch und Anpassen | Kurzes Telefon oder Video-Gespräch. Wünsche einbauen, Bilder und Texte vom Betrieb bestätigen lassen. | `homepage-bauen` | nein |
| 12 | Livegang | Rechnung, Aufschalten auf der eigenen Adresse, Suchmaschinen anmelden. Fertig. | eigene Lösung (Rechnung, Upload) | nein, aber Abnahme durch den Betrieb |

## Hinweise

- Schritt 12 ist «nein», weil er erst nach der Zusage des Betriebs in Schritt 10 und 11 kommt. Hochladen auf die echte Adresse passiert trotzdem nur nach deinem ausdrücklichen Go (Regel 1).
- Die Schritte 6 und 7 brauchen das Ja **pro Runde**, nicht einmal für alle Zeit.
- Nachfassen (Schritt 9) höchstens zweimal. Danach gilt der Betrieb als kalt.
