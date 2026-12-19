"""Eine PCB-Vorlage oder Nutzerentscheidung protokollieren, ohne Schritte auszuführen."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


TRANSITIONS = {
    "pending": {"note": "pending", "pause": "paused", "edit": "editing",
                "reject": "rejected", "approve": "approved"},
    "paused": {"resume": "pending", "edit": "editing", "reject": "rejected"},
}
FIELDS = ("scope", "id", "state", "phase", "result", "uncertainty", "step", "action", "time")


def latest(path, scope):
    if not path.exists():
        return None
    current = None
    with path.open(encoding="utf-8") as log:
        for line in log:
            current = json.loads(line)
            if not isinstance(current, dict) or not all(
                isinstance(current.get(key), str) and current[key].strip() for key in FIELDS
            ):
                raise ValueError("Unvollständiger Protokolleintrag.")
            if current["scope"] != scope:
                raise ValueError("Projekt, Revision oder Variante stimmen nicht überein.")
            if not line.endswith("\n"):
                raise ValueError("Unvollständiger Protokolleintrag.")
    if not current or current.get("state") not in {"pending", "paused", "editing", "approved", "rejected"}:
        raise ValueError("Kein gültiger Review-Stand.")
    return current


def record(folder, scope, action, *values):
    if not folder.is_dir() or not scope.strip() or not all(v.strip() for v in values):
        raise ValueError("Vorhandene Mappe und ausgefüllte Felder erforderlich.")
    path = folder / "Review.jsonl"
    current = latest(path, scope)
    if action == "show":
        return current
    if action == "present":
        if current and current["state"] in TRANSITIONS:
            raise ValueError("Zuerst die offene Vorlage klären.")
        phase, result, uncertainty, step = values
        entry = dict(scope=scope, id=uuid4().hex, state="pending", phase=phase,
                     result=result, uncertainty=uncertainty, step=step)
    else:
        review_id, reason = values
        if not current or current.get("id") != review_id:
            raise ValueError("Keine aktuelle Vorlage mit dieser ID.")
        state = TRANSITIONS.get(current["state"], {}).get(action)
        if not state:
            raise ValueError(f"{action} ist im Stand {current['state']} nicht zulässig.")
        entry = dict(current, state=state, reason=reason)
    entry.update(action=action, time=datetime.now(timezone.utc).isoformat())
    with path.open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("scope", help="Projekt, Revision und Variante")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("show")
    present = commands.add_parser("present")
    present.add_argument("values", nargs=4, metavar=("Phase", "Ergebnis", "Unsicherheit", "Schritt"))
    for action in sorted({key for options in TRANSITIONS.values() for key in options}):
        commands.add_parser(action).add_argument("values", nargs=2, metavar=("ID", "Grund"))
    args = parser.parse_args()
    try:
        entry = record(args.folder, args.scope, args.action, *getattr(args, "values", ()))
        print(json.dumps(entry, ensure_ascii=False, indent=2) if entry else "Noch keine Vorlage.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
