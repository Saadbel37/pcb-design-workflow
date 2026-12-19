# Evaluate evidence

Start with a specific claim and requirement ID. Record `target | operating condition | type | source and location | version | result | uncertainty | verdict`. Check whether the source supports that exact claim.

- **Part:** Match manufacturer, full orderable number, package, document revision, page/table and test conditions. Separate guaranteed operating values, typical curves and absolute ratings. A dated regional offer does not establish electrical performance.
- **Calculation:** Record approach, units, tolerances and an independent cross-check. Identify an assumption that could change the verdict.
- **Simulation or EDA:** Check input revision, model limits, version, settings, log and raw data or full report. A screenshot, installed software or planned run does not prove a pass.
- **Measurement:** Record unit under test, firmware, setup, instrument, test point, reference, full time window, raw readings and absolute uncertainty. Compare predictions only under equivalent conditions.

For inclusive limits assess the entire interval `reading ± uncertainty`: wholly inside `OK`, wholly outside `FEHLER`, otherwise `OFFEN`. `3.21 ± 0.02 V` overlaps the `3.20 V` minimum and stays open. Missing mandatory evidence or unresolved source conflicts prevent `OK`. Keep proven failures visible.

Link the local report per the [record rules](../../pcb-design-workflow/Praxis.md#project-records). After changes, reassess applicability all the way back to the requirement. A technical verdict is not user approval.
