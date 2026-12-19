"""Build a local parts report from verified research without overwriting existing files."""

import argparse
import csv
import json
import re
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit


STATUS = {"Vorgabe": "Specified", "Vorschlag": "Proposed", "Alternative": "Alternative",
          "Ausgeschlossen": "Excluded", "Offen": "Open"}


def anzahl(wert, feld, minimum=1):
    if wert is not None and (type(wert) is not int or wert < minimum):
        raise ValueError(f"{feld}: expected an integer of at least {minimum} or null")
    return wert


def anzeigen(wert):
    if wert is None:
        return "unknown"
    if isinstance(wert, Decimal):
        return format(wert, "f")
    return str(wert)


def link(name, url):
    if url is None:
        return f"{name}: unknown"
    ziel = urlsplit(url)
    if ziel.scheme != "https" or not ziel.hostname or ziel.username or re.search(r"[\s<>]", url):
        raise ValueError(f"{name}: expected a public HTTPS URL or null")
    return f"[{name}](<{url}>)"


def angebot(bedarf, a):
    moq = anzahl(a["moq"], "Minimum order quantity")
    schritt = anzahl(a["schritt"], "Order multiple")
    lager = anzahl(a["lager"], "Stock", 0)
    if lager is not None or a["staffeln"]:
        if not a["stand"] or not (a["url"] or a["hinweis"]):
            raise ValueError(f"{a['anbieter']}: price or stock requires a date and source.")
    menge = None
    if None not in (bedarf, moq, schritt):
        menge = ((max(bedarf, moq) + schritt - 1) // schritt) * schritt

    staffeln = {}
    for grenze, preis in a["staffeln"].items():
        ab = anzahl(int(grenze), "Staffelgrenze")
        betrag = Decimal(str(preis))
        if not betrag.is_finite() or betrag <= 0 or ab in staffeln:
            raise ValueError(f"{a['anbieter']}: invalid price break at {grenze}")
        staffeln[ab] = betrag
    ab = max((n for n in staffeln if menge is not None and n <= menge), default=None)
    preis = staffeln.get(ab)
    warenwert = preis * menge if preis is not None else None
    fehlt = max(0, menge - lager) if menge is not None and lager is not None else None
    return menge, ab, preis, warenwert, fehlt


def csv_feld(wert):
    # Preserve the existing CSV placeholders and decimal separator.
    if wert is None:
        return "offen"
    text = anzeigen(wert).replace(".", ",") if isinstance(wert, Decimal) else str(wert)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) else text


def erstellen(datei):
    daten = json.loads(datei.read_text(encoding="utf-8-sig"), parse_float=Decimal)
    ziel = datei.parent
    for name in ("Datenblaetter", "Auswahl.md", "Angebote.csv"):
        if (ziel / name).exists():
            raise FileExistsError(f"{ziel / name} already exists. Use a separate folder for each revision.")

    los = anzahl(daten["platinen"], "Board count")
    waehrung = daten["waehrung"]
    bericht = [f"# {daten['projekt']}", "", f"**{daten['fazit']}**", "",
               f"As of: {daten['stand']} · Boards: {anzeigen(los)} · {daten['land']} · {waehrung}",
               "", daten["rahmen"], ""]
    zeilen = [["Status", "Referenzen", "Hersteller", "MPN", "Bedarf", "Anbieter", "Bestellnummer",
               "Land", "Stand", "Mindestmenge", "Schritt", "Bestellmenge", "Preis ab", "Stückpreis",
               "Warenwert", "Währung", "Lager", "Fehlmenge", "Lieferzeit und Konditionen", "Quelle", "Datenblatt"]]
    karten = {}
    belegt = set()
    if not daten["teile"]:
        raise ValueError("No parts: define the function or supply a BOM first.")

    for teil in daten["teile"]:
        mpn, hersteller = teil["mpn"], teil["hersteller"]
        if not all(isinstance(wert, str) and wert.strip() for wert in (mpn, hersteller)):
            raise ValueError("List missing MPNs or manufacturers as open items in the report.")
        if teil["status"] not in STATUS:
            raise ValueError(f"{mpn}: unknown status {teil['status']}")
        ordner = re.sub(r"[^A-Za-z0-9_.-]+", "-", f"{hersteller}_{mpn}").strip(".-")
        if not ordner or ordner.casefold() in karten:
            raise ValueError(f"Duplicate or ambiguous folder: {hersteller} {mpn}")
        refs = teil["refs"]
        pro = anzahl(teil["pro_platine"], "Units per board")
        reserve = anzahl(teil["reserve"], "Spares", 0)
        if not isinstance(refs, list) or (refs and (len(set(refs)) != len(refs) or len(refs) != pro)):
            raise ValueError(f"{mpn}: reconcile reference designators and quantity.")
        if teil["status"] == "Vorgabe":
            if belegt.intersection(refs):
                raise ValueError(f"{mpn}: reference counted more than once as a specified part.")
            belegt.update(refs)
        bedarf = pro * los + reserve if None not in (pro, los, reserve) else None
        positionen = ", ".join(refs)
        titel = f"{positionen or 'References not assigned'} · {hersteller} {mpn}"
        quellen = [link("Manufacturer", teil["produkt"]), link("Original datasheet", teil["datenblatt"])]
        quellen.extend(link(name, url) for name, url in teil["belege"].items())
        pfad = Path("Datenblaetter", ordner, "Links.md")
        details = [f"**{teil['funktion']}** · {STATUS[teil['status']]} · Units needed: {anzeigen(bedarf)}", "",
                   f"**Decision:** {teil['grund']}", "",
                   f"- Technical details: {teil['technik']}", f"- Reliability: {teil['zuverlaessigkeit']}",
                   f"- Lifecycle: {teil['lebenszyklus']}", f"- Document: {teil['dokument']}", "",
                   " · ".join(quellen), ""]
        karten[ordner.casefold()] = (pfad, [f"# {titel}", "", daten["stand"], "", *details])
        bericht.extend([f"## {titel}", "", *details, f"[Part sources]({pfad.as_posix()})", ""])
        for a in teil["angebote"]:
            menge, ab, preis, wert, fehlt = angebot(bedarf, a)
            quelle = link(a["anbieter"], a["url"])
            details_preis = ""
            if menge is not None or a["lager"] is not None or a["staffeln"]:
                details_preis = (f"Order quantity: {anzeigen(menge)} · Stock: {anzeigen(a['lager'])} "
                                 f"· Shortage: {anzeigen(fehlt)} · Unit price ({waehrung}): {anzeigen(preis)} "
                                 f"· Merchandise value ({waehrung}): {anzeigen(wert)}. ")
            bericht.append(f"- {quelle} ({anzeigen(a['stand'])}): {details_preis}{a['hinweis']}")
            zeilen.append([teil["status"], positionen or "noch ohne Referenz", hersteller, mpn, bedarf,
                           a["anbieter"], a["nummer"],
                           daten["land"], a["stand"], a["moq"], a["schritt"], menge, ab, preis, wert,
                           waehrung, a["lager"], fehlt, a["hinweis"], a["url"], teil["datenblatt"]])
        if not teil["angebote"]:
            bericht.append("- No offers documented.")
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
    parser.add_argument("recherche", type=Path, metavar="file", help="Recherche.json in a new output folder")
    erstellen(parser.parse_args().recherche)
