-- Minimales CRM für den Akquise-Ablauf. Nur Standardbibliothek (sqlite3).
CREATE TABLE IF NOT EXISTS firmen (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    branche TEXT,
    ort TEXT,
    region TEXT,
    email TEXT,
    webseite TEXT,
    score INTEGER DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'neu'
        CHECK (status IN ('neu','kontaktiert','im_gespraech','kunde','sperre')),
    notiz TEXT,
    faellig_am TEXT,
    erstellt TEXT NOT NULL DEFAULT (date('now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS firmen_email ON firmen(email) WHERE email IS NOT NULL;

CREATE TABLE IF NOT EXISTS kontakte (
    id INTEGER PRIMARY KEY,
    firma_id INTEGER NOT NULL REFERENCES firmen(id),
    datum TEXT NOT NULL,
    kanal TEXT NOT NULL,       -- mail, telefon, zoom, persoenlich
    richtung TEXT NOT NULL CHECK (richtung IN ('raus','rein')),
    art TEXT,                  -- erstkontakt, nachfassen, antwort, absage, abmeldung
    text TEXT,
    naechster_schritt TEXT,
    faellig_am TEXT
);
CREATE INDEX IF NOT EXISTS kontakte_firma ON kontakte(firma_id);
