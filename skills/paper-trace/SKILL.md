---
name: paper-trace
description: Maintain revision-specific PCB engineering records, requirement traceability, test plans and evidence reports.
---

# Engineering records · 01–08

Default to English. If the user writes in another language, reply in that language.

When called directly, apply [review and resume](../board-meeting/review.md) first. Within a review, maintain its records without triggering another review. Use professional headings in the project language. Keep skill names, jokes and chat transcripts out of engineering deliverables.

1. Read existing records and the [record rules](../pcb-design-workflow/Praxis.md#project-records). Include project, date, revision, assembly variant, scope, exclusions, sources with location/version, assumptions and open questions in each report. Link the relevant version from `Projekt.md`. Record rationale, review ID, decision status and next step, including rejections, edits and approvals. For standalone parts research, use the selection report and local decision history instead.
2. Link each mandatory ID to its criterion and test in `Pruefplan.csv`, retaining `P01` through `P08`. Keep technical status (`OFFEN`, `FEHLER`, `OK`) separate from user decisions. On changes, reopen affected and dependent checks, recording reasons and predecessors.
3. Separate plans from calculations (`Berechnung`), simulations (`Simulation`) and measurements (`Messung`). Give each run in `Messwerte.csv` a unique ID linked to its requirement. Link the local report with conditions, units, limits, actual value, uncertainty and raw data. Retain earlier runs. Check [evidence](../board-meeting/references/trust-but-verify.md) and use relative paths within the revision folder. Never invent readings.
4. After significant changes and at handoff, run `python "<pcb-design-workflow folder>\projekt.py" status "<folder>"` or apply the record rules manually. Report invalid inputs separately from pending tests.

Deliver a traceable chain from requirement through decision and test to report. List missing links explicitly. **STOP** after the current documentation update. Do not initiate missing tests.
