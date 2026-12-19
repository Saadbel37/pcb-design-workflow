---
name: ohms-lawyer
description: Size a circuit block, calculate PCB power or thermal margins, or check signal levels and tolerance corners.
---

# Circuit sizing and limiting cases · 03/04

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) first. Identify one requirement ID, block, topology, reference node, operating condition and limit. Read the relevant datasheet rows, including temperature, load, tolerances and units. Typical values are not guarantees.

1. Draw the equivalent circuit with current directions. Derive the equation symbolically and substitute values with units. Cross-check using node currents, loop voltages and power balance or an independent limiting case.
2. Use the [power budget](../board-meeting/references/watt-budget.md) for supplies and [thermal limits](../board-meeting/references/keep-it-cool.md) for temperature margins. For digital levels compare `VOH_min − VIH_min` and `VIL_max − VOL_max` at actual load and reference potential difference. For pull-ups check both sink current and rise time at the bus capacitance.
3. Calculate nominal and physically possible worst-case combinations. Show target, predicted interval, signed margin and dominant uncertainty for each limit. Express missing inputs as variables or open bounds.

Save the calculation in `03_Schaltplan` for sizing or `04_Simulation` for predictions. Use `Berechnung` for numeric records. **STOP** at this calculation or the first decisive gap. It does not establish a simulation, measurement or authorization to replace a part.
