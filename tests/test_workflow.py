import csv
import io
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "skills"
projekt = runpy.run_path(str(SKILLS / "pcb-design-workflow" / "projekt.py"))
bauteile = runpy.run_path(str(SKILLS / "pcb-bauteilauswahl" / "mappe.py"))


class WorkflowTest(unittest.TestCase):
    def test_messunsicherheit_und_grenzfall(self):
        fall = {"ID": "T1", "Min": "3,20", "Max": "3,40"}
        for ist, u, erwartet in [
            ("3,30", "0,01", "OK"),
            ("3,21", "0,01", "OK"),
            ("3,21", "0,02", "OFFEN"),
            ("3,16", "0,01", "FEHLER"),
            ("3.42", "0.01", "FEHLER"),
            ("3.30", "", "OFFEN"),
        ]:
            with self.subTest(ist=ist, u=u):
                zeile = dict(fall, Ist=ist, Unsicherheit=u)
                self.assertEqual(projekt["intervall"](zeile), erwartet)
        with self.assertRaises(ValueError):
            projekt["intervall"](dict(fall, Ist="3.30", Unsicherheit="-0.01"))

    def test_simulation_ersetzt_keine_messung(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            ziel = Path(tmp) / "Rev A"
            projekt["neu"](ziel, "KiCad")
            plan = ziel / "Pruefplan.csv"
            with plan.open(encoding="utf-8-sig", newline="") as f:
                rows = list(csv.DictReader(f, delimiter=";"))
            for row in rows:
                beleg = ziel / row["Phase"] / "Nachweis.txt"
                beleg.write_text("Testdaten", encoding="utf-8")
                row.update(Status="OK", Beleg=str(beleg.relative_to(ziel)))
            with plan.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter=";")
                writer.writeheader()
                writer.writerows(rows)
            with (ziel / "Messwerte.csv").open("a", encoding="utf-8", newline="") as f:
                csv.writer(f, delimiter=";").writerow(
                    ["S1", "Simulation", "Test", "Nennlast", "V", "3.2", "3.4", "3.3", "0", rows[3]["Beleg"]]
                )
            self.assertEqual(projekt["status"](ziel), 1)
            with (ziel / "Messwerte.csv").open("a", encoding="utf-8", newline="") as f:
                csv.writer(f, delimiter=";").writerow(
                    ["T1", "Messung", "Test", "Nennlast", "V", "3.2", "3.4", "3.3", "0.01", rows[7]["Beleg"]]
                )
            self.assertEqual(projekt["status"](ziel), 0)
            with self.assertRaises(FileExistsError):
                projekt["neu"](ziel, "Altium")
            (ziel / rows[2]["Beleg"]).unlink()
            self.assertEqual(projekt["status"](ziel), 1)

    def test_losgroesse_und_fehlmenge(self):
        angebot = dict(anbieter="Test", stand="Test", url=None, hinweis="Fiktive Werte",
                       moq=1, schritt=8, lager=14, staffeln={"1": "0.50", "16": "0.37"})
        self.assertEqual(bauteile["angebot"](10, angebot), (16, 16, Decimal("0.37"), Decimal("5.92"), 2))
        unbekannt = dict(angebot, lager=None, staffeln={})
        self.assertEqual(bauteile["angebot"](10, unbekannt), (16, None, None, None, None))


if __name__ == "__main__":
    unittest.main()
