"""Record a PCB review or user decision without executing any steps."""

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
                raise ValueError("Incomplete review log entry.")
            if current["scope"] != scope:
                raise ValueError("Project, revision or variant does not match.")
            if not line.endswith("\n"):
                raise ValueError("Incomplete review log entry.")
    if not current or current.get("state") not in {"pending", "paused", "editing", "approved", "rejected"}:
        raise ValueError("No valid review state.")
    return current


def record(folder, scope, action, *values):
    if not folder.is_dir() or not scope.strip() or not all(v.strip() for v in values):
        raise ValueError("Provide an existing folder and fill in all fields.")
    path = folder / "Review.jsonl"
    current = latest(path, scope)
    if action == "show":
        return current
    if action == "present":
        if current and current["state"] in TRANSITIONS:
            raise ValueError("Resolve the pending review first.")
        phase, result, uncertainty, step = values
        entry = dict(scope=scope, id=uuid4().hex, state="pending", phase=phase,
                     result=result, uncertainty=uncertainty, step=step)
    else:
        review_id, reason = values
        if not current or current.get("id") != review_id:
            raise ValueError("No current review matches this ID.")
        state = TRANSITIONS.get(current["state"], {}).get(action)
        if not state:
            raise ValueError(f"{action} is not allowed in state {current['state']}.")
        entry = dict(current, state=state, reason=reason)
    entry.update(action=action, time=datetime.now(timezone.utc).isoformat())
    with path.open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("scope", help="Project, revision and variant")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("show")
    present = commands.add_parser("present")
    present.add_argument("values", nargs=4, metavar=("Phase", "Result", "Uncertainty", "Step"))
    for action in sorted({key for options in TRANSITIONS.values() for key in options}):
        commands.add_parser(action).add_argument("values", nargs=2, metavar=("ID", "Reason"))
    args = parser.parse_args()
    try:
        entry = record(args.folder, args.scope, args.action, *getattr(args, "values", ()))
        print(json.dumps(entry, ensure_ascii=False, indent=2) if entry else "No review recorded yet.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
