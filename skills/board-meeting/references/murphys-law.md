# Failure cases and safe response

Derive realistic single faults from interfaces and stored energy. Assess startup, normal operation and shutdown separately. Use document review, calculations or an appropriate model rather than deliberately damaging hardware.

| Case | What to trace |
| --- | --- |
| Supply missing, sagging or starting last | Externally driven signals, protection diode paths, reset, undefined outputs and restart |
| Contact open, swapped or shorted | Source, limiting impedance, current path, disconnect device, residual energy and neighboring functions |
| Stuck sensor or missing data | Detection, timeout, fallback behavior and visible error indication |
| Load peak or worse cooling than planned | Limit, duration, derating, protective response and remaining uncertainty |

For each relevant case record `ID | trigger | local effect | system effect | detection | required safe state | protection evidence | residual hazard | retest`. Check whether protection itself relies on the failed supply. For example, a pull-up on an always-on rail may backfeed a powered-down module. Check the permitted pin current while unpowered.

Prioritize hazards and irreversible damage over loss of function. Leave unverified protection open. If risks are unclear, the [safety limits](../../pcb-design-workflow/Praxis.md#safety-limits) apply regardless of approval.
