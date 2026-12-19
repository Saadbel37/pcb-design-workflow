import csv
import io
import json
import re
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "skills"
projekt = runpy.run_path(str(SKILLS / "pcb-design-workflow" / "projekt.py"))
bauteile = runpy.run_path(str(SKILLS / "pcb-bauteilauswahl" / "mappe.py"))
record = runpy.run_path(str(SKILLS / "board-meeting" / "review.py"))["record"]


class ReviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "A Standard"
        projekt["neu"](self.folder, "Altium")
        self.scope = "Sensor A Standard"
        self.proposal = ("03", "PWR-01: 0,17 W", "Kupferfläche offen", "Kupferfläche prüfen")
        self.review = record(self.folder, self.scope, "present", *self.proposal)

    def test_pause_and_resume_retain_the_pending_step(self):
        key = self.review["id"]
        record(self.folder, self.scope, "note", key, "Zwei Lagen, ERC OK")
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "present", *self.proposal)
        record(self.folder, self.scope, "pause", key, "Später")
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "approve", key, "OK")
        self.assertEqual(record(self.folder, self.scope, "show")["state"], "paused")
        record(self.folder, self.scope, "resume", key, "Erneut vorlegen")
        pending = record(self.folder, self.scope, "show")
        self.assertEqual(pending["state"], "pending")
        self.assertEqual(pending["step"], self.proposal[-1])
        self.assertEqual(pending["id"], key)

    def test_edit_requires_fresh_approval_and_preserves_original(self):
        old = self.review["id"]
        record(self.folder, self.scope, "edit", old, "OK, aber mit 200 mA")
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "approve", old, "OK")
        new = record(self.folder, self.scope, "present", "03", "PWR-01: 0,34 W", *self.proposal[2:])
        for scope, key in [(self.scope, old), ("Sensor B Standard", new["id"]), ("Sensor A Mini", new["id"])]:
            with self.subTest(scope=scope, key=key), self.assertRaises(ValueError):
                record(self.folder, scope, "approve", key, "OK")
        approved = record(self.folder, self.scope, "approve", new["id"], "OK, Kupferfläche prüfen")
        self.assertEqual(approved["step"], self.proposal[-1])
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "approve", new["id"], "OK")
        log = (self.folder / "Review.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(json.loads(log[0]), self.review)
        self.assertEqual([json.loads(line)["state"] for line in log],
                         ["pending", "editing", "pending", "approved"])

    def test_rejection_and_incomplete_log_block_approval(self):
        key = self.review["id"]
        record(self.folder, self.scope, "reject", key, "Entwurf verwerfen")
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "approve", key, "OK")
        path = self.folder / "Review.jsonl"
        with path.open("a", encoding="utf-8") as log:
            log.write('{"scope": "Sensor A Standard"')
        before = path.read_bytes()
        with self.assertRaises(ValueError):
            record(self.folder, self.scope, "present", *self.proposal)
        self.assertEqual(path.read_bytes(), before)


class SkillPackageTest(unittest.TestCase):
    def test_discovery_and_relative_dependencies(self):
        coordinator = SKILLS / "board-meeting"
        router = (coordinator / "SKILL.md").read_text(encoding="utf-8")
        specialists = set(re.findall(r"\(\.\./([a-z-]+)/SKILL\.md\)", router))
        self.assertEqual(len(specialists), 11)
        commands = specialists | {"board-meeting", "pcb-design-workflow", "pcb-bauteilauswahl"}
        self.assertEqual({p.parent.name for p in SKILLS.rglob("SKILL.md")}, commands)
        for name in commands:
            with self.subTest(name=name):
                text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"---\nname: {name}\ndescription: "))
                self.assertIn("review.md)", text)
        for document in SKILLS.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#]+)", document.read_text(encoding="utf-8")):
                if target.startswith("https://"):
                    continue
                path = (document.parent / target).resolve()
                self.assertTrue(path.is_relative_to(SKILLS) and path.is_file(), (document, target))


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
