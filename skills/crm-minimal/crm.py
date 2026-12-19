#!/usr/bin/env python3
"""Minimales CRM (SQLite, nur Standardbibliothek).

Datenbank: Umgebungsvariable CRM_DB oder Option --db (Standard: ./crm.db).
Die Datenbank wird beim ersten Lauf angelegt. Echte Daten bleiben lokal und
gehören nie ins Git (siehe .gitignore).

  crm.py add "Beispiel Garage AG" --ort Beispielstadt --mail info@example.com
  crm.py list [--status neu]
  crm.py log ID mail raus erstkontakt "Erstmail gesendet" --faellig 2027-01-07
  crm.py sperre ID "Absage per Mail"      # endgültig, es folgt nie wieder Kontakt
  crm.py faellig                          # Wiedervorlagen bis heute
  crm.py export > firmen.csv
"""
import argparse, csv, os, sqlite3, sys
from datetime import date

HIER = os.path.dirname(os.path.abspath(__file__))


def verbinden(pfad):
    pfad = os.path.expanduser(pfad)
    ordner = os.path.dirname(os.path.abspath(pfad))
    os.makedirs(ordner, exist_ok=True)
    con = sqlite3.connect(pfad)
    con.row_factory = sqlite3.Row
    con.executescript(open(os.path.join(HIER, "schema.sql"), encoding="utf-8").read())
    return con


def firma(con, i):
    f = con.execute("select * from firmen where id=?", (i,)).fetchone()
    if not f:
        sys.exit(f"Firma {i} nicht gefunden")
    return f


def cmd_add(con, a):
    try:
        cur = con.execute(
            "insert into firmen (name, branche, ort, region, email, webseite, score, notiz) values (?,?,?,?,?,?,?,?)",
            (a.name, a.branche, a.ort, a.region, a.mail, a.webseite, a.score, a.notiz))
    except sqlite3.IntegrityError:
        sys.exit("Diese Mailadresse ist schon erfasst.")
    con.commit()
    print(f"#{cur.lastrowid} {a.name} erfasst")


def cmd_list(con, a):
    sql, par = "select * from firmen", []
    if a.status:
        sql, par = sql + " where status=?", [a.status]
    for f in con.execute(sql + " order by score desc, id", par):
        print(f"#{f['id']:<4} {f['status']:<13} {f['score']:>3}  {f['name']} ({f['ort'] or '-'}) {f['email'] or '-'}")


def cmd_log(con, a):
    f = firma(con, a.id)
    if f["status"] == "sperre" and a.richtung == "raus":
        sys.exit(f"#{f['id']} ist gesperrt. Kein weiterer Kontakt.")
    datum = a.datum or date.today().isoformat()
    con.execute("insert into kontakte (firma_id, datum, kanal, richtung, art, text, naechster_schritt, faellig_am)"
                " values (?,?,?,?,?,?,?,?)",
                (f["id"], datum, a.kanal, a.richtung, a.art, a.text, a.naechster, a.faellig))
    neu = f["status"]
    if f["status"] != "sperre":
        if a.richtung == "rein":
            neu = "im_gespraech"
        elif f["status"] == "neu":
            neu = "kontaktiert"
    con.execute("update firmen set status=?, faellig_am=? where id=?", (neu, a.faellig, f["id"]))
    con.commit()
    print(f"#{f['id']} {f['name']}: Status {neu}" + (f", fällig {a.faellig}" if a.faellig else ""))


def cmd_sperre(con, a):
    f = firma(con, a.id)
    con.execute("insert into kontakte (firma_id, datum, kanal, richtung, art, text) values (?,?,?,?,?,?)",
                (f["id"], date.today().isoformat(), "mail", "rein", "absage", a.grund))
    con.execute("update firmen set status='sperre', faellig_am=NULL, notiz=coalesce(notiz||' | ','')||? where id=?",
                ("Sperre: " + a.grund, f["id"]))
    con.commit()
    print(f"#{f['id']} {f['name']} gesperrt. Das ist endgültig.")


def cmd_faellig(con, a):
    heute = date.today().isoformat()
    rows = con.execute("select * from firmen where faellig_am is not null and faellig_am <= ?"
                       " and status in ('kontaktiert','im_gespraech') order by faellig_am", (heute,)).fetchall()
    for f in rows:
        print(f"#{f['id']:<4} {f['faellig_am']} {f['status']:<13} {f['name']}")
    if not rows:
        print("nichts fällig")


def cmd_export(con, a):
    w = csv.writer(sys.stdout)
    spalten = ["id", "name", "branche", "ort", "region", "email", "webseite", "score", "status", "faellig_am", "notiz"]
    w.writerow(spalten)
    for f in con.execute("select * from firmen order by id"):
        w.writerow([f[s] for s in spalten])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--db", default=os.environ.get("CRM_DB", "crm.db"))
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("add"); x.add_argument("name")
    for k in ("branche", "ort", "region", "webseite", "notiz"):
        x.add_argument("--" + k)
    x.add_argument("--mail"); x.add_argument("--score", type=int, default=0); x.set_defaults(f=cmd_add)
    x = s.add_parser("list"); x.add_argument("--status"); x.set_defaults(f=cmd_list)
    x = s.add_parser("log"); x.add_argument("id", type=int); x.add_argument("kanal")
    x.add_argument("richtung", choices=["raus", "rein"]); x.add_argument("art"); x.add_argument("text")
    x.add_argument("--naechster"); x.add_argument("--faellig"); x.add_argument("--datum"); x.set_defaults(f=cmd_log)
    x = s.add_parser("sperre"); x.add_argument("id", type=int); x.add_argument("grund"); x.set_defaults(f=cmd_sperre)
    x = s.add_parser("faellig"); x.set_defaults(f=cmd_faellig)
    x = s.add_parser("export"); x.set_defaults(f=cmd_export)
    a = p.parse_args()
    a.f(verbinden(a.db), a)


if __name__ == "__main__":
    main()
