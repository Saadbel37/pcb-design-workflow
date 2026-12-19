"""Create a PCB revision folder or check its recorded test results."""

import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


PHASEN = {
    "01_Konzept": "Requirements, safety limits, block diagram and acceptance criteria defined",
    "02_Bauteile": "Parts, datasheets, engineering margins and sourcing assessed",
    "03_Schaltplan": "Circuit, pin assignments and ERC reviewed",
    "04_Simulation": "Operating conditions checked by simulation or justified alternative evidence",
    "05_Layout": "Routing, return paths, DRC and mechanical fit checked",
    "06_Review": "Circuit, layout and interfaces checked against requirements",
    "07_Fertigung": "Fabrication and assembly data verified for this variant",
    "08_Hardwaretest": "Prototype bring-up and acceptance tests documented",
}
PLAN = ("ID", "Phase", "Kriterium", "Status", "Beleg", "Notiz")
WERTE = ("ID", "Art", "Pruefpunkt", "Bedingung", "Einheit", "Min", "Max", "Ist", "Unsicherheit", "Beleg")
ARTEN = {"Simulation": "04_Simulation", "Berechnung": "04_Simulation", "Messung": "08_Hardwaretest"}
REIHENFOLGE = ("OK", "OFFEN", "FEHLER")


def neu(ziel, eda):
    ziel.mkdir(parents=True, exist_ok=False)
    index = [f"# PCB · {ziel.name}", "", f"EDA: {eda}", "",
             "## Function, revision and assembly variant", "",
             "## Power source and safety limits", "",
             "## Requirements, operating conditions and acceptance criteria", "",
             "## Project files, tool versions and assumptions", "",
             "## Test status", "", "[Test plan](Pruefplan.csv) · [Results](Messwerte.csv)", ""]
    with (ziel / "Pruefplan.csv").open("x", encoding="utf-8-sig", newline="") as f:
        plan = csv.writer(f, delimiter=";")
        plan.writerow(PLAN)
        for phase, kriterium in PHASEN.items():
            (ziel / phase).mkdir()
            index.append(f"- [{phase.replace('_', ' ')}]({phase}/)")
            plan.writerow(["P" + phase[:2], phase, kriterium, "OFFEN", "", ""])
    with (ziel / "Messwerte.csv").open("x", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, delimiter=";").writerow(WERTE)
    index.extend(["", "## Changes, affected checks and decisions", ""])
    (ziel / "Projekt.md").write_text("\n".join(index), encoding="utf-8")


def lesen(datei, spalten):
    with datei.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";", strict=True)
        if reader.fieldnames != list(spalten):
            raise ValueError(f"{datei.name}: expected {';'.join(spalten)}")
        ids = set()
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{datei.name}, line {reader.line_num}: wrong column count")
            row = {key: value.strip() for key, value in row.items()}
            if not row["ID"] or row["ID"] in ids:
                raise ValueError(f"{datei.name}, line {reader.line_num}: empty or duplicate ID")
            ids.add(row["ID"])
            yield row


def intervall(zeile):
    def zahl(feld):
        text = zeile[feld].strip()
        if not text:
            return None
        try:
            wert = Decimal(text.replace(",", "."))
        except InvalidOperation as exc:
            raise ValueError(f"{zeile['ID']}: invalid number in {feld}") from exc
        if not wert.is_finite():
            raise ValueError(f"{zeile['ID']}: expected a finite number in {feld}")
        return wert

    unten, oben, ist, u = map(zahl, ("Min", "Max", "Ist", "Unsicherheit"))
    if unten is not None and oben is not None and unten > oben:
        raise ValueError(f"{zeile['ID']}: Min exceeds Max")
    if u is not None and u < 0:
        raise ValueError(f"{zeile['ID']}: negative uncertainty")
    if ist is None or u is None or (unten is None and oben is None):
        return "OFFEN"
    links, rechts = ist - u, ist + u
    if (unten is not None and rechts < unten) or (oben is not None and links > oben):
        return "FEHLER"
    if (unten is not None and links < unten) or (oben is not None and rechts > oben):
        return "OFFEN"
    return "OK"


def mit_beleg(ziel, zeile, urteil):
    name = Path(zeile["Beleg"])
    pfad = (ziel / name).resolve()
    if name.anchor or not pfad.is_relative_to(ziel):
        raise ValueError(f"{zeile['ID']}: evidence path outside the project folder")
    if urteil == "OK" and (not pfad.is_file() or pfad.stat().st_size == 0):
        print(f"{zeile['ID']}: evidence file missing or empty.")
        return "OFFEN"
    return urteil


def status(ziel):
    ziel = ziel.resolve()
    punkte = {phase: [] for phase in PHASEN}
    pflicht = {"P" + phase[:2]: phase for phase in PHASEN}
    for zeile in lesen(ziel / "Pruefplan.csv", PLAN):
        key, phase, wert = zeile["ID"], zeile["Phase"], zeile["Status"]
        if phase not in PHASEN or phase != pflicht.pop(key, phase):
            raise ValueError(f"{key}: incorrect phase {phase}")
        if wert not in REIHENFOLGE or not zeile["Kriterium"]:
            raise ValueError(f"{key}: invalid status or test criterion")
        punkte[phase].append((key, mit_beleg(ziel, zeile, wert)))
    if pflicht:
        raise ValueError("Missing required checks: " + ", ".join(pflicht))

    gemessen = False
    for zeile in lesen(ziel / "Messwerte.csv", WERTE):
        art, key = zeile["Art"], zeile["ID"]
        if art not in ARTEN:
            raise ValueError(f"{key}: unknown evidence type {art}")
        wert = mit_beleg(ziel, zeile, intervall(zeile))
        if wert == "OK" and not all(zeile[f] for f in ("Pruefpunkt", "Bedingung", "Einheit")):
            wert = "OFFEN"
        gemessen |= art == "Messung" and wert == "OK"
        punkte[ARTEN[art]].append((key, wert))
        print(f"{key} · {art} · {zeile['Pruefpunkt']}: {wert}")
    if not gemessen:
        punkte["08_Hardwaretest"].append(("Hardware measurement", "OFFEN"))
    print("Status: OK = passed, OFFEN = open, FEHLER = failed.")

    offen = []
    for phase, ergebnisse in punkte.items():
        if not (ziel / phase).is_dir():
            ergebnisse.append(("Missing folder", "OFFEN"))
        wert = max((v for _, v in ergebnisse), key=REIHENFOLGE.index)
        details = ", ".join(key for key, v in ergebnisse if v != "OK")
        print(f"{phase}: {wert}" + (f" ({details})" if details else ""))
        if wert != "OK":
            offen.append(phase)
    if offen:
        print(f"First unresolved phase: {offen[0]}. No automatic approval.")
        return 1
    print("All recorded checks are documented. The user must still approve the design.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    befehle = parser.add_subparsers(dest="befehl", required=True)
    start = befehle.add_parser("neu", help="Create a new folder without overwriting existing files")
    start.add_argument("mappe", type=Path, metavar="folder")
    start.add_argument("--eda", choices=("KiCad", "Altium", "Offen"), default="Offen",
                       help="Design tool (Offen means undecided)")
    befehle.add_parser("status", help="Check recorded results").add_argument("mappe", type=Path, metavar="folder")
    args = parser.parse_args()
    try:
        if args.befehl == "neu":
            neu(args.mappe, args.eda)
            print(args.mappe / "Projekt.md")
            return 0
        return status(args.mappe)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
