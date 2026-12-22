#!/usr/bin/env python3
"""Erstmails für den Tageslauf. Standard ist der TROCKENLAUF: es wird nichts gesendet.

versand.py LAUF.json ID [ID ...]              Trockenlauf, zeigt die Mails
versand.py LAUF.json --senden ID [ID ...]     senden (nur nach ausdrücklichem Ja)
Optionen: --config config.json

LAUF.json:  {"datum": "JJJJ-MM-TT"}
Neben LAUF.json liegt je Lead "<Datum> mail-<id>.json" (vom Bau-Auftrag geschrieben), mit
gebaut, anrede, beob, ci, nutzen, url und optional name.
Die Vorschau-URL (url) trägst du erst nach dem Hochladen ein.

Versandweg (frei wählbar):
  - mail_api_url in config.json gesetzt: POST mit JSON {"an","betreff","text","von"}, optional
    Header "Authorization: Bearer $MAIL_API_TOKEN".
  - sonst SMTP über Umgebungsvariablen SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASSWORD.
Kein Passwort steht im Code oder in der config. Die KI liest die Variablen nie, das Skript schon.
"""
import json, os, re, smtplib, sqlite3, sys, time, urllib.request
from datetime import date, timedelta
from email.message import EmailMessage

HIER = os.path.dirname(os.path.abspath(__file__))
ABSTAND_SEKUNDEN = 120
REGIONSWOERTER = ("region", "hier bei uns", "in ihrer nähe", "in ihrer naehe")

VORLAGE = """{{gruss}}

{{beobachtung}}

Deshalb habe ich Ihnen einen Entwurf für eine neue Webseite gebaut, mit Ihren Angaben. Übernommen habe ich {{uebernommen}}.

Hier ansehen, auch auf dem Handy:
{{link}}

{{nutzen}}

Das ist ein erster Entwurf, einzelne Angaben sind noch Platzhalter. Ansehen kostet nichts und verpflichtet zu nichts.

Wenn Sie keine weiteren Nachrichten von mir möchten, schreiben Sie mir kurz, dann melde ich mich nicht mehr.

{{signatur}}
"""

BETREFF = "Ein Entwurf für Ihre Webseite, {{kurzname}}"


def lade_config(pfad):
    pfad = pfad or os.path.join(HIER, "config.json")
    if not os.path.exists(pfad):
        sys.exit("Keine config.json gefunden (%s). Kopiere config.example.json nach config.json "
                 "und fülle sie aus, oder starte mit --config <Pfad>. Am einfachsten: «Einrichtung starten»." % pfad)
    return json.load(open(pfad, encoding="utf-8"))


def fuellen(text, werte):
    for k, v in werte.items():
        text = text.replace("{{" + k + "}}", v)
    rest = re.findall(r"\{\{\w+\}\}", text)
    if rest:
        sys.exit(f"Unersetzte Platzhalter: {', '.join(rest)}")
    return text


def pruefe_lead(cfg, con, ordner, lauf, i):
    """Prüft einen Lead und baut seine Mail. Bricht bei jedem Zweifel ab."""
    pfad = os.path.join(ordner, f"{lauf['datum']} mail-{i}.json")
    if not os.path.exists(pfad):
        sys.exit(f"{i}: {pfad} fehlt")
    d = json.load(open(pfad, encoding="utf-8"))
    if not d.get("gebaut"):
        sys.exit(f"{i}: nicht gebaut")
    if not str(d.get("url", "")).startswith("https://"):
        sys.exit(f"{i}: keine https-Vorschau-URL (erst hochladen, dann url eintragen)")
    z = con.execute("select name, email, status, region from firmen where id=?", (i,)).fetchone()
    if not z:
        sys.exit(f"{i}: nicht im CRM")
    name, an, status, region = z
    if status == "sperre":
        sys.exit(f"{i}: GESPERRT. Kein Kontakt, nie.")
    if status != "neu":
        sys.exit(f"{i}: Status «{status}», schon kontaktiert")
    if not an or "@" not in an:
        sys.exit(f"{i}: keine Mailadresse")
    erlaubt = {r.lower() for r in cfg.get("region_wort_regel", [])}
    if (region or "").lower() not in erlaubt:
        for feld in ("beob", "nutzen"):
            for w in REGIONSWOERTER:
                if w in d.get(feld, "").lower():
                    sys.exit(f"{i}: «{w}» in {feld}, aber der Lead liegt nicht in einer erlaubten Region")
    anrede = d.get("anrede", "Hallo").strip()
    gruss = "Guten Tag" if anrede.lower().startswith("hallo") else f"Guten Tag {anrede}"
    kurz = d.get("name") or re.sub(r"\s*\(.*?\)", "", name).strip()
    werte = {"gruss": gruss, "beobachtung": d["beob"], "uebernommen": d["ci"], "link": d["url"],
             "nutzen": d["nutzen"], "signatur": cfg["signatur"], "kurzname": kurz}
    return i, an, fuellen(BETREFF, werte), fuellen(VORLAGE, werte), d["url"]


def senden(cfg, an, betreff, text):
    von = f"{cfg['absender_name']} <{cfg['absender_mail']}>"
    if cfg.get("mail_api_url"):
        if not cfg["mail_api_url"].startswith("https://"):
            sys.exit("mail_api_url muss mit https:// beginnen")
        kopf = {"Content-Type": "application/json"}
        if os.environ.get("MAIL_API_TOKEN"):
            kopf["Authorization"] = "Bearer " + os.environ["MAIL_API_TOKEN"]
        daten = json.dumps({"an": an, "betreff": betreff, "text": text, "von": von}).encode()
        urllib.request.urlopen(urllib.request.Request(cfg["mail_api_url"], data=daten, headers=kopf), timeout=60)
        return
    m = EmailMessage()
    m["From"], m["To"], m["Subject"] = von, an, betreff
    m.set_content(text)
    with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587")), timeout=60) as s:
        s.starttls()
        s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
        s.send_message(m)


def main(argv):
    ist_senden = "--senden" in argv
    cfg_pfad = None
    rest = []
    it = iter([a for a in argv if a != "--senden"])
    for a in it:
        if a == "--config":
            cfg_pfad = next(it, None)
        else:
            rest.append(a)
    if len(rest) < 2 or not all(a.isdigit() for a in rest[1:]):
        sys.exit(__doc__)
    cfg = lade_config(cfg_pfad)
    pfad = os.path.abspath(rest[0])
    ids = list(dict.fromkeys(int(a) for a in rest[1:]))
    lauf = json.load(open(pfad, encoding="utf-8"))
    db = os.path.expanduser(cfg["crm_pfad"])
    if not os.path.exists(db):
        sys.exit(f"Keine Datenbank unter {db}")
    con = sqlite3.connect(db)
    mails = [pruefe_lead(cfg, con, os.path.dirname(pfad), lauf, i) for i in ids]
    if not ist_senden:
        for i, an, betreff, text, _ in mails:
            print(f"=== {i} an {an}\nBetreff: {betreff}\n\n{text}\n")
        print(f"{len(mails)} Mails im Trockenlauf, nichts gesendet.")
        return
    heute = date.today()
    for n, (i, an, betreff, text, url) in enumerate(mails):
        if n:
            time.sleep(ABSTAND_SEKUNDEN)
        try:
            senden(cfg, an, betreff, text)
        except Exception as e:
            print(f"{time.strftime('%H:%M:%S')} FEHLER {i} {an} {e}", flush=True)
            continue
        print(f"{time.strftime('%H:%M:%S')} GESENDET {i} {an}", flush=True)
        faellig = (heute + timedelta(days=7)).isoformat()
        con.execute("insert into kontakte (firma_id, datum, kanal, richtung, art, text, naechster_schritt, faellig_am)"
                    " values (?,?,?,?,?,?,?,?)",
                    (i, heute.isoformat(), "mail", "raus", "erstkontakt", f"Erstmail: {url}", "Nachfassen", faellig))
        con.execute("update firmen set status='kontaktiert', faellig_am=? where id=?", (faellig, i))
        con.commit()


if __name__ == "__main__":
    main(sys.argv[1:])
