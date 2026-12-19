---
name: block-builder
description: Compare PCB architectures or draw a circuit block diagram with power, signal and integration interfaces.
---

# Select an architecture · 01

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) first. Use the agreed functions, black-box interfaces, power sources and mechanical limits. Show the impact of missing limits instead of guessing.

- **01c Alternatives:** Compare at least two realistic approaches where available against the same mandatory criteria. Cite proven reference designs and flag differences in conditions. Compare complexity, [power](../board-meeting/references/watt-budget.md), space, sourcing, testability and [failure behavior](../board-meeting/references/murphys-law.md). Explain exclusions. Recommend the simplest viable solution; if only one is supported, state the gap. **STOP** at the comparison, before the diagram.
- **01d Block diagram:** Use only the accepted solution. Draw a labeled diagram in `01_Konzept` with system boundary, energy flow, returns, data direction, clocks and protection boundaries. Define each block's input/output ranges, load, startup state, dependencies and independent test. Map every external port and required function. Check whether outputs can drive downstream inputs under load.

Deliver only the requested result with sources and open interfaces. **STOP** before specification, part selection or integration. A block diagram is not a verified schematic.
