---
name: route-master
description: Plan or inspect PCB placement, routing, stack-up, design rule checks or enclosure fit in KiCad or Altium.
---

# Layout and fit · 05

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) and [layout and fit](../pcb-design-workflow/Praxis.md#layout-and-fit) first. Match the schematic, board, footprints, fitted variant, enclosure and fabrication rules. Work only on an authorized copy. Without an editor, deliver specific instructions rather than claiming the board changed.

Address **one** area:

- **Placement:** Fix the outline, screws, keepouts, mating direction and heights. Place critical loops and decoupling first. Separate heat sources from sensors and check [copper and heat flow](../board-meeting/references/keep-it-cool.md).
- **Routing:** Derive net classes from the actual stack-up, current, voltage drop, clearances and interface requirements. Trace [forward and return paths](../board-meeting/references/ground-control.md) including vias. Check bottlenecks, reference changes and test access. Never guess controlled-impedance widths.
- **DRC or fit:** Use the [appropriate EDA check](../pcb-design-workflow/Praxis.md#circuit-design-and-eda) with filled zones, parity and actual rules, or compare assembled geometry and tolerances with the enclosure. List exclusions, missing solids and minimum verified clearances.

Save the result in `05_Layout` with net/reference, layer, coordinates, rule source and finding. Leave missing fabrication data, models or reports open. **STOP** after the chosen result, before further changes.
