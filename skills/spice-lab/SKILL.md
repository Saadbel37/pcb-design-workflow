---
name: spice-lab
description: Plan or run a SPICE simulation and compare operating points, transients or frequency response against a prediction.
---

# Models and simulation · 04

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) and [simulation limits](../pcb-design-workflow/Praxis.md#circuit-design-and-eda) first. For **one** requirement ID, specify circuit version, node and reference, stimulus, load, limit and evaluation window. If an independent prediction is missing, first present only the [calculation](../ohms-lawyer/SKILL.md).

1. Check model source, pin order, parameters, supply and valid range. List unmodeled effects. If no model is available, provide only an alternative analysis or test plan and leave the run open.
2. Use DC for bias, transient analysis for startup or load steps, or AC around a valid operating point for small-signal questions. Before running, define corners, initial conditions, time step or frequency grid and acceptance metric. For a plan-only request, **STOP** here.
3. For an authorized run, check convergence, resolution, units and the complete time window. Compare minimum and duration below the limit, for example, rather than only the final value. Recheck anomalies with finer resolution. Separate model errors from circuit findings.

Save the netlist, model source, tool version, parameters, log, raw data and comparison in `04_Simulation`. Record only supported runs as `Simulation`. **STOP** at the finding. Missing or invalid runs do not pass.
