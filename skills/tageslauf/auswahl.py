#!/usr/bin/env python3
"""Offene Kandidaten für den Tageslauf: Status neu, mit Mail, noch ohne Mail-JSON (= nie gebaut).

auswahl.py [--config config.json] [--ordner ARBEITSORDNER]
Die Datenbank kommt aus config.json (crm_pfad). Sie wird nur gelesen.
"""
import argparse, glob, json, os, re, sqlite3, sys

HIER = os.path.dirname(os.path.abspath(__file__))


def lade_config(pfad):
    pfad = pfad or os.path.join(HIER, "config.json")
    if not os.path.exists(pfad):
        sys.exit("Keine config.json gefunden (%s). Kopiere config.example.json nach config.json "
                 "und fülle sie aus, oder starte mit --config <Pfad>. Am einfachsten: «Einrichtung starten»." % pfad)
    return json.load(open(pfad, encoding="utf-8"))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config")
    p.add_argument("--ordner", default=".", help="Ordner mit den '<Datum> mail-<id>.json' Dateien")
    a = p.parse_args()
    cfg = lade_config(a.config)
    db = os.path.expanduser(cfg["crm_pfad"])
    if not os.path.exists(db):
        sys.exit(f"Keine Datenbank unter {db}. Zuerst mit skills/crm-minimal/crm.py Firmen erfassen.")
    gebaut = {int(m.group(1)) for f in glob.glob(os.path.join(a.ordner, "* mail-*.json"))
              if (m := re.search(r"mail-(\d+)\.json$", f))}
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    zeilen = con.execute("select id, score, name, ort, branche, region from firmen "
                         "where status = 'neu' and email like '%@%' order by score desc, id")
    offen = [z for z in zeilen if z[0] not in gebaut]
    for z in offen:
        print(" | ".join(str(x) for x in z))
    print(f"{len(offen)} offen, davon {sum(z[1] >= 70 for z in offen)} stark")


if __name__ == "__main__":
    main()
