---
name: net-detective
description: Create or inspect PCB schematics, trace pin-to-net connections and interpret ERC in KiCad or Altium.
---

# Circuit and connections · 03

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) and [circuit design and EDA](../pcb-design-workflow/Praxis.md#circuit-design-and-eda) first. Use the block diagram, calculations, exact part variants, symbol library and connector and mating drawings from the same revision.

Address only the requested result:

- **Circuit block:** Map power, reference, protection, decoupling, reset, boot levels and test points. Check unpowered states and backfeeding. Edit only an authorized copy in the appropriate editor. Otherwise provide a connection table and mark EDA implementation pending.
- **Signal path:** Trace function → datasheet pin → symbol number → hierarchical net → pad → contact → counterpart. Distinguish connector and cable views. Check direction, levels, [return path](../board-meeting/references/ground-control.md), hidden power pins, NC requirements and pin 1 independently of the net name.
- **ERC:** Assess a run matching the revision, including warnings, exclusions and unconnected pins. Map each finding to a reference, cause and retest. Without a run, report only a manual review.

Save the result in `03_Schaltplan` with sheet, reference, pin and source. Unresolved pins, power or library mappings block acceptance. **STOP** before a separate fix or follow-up test.
