---
name: part-scout
description: Select a PCB component, verify an exact replacement or compare BOM sourcing and datasheets for KiCad or Altium.
---

# Select a component · 02

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) first. Limit the decision to one function, replacement or explicitly requested BOM comparison. Use operating conditions, variant BOM, space constraints, lot size and deadline. Retain specified types as the baseline.

1. Apply the [research and reporting rules](../pcb-bauteilauswahl/SKILL.md), including `Auswahlhilfe.md` and `mappe.py` from **that** folder. Without a project, use standalone mode. Present one combined review.
2. Compare full MPN including suffix, package, manufacturer evidence with revision and location, guaranteed operating range, margin and remaining risks. For replacements, check pin order, pads, height, external circuitry, software and [thermal conditions](../board-meeting/references/keep-it-cool.md). Flag variants that are not interchangeable.
3. Prioritize reliability and availability before price. Separate technical suitability from dated offers. Show shortages and actual lot costs or identify missing evidence.

Present the recommendation, alternative or exclusion reason and path to `Auswahl.md` under `02_Bauteile` or `Bauteile`. Leave selection open for unresolved mandatory criteria. **STOP** before changing libraries, schematic or BOM, or purchasing.
