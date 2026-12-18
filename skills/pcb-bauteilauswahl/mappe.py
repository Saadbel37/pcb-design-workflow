"""Erzeugt aus einer geprüften Recherche eine lokale, nicht überschreibbare Bauteilmappe."""

import argparse
import csv
import json
import re
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit


def anzahl(wert, feld, minimum=1):
    if wert is not None and (type(wert) is not int or wert < minimum):
        raise ValueError(f"{feld}: ganze Zahl ab {minimum} oder null erwartet")
    return wert


def anzeigen(wert):
    if wert is None:
        return "offen"
    if isinstance(wert, Decimal):
        return format(wert, "f").replace(".", ",")
    return str(wert)


def link(name, url):
    if url is None:
        return f"{name}: offen"
    ziel = urlsplit(url)
    if ziel.scheme != "https" or not ziel.hostname or ziel.username or re.search(r"[\s<>]", url):
        raise ValueError(f"{name}: öffentliche HTTPS-Adresse oder null erwartet")
    return f"[{name}](<{url}>)"


def angebot(bedarf, a):
    moq = anzahl(a["moq"], "Mindestmenge")
    schritt = anzahl(a["schritt"], "Bestellschritt")
    lager = anzahl(a["lager"], "Lager", 0)
    if lager is not None or a["staffeln"]:
        if not a["stand"] or not (a["url"] or a["hinweis"]):
            raise ValueError(f"{a['anbieter']}: Stand und Quelle zu Preis oder Bestand fehlen.")
    menge = None
    if None not in (bedarf, moq, schritt):
        menge = ((max(bedarf, moq) + schritt - 1) // schritt) * schritt

    staffeln = {}
    for grenze, preis in a["staffeln"].items():
        ab = anzahl(int(grenze), "Staffelgrenze")
        betrag = Decimal(str(preis))
        if not betrag.is_finite() or betrag <= 0 or ab in staffeln:
            raise ValueError(f"{a['anbieter']}: ungültige Preisstaffel bei {grenze}")
        staffeln[ab] = betrag
    ab = max((n for n in staffeln if menge is not None and n <= menge), default=None)
    preis = staffeln.get(ab)
    warenwert = preis * menge if preis is not None else None
    fehlt = max(0, menge - lager) if menge is not None and lager is not None else None
    return menge, ab, preis, warenwert, fehlt


def csv_feld(wert):
    text = anzeigen(wert)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) else text


def erstellen(datei):
    daten = json.loads(datei.read_text(encoding="utf-8-sig"), parse_float=Decimal)
    ziel = datei.parent
    for name in ("Datenblaetter", "Auswahl.md", "Angebote.csv"):
        if (ziel / name).exists():
            raise FileExistsError(f"{ziel / name} existiert. Neuen Stand in eigenem Ordner anlegen.")

    los = anzahl(daten["platinen"], "Platinen")
    waehrung = daten["waehrung"]
    bericht = [f"# {daten['projekt']}", "", f"**{daten['fazit']}**", "",
               f"Stand: {daten['stand']} · {anzeigen(los)} Platinen · {daten['land']} · {waehrung}",
               "", daten["rahmen"], ""]
    zeilen = [["Status", "Referenzen", "Hersteller", "MPN", "Bedarf", "Anbieter", "Bestellnummer",
               "Land", "Stand", "Mindestmenge", "Schritt", "Bestellmenge", "Preis ab", "Stückpreis",
               "Warenwert", "Währung", "Lager", "Fehlmenge", "Lieferzeit und Konditionen", "Quelle", "Datenblatt"]]
    karten = {}
    belegt = set()
    if not daten["teile"]:
        raise ValueError("Keine Bauteile: zuerst Funktion oder Stückliste klären.")

    for teil in daten["teile"]:
        mpn, hersteller = teil["mpn"], teil["hersteller"]
        if not all(isinstance(wert, str) and wert.strip() for wert in (mpn, hersteller)):
            raise ValueError("Fehlende MPN oder Hersteller im Bericht als offene Position erfassen.")
        if teil["status"] not in {"Vorgabe", "Vorschlag", "Alternative", "Ausgeschlossen", "Offen"}:
            raise ValueError(f"{mpn}: unbekannter Status {teil['status']}")
        ordner = re.sub(r"[^A-Za-z0-9_.-]+", "-", f"{hersteller}_{mpn}").strip(".-")
        if not ordner or ordner.casefold() in karten:
            raise ValueError(f"Ordner doppelt oder uneindeutig: {hersteller} {mpn}")
        refs = teil["refs"]
        pro = anzahl(teil["pro_platine"], "Stück pro Platine")
        reserve = anzahl(teil["reserve"], "Reserve", 0)
        if not isinstance(refs, list) or (refs and (len(set(refs)) != len(refs) or len(refs) != pro)):
            raise ValueError(f"{mpn}: Referenzen und Stückzahl abgleichen.")
        if teil["status"] == "Vorgabe":
            if belegt.intersection(refs):
                raise ValueError(f"{mpn}: Referenz mehrfach als Vorgabe gezählt.")
            belegt.update(refs)
        bedarf = pro * los + reserve if None not in (pro, los, reserve) else None
        positionen = ", ".join(refs) or "noch ohne Referenz"
        titel = f"{positionen} · {hersteller} {mpn}"
        quellen = [link("Hersteller", teil["produkt"]), link("Originaldatenblatt", teil["datenblatt"])]
        quellen.extend(link(name, url) for name, url in teil["belege"].items())
        pfad = Path("Datenblaetter", ordner, "Links.md")
        details = [f"**{teil['funktion']}** · {teil['status']} · Bedarf: {anzeigen(bedarf)} Stück", "",
                   f"**Entscheidung:** {teil['grund']}", "",
                   f"- Technik: {teil['technik']}", f"- Zuverlässigkeit: {teil['zuverlaessigkeit']}",
                   f"- Produktstatus: {teil['lebenszyklus']}", f"- Dokument: {teil['dokument']}", "",
                   " · ".join(quellen), ""]
        karten[ordner.casefold()] = (pfad, [f"# {titel}", "", daten["stand"], "", *details])
        bericht.extend([f"## {titel}", "", *details, f"[Bauteilordner: Links]({pfad.as_posix()})", ""])
        for a in teil["angebote"]:
            menge, ab, preis, wert, fehlt = angebot(bedarf, a)
            quelle = link(a["anbieter"], a["url"])
            details_preis = ""
            if menge is not None or a["lager"] is not None or a["staffeln"]:
                details_preis = (f"Bestellmenge: {anzeigen(menge)} · Bestand: {anzeigen(a['lager'])} "
                                 f"· Fehlmenge: {anzeigen(fehlt)} · Stückpreis ({waehrung}): {anzeigen(preis)} "
                                 f"· Warenwert ({waehrung}): {anzeigen(wert)}. ")
            bericht.append(f"- {quelle} ({anzeigen(a['stand'])}): {details_preis}{a['hinweis']}")
            zeilen.append([teil["status"], positionen, hersteller, mpn, bedarf, a["anbieter"], a["nummer"],
                           daten["land"], a["stand"], a["moq"], a["schritt"], menge, ab, preis, wert,
                           waehrung, a["lager"], fehlt, a["hinweis"], a["url"], teil["datenblatt"]])
        if not teil["angebote"]:
            bericht.append("- Keine Angebote dokumentiert.")
        bericht.append("")

    for pfad, inhalt in karten.values():
        (ziel / pfad.parent).mkdir(parents=True)
        with (ziel / pfad).open("x", encoding="utf-8") as f:
            f.write("\n".join(inhalt))
    with (ziel / "Angebote.csv").open("x", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, delimiter=";").writerows([csv_feld(w) for w in zeile] for zeile in zeilen)
    with (ziel / "Auswahl.md").open("x", encoding="utf-8") as f:
        f.write("\n".join(bericht))
    print(ziel / "Auswahl.md")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recherche", type=Path, help="Recherche.json im neuen Ausgabeordner")
    erstellen(parser.parse_args().recherche)
